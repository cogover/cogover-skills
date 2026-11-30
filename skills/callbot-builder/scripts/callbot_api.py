#!/usr/bin/env python3
"""Cogover Callbot admin client: RPC `/api/v1/call-center` (service 17) and `/bapi/v1` helpers.

Commands:
  rpc ACTION        One RPC call, e.g. `rpc list_callbots`, `rpc get_callbot --callbot 12`,
                    `rpc get_object_fields --callbot 12 --object activity`.
  bapi PATH         One `/bapi/v1/...` call with the API Key (POST, or --method PUT).
  apply SPEC.json   Create/update a callbot and its tools from a spec. Dry-run unless --apply.
  simulate          Text simulation: start (--var for campaign variables), send each --say, print replies and
                    tool calls (with the tool's error message), end.
  sessions          Recent call sessions of a callbot (newest first), with optional filters.
  session ID        One session: transcript, tool calls, outcome, variables.

Credentials: COGOVER_BASE_URL (https) + COGOVER_API_KEY, or COGOVER_API_KEY_FILE pointing to a file that
holds only the key. Environment variables first; KEY=VALUE lines of --env-file only when that option is given.
The key is exchanged for a Web App session at /bapi/v1/auth-token; tokens and cookies are never printed.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

RPC_PATH = "/api/v1/call-center"
RPC_HEADERS = {"x-req-type": "9", "x-req-service": "17"}
CONTEXT = ssl.create_default_context()
# Ghi/gọi ra ngoài: không tự gửi lại khi lỗi mạng/timeout (tránh tạo trùng, gọi trùng).
NON_IDEMPOTENT = {"create_callbot", "update_callbot", "put_callbot_secrets", "sync_callbot", "create_tool",
                  "update_tool", "delete_tool", "put_tool_secret", "test_call", "start_simulation",
                  "send_simulation_message", "set_callbot_status", "delete_callbot"}
SECRET_ACTIONS = {"put_callbot_secrets", "put_tool_secret"}
CALLBOT_FIELDS = ("name", "instructions", "welcomeMessage", "model", "voice", "transcriptionModel",
                  "openaiProjectSipUri", "recordEnabled", "runAsPersonnelId", "maxDurationSec",
                  "silenceTimeoutSec", "maxToolCalls", "maxConcurrent", "engine", "provider", "companyName",
                  "providerOptions")
TOOL_FIELDS = ("kind", "name", "description", "params", "url", "auth", "username", "timeoutMs", "config")


class ApiError(Exception):
    pass


def load_credentials(env_file: str | None) -> tuple[str, str]:
    names = ("COGOVER_BASE_URL", "COGOVER_API_KEY", "COGOVER_API_KEY_FILE")
    values = {n: os.environ[n] for n in names if os.environ.get(n)}
    path = Path(env_file) if env_file else None
    if path is not None:
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r"^\s*([A-Z_]+)\s*=\s*(.*?)\s*$", line)
            if match and match.group(1) in names and match.group(1) not in values:
                values[match.group(1)] = match.group(2).strip("'\"")
    base, key = values.get("COGOVER_BASE_URL"), values.get("COGOVER_API_KEY")
    if not key and values.get("COGOVER_API_KEY_FILE"):
        key = Path(values["COGOVER_API_KEY_FILE"]).expanduser().read_text(encoding="utf-8").strip()
    if not base or not key:
        raise SystemExit("Missing COGOVER_BASE_URL and COGOVER_API_KEY (or COGOVER_API_KEY_FILE).")
    if base.startswith("http://"):
        raise SystemExit("COGOVER_BASE_URL must use https: the API key would be sent in clear text.")
    if not base.startswith("https://"):
        base = "https://" + base
    return base.rstrip("/"), key


class NetworkError(Exception):
    """Không nhận được response: không biết request đã được thực thi hay chưa."""


def parse_body(status: int, raw: bytes) -> Any:
    if not raw:
        return None
    try:
        return json.loads(raw)
    except ValueError:
        return {"r": status if status >= 400 else 502, "msg": "non_json_response"}


def send(url: str, body: Any, headers: dict[str, str], timeout: int = 120, method: str = "POST") -> tuple[int, Any]:
    data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
    request = urllib.request.Request(url, data=data, method=method,
                                     headers={"Content-Type": "application/json", **headers})
    try:
        with urllib.request.urlopen(request, timeout=timeout, context=CONTEXT) as response:
            return response.status, parse_body(response.status, response.read())
    except urllib.error.HTTPError as error:
        return error.code, parse_body(error.code, error.read())
    except (OSError, http.client.HTTPException) as error:  # URLError, timeout, reset, RemoteDisconnected
        raise NetworkError(type(error).__name__) from None


class Client:
    def __init__(self, base: str, api_key: str):
        self.base = base
        self.bearer = {"Authorization": "Bearer " + api_key}
        self._session: dict[str, str] | None = None
        self._session_expires = 0.0

    def session(self) -> dict[str, str]:
        # Phiên Web App đổi từ API Key; làm mới 2 phút trước HttpSessionExpiresAt (thiếu thì sau 20 phút).
        if self._session is None or time.time() > self._session_expires:
            try:
                status, out = send(self.base + "/bapi/v1/auth-token", {}, self.bearer, 30)
            except NetworkError as error:
                raise ApiError(f"auth-token: network error {error}") from None
            if status >= 400 or not isinstance(out, dict) or out.get("r") != 0:
                raise ApiError(f"auth-token failed: HTTP {status} r={out.get('r') if isinstance(out, dict) else '?'}")
            d = out["data"]
            x = d["XSRF-TOKEN"]
            self._session = {"Cookie": f"AuthToken={d['AuthToken']}; HttpSessionId={d['HttpSessionId']}; XSRF-TOKEN={x}",
                             "x-csrf-token": x, "x-xsrf-token": x}
            expires = d.get("HttpSessionExpiresAt")
            if isinstance(expires, (int, float)) and expires > 0:
                expires = expires / 1000 if expires > 1e11 else expires
                self._session_expires = expires - 120
            else:
                self._session_expires = time.time() + 1200
        return self._session

    def rpc(self, request: dict[str, Any]) -> Any:
        """Gửi một action RPC 17; trả `data` khi r=0, ném ApiError(r, msg, message) khi lỗi."""
        write = request.get("action") in NON_IDEMPOTENT
        attempts = 3
        reauthed = False
        for attempt in range(attempts):
            headers = {**self.session(), **RPC_HEADERS}
            try:
                status, out = send(self.base + RPC_PATH, request, headers)
            except NetworkError as error:
                # không biết request ghi đã chạy hay chưa: không gửi lại
                if not write and attempt + 1 < attempts:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise ApiError(f"network error on {request.get('action')}: {error}"
                               + (" (not retried: read back the state before sending again)" if write else ""))
            r = out.get("r") if isinstance(out, dict) else None
            if (status == 401 or r == 401) and not reauthed:
                # phiên hết hạn: request bị từ chối, chưa thực thi -> đổi phiên và gửi lại một lần (kể cả ghi)
                self._session = None
                reauthed = True
                continue
            if (status == 429 or r == 429) and not write and attempt + 1 < attempts:
                time.sleep(5 * (attempt + 1))
                continue
            if not isinstance(out, dict) or "r" not in out:
                raise ApiError(f"malformed response HTTP {status}")
            if r != 0:
                data = out.get("data") if isinstance(out.get("data"), dict) else {}
                raise ApiError(f"{request.get('action')}: r={r} msg={out.get('msg')} {data.get('message', '')}".strip())
            return out.get("data")
        raise ApiError(f"{request.get('action')}: gave up after {attempts} attempts")

    def bapi(self, path: str, body: Any, method: str = "POST") -> Any:
        # Phần lớn /bapi trả {r, msg, data}; vài endpoint (objects/list) trả thẳng {items}.
        if "auth-token" in path:
            raise ApiError("refusing to call auth-token here: its response holds session secrets")
        try:
            status, out = send(self.base + path, body, self.bearer, method=method)
        except NetworkError as error:
            raise ApiError(f"{path}: network error {error} (read back before sending a write again)") from None
        if status >= 400 or not isinstance(out, dict) or out.get("r", 0) != 0:
            raise ApiError(f"{path}: HTTP {status} r={out.get('r') if isinstance(out, dict) else '?'} "
                           f"msg={out.get('msg') if isinstance(out, dict) else ''}")
        return out.get("data", out)


def read_json(value: str | None) -> Any:
    if value is None:
        return None
    if value.startswith("@"):
        return json.loads(Path(value[1:]).read_text(encoding="utf-8"))
    return json.loads(value)


def dump(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- apply

def pick(src: dict[str, Any], fields: tuple[str, ...]) -> dict[str, Any]:
    return {k: src[k] for k in fields if k in src}


def norm_options(value: Any) -> dict[str, str]:
    # GET trả providerOptions dạng chuỗi; so sánh theo chuỗi để không cập nhật thừa.
    return {k: str(v).lower() if isinstance(v, bool) else str(v) for k, v in (value or {}).items()}


def callbot_diff(current: dict[str, Any], wanted: dict[str, Any]) -> dict[str, Any]:
    diff = {}
    for key, value in wanted.items():
        if key == "providerOptions":
            if norm_options(current.get(key)) != norm_options(value):
                diff[key] = value
        elif key == "runAsPersonnelId":
            if str(current.get(key) or "") != str(value or ""):
                diff[key] = value
        elif current.get(key) != value:
            diff[key] = value
    return diff


OBJECT_DEFAULTS = {"paramFields": {}, "paramOps": {}, "returnFields": [], "writableFields": [], "size": 3}


def generated(kind: str, config: Any) -> bool:
    """Tool có tham số do service sinh từ config: hồ sơ ghi v2 (`cogover_object` + `v: 2`) và `cogover_task`."""
    return kind == "cogover_task" or (kind == "cogover_object" and isinstance(config, dict)
                                      and (config.get("v") == 2 or "fields" in config))


PROFILE_DEFAULTS = {"maxPerSession": 1, "maxPerNumberPerDay": 3}


def norm_profile(config: Any, wanted_label: bool) -> Any:
    """Chuẩn hoá config hồ sơ ghi v2 như service lưu (WriteProfile.toJson): bỏ snapshot/requiresConfirmation, điền mặc
    định, bỏ khoá service không giữ. Không so thứ tự field: service không giữ thứ tự khi trả config."""
    c = {k: v for k, v in dict(config or {}).items() if k not in ("snapshot", "requiresConfirmation")}
    c = {**PROFILE_DEFAULTS, **c}
    if not wanted_label or not c.get("objectLabel"):
        c.pop("objectLabel", None)  # service lấy nhãn Object khi spec bỏ trống
    fields = {}
    for name, rule in (c.get("fields") or {}).items():
        r = dict(rule or {})
        src = r.get("source")
        if src == "fixed":
            r.setdefault("readback", False)
        elif src == "choice":
            r.pop("required", None)
            r["choices"] = [{k: v for k, v in ch.items() if not (k == "description" and not v)}
                            for ch in r.get("choices") or []]
        for flag in ("required", "sensitive", "appendCallNumber", "callSummary"):
            if r.get(flag) is False:
                r.pop(flag)
        fields[name] = r
    c["fields"] = fields
    return c


def covers(current: Any, wanted: Any) -> bool:
    """`wanted` là tập con của `current`: service chuẩn hoá config (thêm snapshot, giá trị mặc định, readback...).
    Khoá spec bỏ trống/false/null coi như bằng khoá service không trả."""
    if isinstance(wanted, dict):
        if not isinstance(current, dict):
            return False
        return all(covers(current[k], v) if k in current else (v is None or v is False) for k, v in wanted.items())
    if isinstance(wanted, list):
        return isinstance(current, list) and len(current) == len(wanted) and all(map(covers, current, wanted))
    return current == wanted


CHAIN_KINDS = ("http", "cogover_object", "cogover_agent")


def norm_chain(config: dict[str, Any]) -> dict[str, Any]:
    """Khoá nối tool như service lưu: input luôn có `pick` (mặc định `all`) và `allowExternal`; output không có `object`
    lưu dạng chuỗi; `promoteAck` chỉ đi kèm `promoteToOwn` khác rỗng; `readOnly`/`scopeFrom` rỗng thì không lưu."""
    c = dict(config)
    if c.get("inputs"):
        c["inputs"] = {k: {"from": v.get("from"), "pick": str(v.get("pick") or "all").lower(),
                           "allowExternal": bool(v.get("allowExternal"))} for k, v in c["inputs"].items()}
    else:
        c.pop("inputs", None)
    if c.get("outputs"):
        c["outputs"] = {k: (v if isinstance(v, str) else v.get("path") if not v.get("object") else
                            {"path": v.get("path"), "object": v.get("object")}) for k, v in c["outputs"].items()}
    else:
        c.pop("outputs", None)
    if c.get("promoteToOwn"):
        c["promoteAck"] = bool(c.get("promoteAck"))
    else:
        c.pop("promoteToOwn", None)
        c.pop("promoteAck", None)
    for key in ("readOnly", "scopeFrom"):
        if not c.get(key):
            c.pop(key, None)
    return c


def chain_sources(tool: dict[str, Any]) -> set[str]:
    """Tên các tool nguồn mà tool này lấy output (`config.inputs[*].from` = `<tool>.<output>`)."""
    inputs = (tool.get("config") or {}).get("inputs") if isinstance(tool.get("config"), dict) else None
    return {str(v.get("from", "")).rsplit(".", 1)[0] for v in (inputs or {}).values() if isinstance(v, dict)}


def chain_errors(state: dict[str, dict[str, Any]]) -> set[str]:
    """Input nối trỏ tới tool/output không tồn tại trong một trạng thái {tên tool: tool}."""
    def cfg(tool: dict[str, Any]) -> dict[str, Any]:
        return tool.get("config") if isinstance(tool.get("config"), dict) else {}
    outputs = {name: set(cfg(t).get("outputs") or {}) for name, t in state.items()}
    errors = set()
    for name, tool in state.items():
        for key, spec in (cfg(tool).get("inputs") or {}).items():
            src, _, out = str((spec or {}).get("from", "")).rpartition(".")
            if src not in outputs:
                errors.add(f"{name}.{key} <- {src}.{out}: tool {src!r} does not exist")
            elif out not in outputs[src]:
                errors.add(f"{name}.{key} <- {src}.{out}: tool {src!r} has no output {out!r}")
    return errors


def chain_check(existing: list[dict[str, Any]], writes: list[dict[str, Any]], deletes: list[str]) -> None:
    """Service kiểm đồ thị nối tool ở TỪNG lần lưu/xoá (chỉ từ chối lỗi mới so với trước lần đó). Mô phỏng đúng thứ tự
    apply sẽ ghi, bắt đầu từ trạng thái đang có trên service, để dừng trước khi ghi thay vì hỏng giữa chừng (vd đổi tên
    output khi tool dùng nó vẫn đang trỏ tên cũ trên service)."""
    state = {t["name"]: t for t in existing or []}
    steps = [("save", t["name"], t) for t in writes] + [("delete", name, None) for name in deletes]
    for action, name, tool in steps:
        before = chain_errors(state)
        if tool is None:
            state.pop(name, None)
        else:
            state[name] = tool
        new = sorted(chain_errors(state) - before)
        if new:
            raise SystemExit(f"tool chaining: {action} {name} would be rejected by the service:\n  " + "\n  ".join(new)
                             + "\nTo rename/remove an output that other tools use: first add the new output and move those "
                               "tools to it, then remove the old output in a second apply.")


def chain_order(tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sắp tool nguồn trước tool dùng output của nó (service từ chối tool trỏ tới nguồn chưa có); báo chu trình."""
    by_name = {t["name"]: t for t in tools}
    ordered: list[dict[str, Any]] = []
    state: dict[str, int] = {}

    def visit(name: str, path: list[str]) -> None:
        if state.get(name) == 2:
            return
        if state.get(name) == 1:
            raise SystemExit("spec.tools has an input cycle: " + " -> ".join(path + [name]))
        state[name] = 1
        for src in sorted(chain_sources(by_name[name])):
            if src in by_name:
                visit(src, path + [name])
        state[name] = 2
        ordered.append(by_name[name])

    for tool in tools:
        visit(tool["name"], [])
    return ordered


def norm_config(kind: str, config: Any) -> Any:
    """Điền giá trị mặc định service tự thêm để so sánh đúng cả khi spec bỏ một khoá."""
    config = dict(config or {})
    if kind in CHAIN_KINDS:
        config = norm_chain(config)
    if kind == "cogover_object":
        config = {**OBJECT_DEFAULTS, **config}
        if config.get("action") in ("create", "update"):
            config.setdefault("requiresConfirmation", True)
    elif kind == "http":
        config.setdefault("requiresConfirmation", True)
    elif kind == "cogover_agent":
        config.setdefault("waitSeconds", 12)  # service luôn lưu giá trị mặc định
    return config or None


def tool_changed(current: dict[str, Any], wanted: dict[str, Any]) -> bool:
    kind = wanted["kind"]
    if generated(kind, wanted.get("config")):
        # tham số sinh từ config; so config theo tập con (service thêm snapshot schema và giá trị mặc định)
        cur_cfg, want_cfg = current.get("config") or {}, wanted.get("config") or {}
        if kind == "cogover_object":
            label = bool(want_cfg.get("objectLabel"))
            if norm_profile(cur_cfg, label) != norm_profile(want_cfg, label):
                return True
        else:
            want_cfg = {k: v for k, v in want_cfg.items() if k != "requiresConfirmation"}
            if not covers(cur_cfg, want_cfg):
                return True
        return any(key in wanted and current.get(key) != wanted[key] for key in ("description",))
    if norm_config(kind, current.get("config")) != norm_config(kind, wanted.get("config")):
        return True
    # service không giữ thứ tự params; tool cogover_agent tự có tham số `question` khi spec để trống
    norm = lambda ps: sorted((p.get("key"), p.get("type"), p.get("description")) for p in ps or [])
    if not (kind == "cogover_agent" and not wanted.get("params")) and norm(current.get("params")) != norm(wanted.get("params")):
        return True
    for key in ("description", "url", "auth", "username", "timeoutMs"):
        if key in wanted and current.get(key) != wanted[key]:
            return True
    return False


def step(line: str) -> None:
    # in ngay từng bước: lỗi giữa chừng vẫn còn dấu vết những gì đã ghi
    print(" ", line, flush=True)


def apply_spec(client: Client, spec: dict[str, Any], do_apply: bool, prune: bool, resave: bool = False) -> None:
    wanted = pick(spec["callbot"], CALLBOT_FIELDS)
    if "name" not in wanted:
        raise SystemExit("spec.callbot.name is required")
    tools = [pick(t, TOOL_FIELDS) for t in spec.get("tools", [])]
    names = [t.get("name") for t in tools]
    if len(set(names)) != len(names):
        raise SystemExit("spec.tools has duplicated names")
    tools = chain_order(tools)  # nối tool: tạo/cập nhật nguồn trước
    callbots = client.rpc({"action": "list_callbots"}) or []
    target_id = spec.get("callbotId")
    match = [c for c in callbots if (str(c["id"]) == str(target_id) if target_id else c["name"] == wanted["name"])]
    if len(match) > 1:
        raise SystemExit(f"{len(match)} callbots are named {wanted['name']!r}; set spec.callbotId")
    if target_id and not match:
        raise SystemExit(f"callbot {target_id} not found")
    callbot_id = str(match[0]["id"]) if match else None
    existing = client.rpc({"action": "list_tools", "callbotId": callbot_id}) if callbot_id else []
    by_name = {t["name"]: t for t in existing or []}
    # kiểm tra mọi điều kiện chặn trước khi ghi bất kỳ thứ gì
    for tool in tools:
        cur = by_name.get(tool["name"])
        if cur is not None and cur.get("kind") != tool["kind"]:
            raise SystemExit(f"tool {tool['name']}: kind {cur.get('kind')} -> {tool['kind']} cannot change; "
                             "delete it first or rename")
    removed = [t for t in existing or [] if t["name"] not in set(names)]
    if prune:
        # nối tool: tool trong spec còn lấy output của tool sắp xoá thì service từ chối xoá -> báo trước khi ghi
        gone = {t["name"] for t in removed}
        for tool in tools:
            missing = chain_sources(tool) & gone
            if missing:
                raise SystemExit(f"tool {tool['name']} takes outputs of {sorted(missing)}, which --prune would delete")
        removed = list(reversed(chain_order(removed)))  # xoá tool dùng output trước tool nguồn
    # thứ tự ghi giống vòng ghi bên dưới: lưu tool theo chain_order, rồi xoá (khi --prune)
    chain_check(existing or [], tools, [t["name"] for t in removed] if prune else [])
    print(("APPLYING" if do_apply else "DRY-RUN (add --apply to write)") + (f" callbot={callbot_id}" if callbot_id else ""),
          flush=True)
    signing_key = None  # trạng thái signing_secret_key của project do service trả về (không chứa key)
    if callbot_id:
        current = client.rpc({"action": "get_callbot", "callbotId": callbot_id})
        diff = callbot_diff(current, wanted)
        step(f"update callbot {callbot_id}: {sorted(diff)}" if diff else f"callbot {callbot_id} unchanged")
        if diff and do_apply:
            res = client.rpc({"action": "update_callbot", "callbotId": callbot_id,
                              "body": {**diff, "version": current["version"]}})
            step(f"  -> version {res.get('version')}")
            signing_key = res.get("signingKey", signing_key)
    else:
        step(f"create callbot {wanted['name']!r}")
        if do_apply:
            res = client.rpc({"action": "create_callbot", "body": wanted})
            callbot_id = str(res["id"])
            step(f"  -> id {callbot_id} version {res.get('version')}")
            signing_key = res.get("signingKey", signing_key)
    for tool in tools:
        cur = by_name.get(tool["name"])
        if cur is None:
            step(f"create tool {tool['name']} ({tool['kind']})")
            if do_apply:
                res = client.rpc({"action": "create_tool", "callbotId": callbot_id, "body": tool})
                step(f"  -> {res.get('id')}")
        elif tool_changed(cur, tool) or (resave and generated(tool["kind"], tool.get("config"))):
            # --resave-tools: lưu lại hồ sơ ghi/cogover_task để service đọc lại schema Object
            step(f"update tool {tool['name']} ({cur['id']})")
            if do_apply:
                client.rpc({"action": "update_tool", "callbotId": callbot_id, "toolId": cur["id"], "body": tool})
        else:
            step(f"tool {tool['name']} unchanged")
    for tool in removed:
        if prune:
            step(f"delete tool {tool['name']} ({tool['id']})")
            if do_apply:
                client.rpc({"action": "delete_tool", "callbotId": callbot_id, "toolId": tool["id"]})
        else:
            step(f"keep tool {tool['name']} (not in spec; use --prune to delete)")
    status = spec.get("status")
    if status and callbot_id:
        current = client.rpc({"action": "get_callbot", "callbotId": callbot_id})
        if current.get("status") != status:
            step(f"set status {status}")
            if do_apply:
                res = client.rpc({"action": "set_callbot_status", "callbotId": callbot_id, "body": {"status": status}})
                signing_key = res.get("signingKey", signing_key)
    elif status and not do_apply:
        step(f"set status {status} (after create)")
    if do_apply and callbot_id:
        final = client.rpc({"action": "get_callbot", "callbotId": callbot_id})
        tools_now = client.rpc({"action": "list_tools", "callbotId": callbot_id})
        dump({"id": final["id"], "version": final["version"], "status": final["status"],
              "provider": final["provider"], "model": final["model"], "voice": final["voice"],
              "providerOptions": final.get("providerOptions"), "runAsPersonnelId": final.get("runAsPersonnelId"),
              "recordEnabled": final.get("recordEnabled"), "tools": [f"{t['name']} ({t['kind']})" for t in tools_now],
              "projectSigningKey": signing_key or "not_reported"})
        if signing_key in ("failed", "project_not_found"):
            print(f"WARNING: project signing key {signing_key}: calls to this callbot will fail (NO_SECRET); "
                  "see references/project-signing-key.md", file=sys.stderr)


# ---------------------------------------------------------------- simulate / sessions

def simulate(client: Client, callbot_id: str, says: list[str], variables: dict[str, str] | None = None) -> None:
    # gửi tuần tự từng câu: một phiên không nhận hai tin nhắn cùng lúc
    body = {"variables": variables} if variables else {}
    start = client.rpc({"action": "start_simulation", "callbotId": callbot_id, "body": body})
    sim_id = start["simId"]
    print(f"[sim {sim_id}] bot: {start.get('reply', '')}")
    try:
        for text in says:
            print(f"caller: {text}")
            res = client.rpc({"action": "send_simulation_message", "simId": sim_id, "body": {"text": text}})
            for call in res.get("toolCalls") or []:
                result = json.dumps(call.get("result"), ensure_ascii=False)
                print(f"  tool {call['name']} {call.get('arguments')} -> {call.get('status')}"
                      f"{' (dry-run)' if call.get('dryRun') else ''} {result[:300]}")
                if call.get("message"):
                    # lý do tool không chạy / câu đọc lại chờ xác nhận, như model nhận
                    print(f"    message: {call['message'][:600]}")
            for reply in res.get("replies") or [res.get("reply", "")]:
                print(f"bot: {reply}")
            if res.get("ended"):
                print("[call ended by bot]")
                break
    finally:
        try:
            client.rpc({"action": "end_simulation", "simId": sim_id})
        except ApiError:
            pass


PHONE_KEYS = {"from", "to"}
# biến hệ thống/nội bộ của phiên (số khách, số gọi, id bản ghi trong phạm vi...): không in
HIDDEN_VAR_PREFIXES = ("system.", "system_", "_")


def mask_phone(value: Any) -> Any:
    """Che số điện thoại, chỉ giữ 3 số cuối (đủ để đối chiếu với dữ liệu test)."""
    if not isinstance(value, str) or len(value) < 5:
        return value
    return "*" * (len(value) - 3) + value[-3:]


def safe_row(row: dict[str, Any], keys: tuple[str, ...]) -> dict[str, Any]:
    return {k: (mask_phone(row.get(k)) if k in PHONE_KEYS else row.get(k)) for k in keys}


TOOL_ID = re.compile(r"^tl[0-9A-Za-z]{16}$")
VAR_KEY = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,63}$")
SESSION_FILTERS = {"direction": "direction", "phone": "phone", "outcome": "outcome", "end_reason": "endReason",
                   "has_tool_calls": "hasToolCalls", "min_duration": "minDuration", "max_duration": "maxDuration"}


def sessions(client: Client, callbot_id: str, minutes: int, filters: dict[str, Any] | None = None) -> None:
    query = {"limit": "20", "callbotId": callbot_id, "from": str(int((time.time() - minutes * 60) * 1000))}
    for arg, key in SESSION_FILTERS.items():
        value = (filters or {}).get(arg)
        if value is not None:
            query[key] = str(value).lower() if isinstance(value, bool) else str(value)
    data = client.rpc({"action": "list_sessions", "query": query})
    for row in data.get("items", []):
        print(json.dumps(safe_row(row, ("sessionId", "callId", "direction", "from", "to", "startedAt",
                                         "botDurationSec", "endReason", "endBy", "outcome", "toolCallCount")),
                         ensure_ascii=False))


def session(client: Client, session_id: str) -> None:
    d = client.rpc({"action": "get_session", "sessionId": session_id})
    print(json.dumps(safe_row(d, ("sessionId", "callId", "callbotId", "direction", "from", "to",
                                  "botDurationSec", "endReason", "endBy", "outcome")), ensure_ascii=False))
    events = [(l["at"], f"{l['role']}: {l['text']}") for l in d.get("transcript") or []]
    events += [(t["at"], f"  [tool {t['name']} {t.get('status')} {t.get('latencyMs')}ms] {t.get('argsMasked') or ''}")
               for t in d.get("toolCalls") or []]
    for _, line in sorted(events, key=lambda e: e[0]):
        print(line)
    variables = {k: v for k, v in (d.get("variables") or {}).items() if not k.startswith(HIDDEN_VAR_PREFIXES)}
    if variables:
        print("variables:", json.dumps(variables, ensure_ascii=False))
    for flag in d.get("securityFlags") or []:
        print("security flag:", json.dumps(flag, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--env-file")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("rpc")
    p.add_argument("action")
    p.add_argument("--callbot")
    p.add_argument("--tool", help="tool id or tool name (needs --callbot)")
    p.add_argument("--sim")
    p.add_argument("--session")
    p.add_argument("--object", help="objectSlug (get_object_fields)")
    p.add_argument("--body", help="JSON or @file")
    p.add_argument("--query", help="JSON object of strings")
    p = sub.add_parser("bapi")
    p.add_argument("path")
    p.add_argument("--body", default="{}", help="JSON or @file")
    p.add_argument("--method", default="POST", choices=["POST", "PUT"])
    p = sub.add_parser("apply")
    p.add_argument("spec")
    p.add_argument("--apply", action="store_true")
    p.add_argument("--prune", action="store_true", help="delete tools that are not in the spec")
    p.add_argument("--resave-tools", dest="resave_tools", action="store_true",
                   help="update write-profile/cogover_task tools even if unchanged (refresh the object schema)")
    p = sub.add_parser("simulate")
    p.add_argument("--callbot", required=True)
    p.add_argument("--say", action="append", default=[])
    p.add_argument("--var", action="append", default=[], metavar="KEY=VALUE",
                   help="campaign variable passed to start_simulation (repeatable)")
    p = sub.add_parser("sessions")
    p.add_argument("--callbot", required=True)
    p.add_argument("--minutes", type=int, default=60)
    p.add_argument("--direction", choices=["inbound", "outbound"])
    p.add_argument("--phone", help="part of the customer number, ^[0-9+*#]{3,20}$")
    p.add_argument("--outcome")
    p.add_argument("--end-reason", dest="end_reason")
    p.add_argument("--has-tool-calls", dest="has_tool_calls", choices=["true", "false"])
    p.add_argument("--min-duration", dest="min_duration", type=int, help="seconds")
    p.add_argument("--max-duration", dest="max_duration", type=int, help="seconds")
    p = sub.add_parser("session")
    p.add_argument("session_id")
    args = parser.parse_args()
    client = Client(*load_credentials(args.env_file))
    try:
        if args.cmd == "rpc":
            if args.action in SECRET_ACTIONS and args.body and not args.body.startswith("@"):
                raise SystemExit("Pass secrets with --body @file (0600), never inline on the command line.")
            req: dict[str, Any] = {"action": args.action}
            for key, value in (("callbotId", args.callbot), ("toolId", args.tool), ("simId", args.sim),
                               ("sessionId", args.session), ("objectSlug", args.object)):
                if value:
                    req[key] = value
            if args.tool and args.callbot and args.tool != "confirm_pending" and not TOOL_ID.match(args.tool):
                # --tool nhận cả tên tool: đổi sang id (service chỉ nhận id)
                ids = [t["id"] for t in client.rpc({"action": "list_tools", "callbotId": args.callbot})
                       if t.get("name") == args.tool]
                if not ids:
                    raise SystemExit(f"no tool named {args.tool!r} in callbot {args.callbot}")
                req["toolId"] = ids[0]
            if args.body:
                req["body"] = read_json(args.body)
            if args.query:
                req["query"] = read_json(args.query)
            dump(client.rpc(req))
        elif args.cmd == "bapi":
            dump(client.bapi(args.path, read_json(args.body), args.method))
        elif args.cmd == "apply":
            apply_spec(client, read_json("@" + args.spec), args.apply, args.prune, args.resave_tools)
        elif args.cmd == "simulate":
            variables = {}
            for item in args.var:
                key, sep, value = item.partition("=")
                key = key.strip()
                # service bỏ âm thầm biến sai tên hoặc quá 20 biến
                if not sep or not VAR_KEY.match(key):
                    raise SystemExit(f"--var expects KEY=VALUE with KEY matching {VAR_KEY.pattern}, got {item!r}")
                variables[key] = value
            if len(variables) > 20:
                raise SystemExit("at most 20 --var")
            simulate(client, args.callbot, args.say, variables)
        elif args.cmd == "sessions":
            sessions(client, args.callbot, args.minutes, {k: getattr(args, k) for k in SESSION_FILTERS})
        elif args.cmd == "session":
            session(client, args.session_id)
    except ApiError as error:
        print("ERROR:", error, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
