# Cogover Dev CLI, session và bàn giao

Tổng hợp từ tài liệu public Cogover Dev CLI và [Backend quick start](get-started-custom-backend-module.md). Package là `@cogover/dev-cli`, executable là **`cogover-dev`**, không phải `cogover-cli`.

## Cấu hình và credential

```bash
npm install --global @cogover/dev-cli --allow-scripts=keytar
cogover-dev --version
cogover-dev --help
```

Node.js >= 20; lệnh `auth session` có từ CLI `0.9.0`, chạy trigger local từ `0.10.0`, các lệnh `secrets`, `inbound`, `jobs` và `auth logout` từ `0.13.1`, truyền `invocation.user.membership.isSuperAdmin`/`roles` vào script local từ `0.14.0` (giá trị lấy lúc development session bắt đầu, đổi role thì khởi động lại `cogover-dev`), đọc `org` trên local từ `0.14.0`, xếp `notifications.send` và `email.send` là thao tác ghi từ `0.15.0`, gọi Workspace/Runtime bằng `x-req-type: 9` (response không bọc envelope) từ `0.16.0`, áp ngân sách của lần thực thi khi chạy local và hiện `durationMs`/`usage` trong `jobs runs`/`jobs run` từ `0.19.0`, xếp `processes.start` và `agents.start` là thao tác ghi, áp trần 20 `processes.start` và 5 `agents.start` mỗi lần gọi handler và giải thích `NOT_SUPPORTED` của `onComplete`/`onResult` từ `0.20.0`, lệnh `git` (`git setup`, `git token create|list|delete`, `git credential`) từ `0.21.0`, khai báo `entryPointParts` (`cogover.json`, `publish --parts`/`--no-parts`) và in Load profile sau publish từ `0.22.0`, `run --runtime-v2` và in các chỗ của từng cảnh báo `RUNTIME_V2_*` sau publish từ `0.23.0`. `--allow-scripts=keytar` cho npm từ 12 cài phần kết nối credential store của hệ điều hành (npm cũ bỏ qua cờ này). Kiểm tra help của bản đang cài trước khi dùng option. Mỗi thư mục backend/frontend có `cogover.json` riêng; CLI tìm cấu hình gần nhất từ thư mục hiện tại lên cha:

```json
{
  "version": 1,
  "runtimeUrl": "https://<WORKSPACE_DOMAIN>",
  "projectId": "<PROJECT_ID>",
  "projectSlug": "<PROJECT_SLUG>",
  "projectType": "backend"
}
```

Backend có thể thêm `"entryPointParts": true` hoặc `false` (CLI từ `0.22.0`; chỉ backend, giá trị khác boolean hoặc đặt ở frontend báo `PROJECT_CONFIG_INVALID`) theo mục [Phần theo điểm vào và Load profile](#phần-theo-điểm-vào-và-load-profile); CLI cũ bỏ qua key này. Frontend đổi `projectType` thành `frontend` và dùng Project ID frontend. Không trộn ID `TSP`/`TSV` backend với `FEP`/`FEV` frontend; slug không phải ID, `slugSlot` không phải slug.

| Thao tác | Credential |
|---|---|
| Backend `login`, `doctor`, `run` | Project key gắn project và caller personnel |
| Backend/frontend `publish`, `activate`, `auth session` | Workspace API key |
| Backend `secrets`, `inbound`, `jobs` | Workspace API key của người dùng có quyền Workspace SuperAdmin; Project key không đủ |
| Backend/frontend `git setup`, `git token` | Workspace API key của người dùng có quyền Workspace SuperAdmin (hiện tại); token Git chỉ lưu trong credential store của hệ điều hành |
| HTTP `/api/v1/ts-projects/...` | Workspace session, CSRF/XSRF và routing header |
| HTTP `/api/v1/ts-projects/{slug}/hooks/{inboundId}/...` | Inbound key hoặc chữ ký HMAC của inbound access; không session, không routing header |
| HTTP `/bapi/v1/...` | Workspace API key Bearer |

- `publish`/`activate`/`auth session`/`secrets`/`inbound`/`jobs`/`git setup`/`git token` tìm `COGOVER_API_KEY` trong `.env` của project, rồi native credential store (service `cogover.api-key`, account là hostname Workspace), rồi prompt ẩn nếu chưa có; `auth logout` xoá key đã lưu ở cả hai nơi. Biến môi trường do helper bên ngoài cung cấp không mặc nhiên được CLI đọc như `.env`. Có credential store thì dùng key đã lưu; không ghi đè `.env` có sẵn, không in giá trị để kiểm tra. Khi thực sự cần fallback `.env`: giữ file riêng tư, ignored và ngoài artifact.
- `login --profile <PROFILE>` nhận Project key qua prompt ẩn, ưu tiên native store; không có native store thì CLI dùng entry riêng cho profile trong `.env`, đặt quyền hạn chế và thêm `/.env` vào `.gitignore`. Không truyền raw key qua argv. Không có kênh nhập ẩn phù hợp: chuẩn bị xong cấu hình rồi hướng dẫn bước nhập credential cụ thể, không yêu cầu paste secret vào chat.

## Quản lý Project trước khi có cấu hình local

CLI chỉ publish/activate project đã tồn tại. Khảo sát App và tạo Project/policy/key trước bước khởi tạo local: dùng [$cogover-api-auth](../../cogover-api-auth/SKILL.md) đổi Workspace API key qua `POST /bapi/v1/auth-token`, giữ session trong tiến trình thực hiện request; xác minh Workspace và hạn dùng theo auth reference. Không cần Project key cho thao tác quản lý này.

Mọi request `/api/v1/ts-projects/...` qua Authorization Server gửi `x-req-type: 9` cùng `x-req-service` tương ứng (thiếu `x-req-type: 9` thì service `4` bị Authorization Server xử lý như logout, trả `deletedTokens` và thu hồi phiên, service `3` trả `r: 5000`, service `6` trả `r: 5001`). TS Project management dùng **POST** với service `4`, kể cả đọc/list; không áp method đó cho App/Object API. API trả project/version object trực tiếp không bắt buộc có envelope `r: 0`: kiểm tra đúng HTTP status, shape và ID theo từng reference. Với `x-req-type: 9`, response là nguyên HTTP status, header và body của Runtime, không có transport envelope; lỗi do chính Authorization Server sinh ra (phiên, định tuyến, Runtime không phản hồi) có header `x-proxy-error: 1` và body `{"r", "msg"}`.

## Lệnh local và publish

Backend cần SDK capability thật:

```bash
cogover-dev login --profile <PROFILE>
cogover-dev doctor --profile <PROFILE>
COGOVER_LOCAL_PORT=<PORT> cogover-dev run --profile <PROFILE> --allow-writes=false -- npm run dev
```

`--allow-writes=false` tạo session chỉ đọc, bắt buộc khi Project key chỉ đọc; test ghi được phép dùng `--allow-writes=true`; không viết `--allow-writes false`. Cả hai vẫn dùng dữ liệu Workspace thật. Session ghi được tạo hiệu ứng thật: ngoài ghi record, state và lock, push message, notification (`notifications.send`) và email (`email.send`) tới người thật trong hoặc ngoài Workspace, `processes.start` và `agents.start` tạo lượt chạy Process và AI Agent thật (lượt chạy agent có `deliverTo` gửi tin nhắn chat thật cho người nhận); session chỉ đọc từ chối tất cả, nhưng vẫn đọc được `org`, `email.senders()`, `processes.get` và `agents.get`. `onComplete` của `processes.start` và `onResult` của `agents.start` luôn bị từ chối trên local với `CogoverApiError` `NOT_SUPPORTED` vì job nhận kết quả chỉ chạy trên version đã publish: thử lần start không kèm hai tuỳ chọn này, đọc kết quả bằng `get`, rồi kiểm thử job sau khi publish. Local HTTP runner chỉ listen loopback và giữ cùng handler với bản publish.

Từ CLI `0.19.0`, với project dùng `@cogover/sdk` từ `0.14.0`, `run` áp cho mỗi lần gọi handler ngân sách của đúng loại lần thực thi (HTTP route, trigger before-change, after-change, job; Custom Module Action có ngân sách của HTTP route) như trên Cogover: lời gọi có thể vượt không được gửi và ném `RateLimitError` có `details.budget`, `limits.usage()` trả bộ đếm của lần gọi đó. Khác Cogover: record liên kết của `expandLookups` không được tính, giới hạn thời gian chỉ báo trong `usage()`, project SDK cũ hơn hoặc lời gọi SDK ngoài handler không bị áp; Development Session vẫn có quota lời gọi riêng. Thêm `--no-enforce-limits` để chỉ đếm (đo mức dùng) mà không từ chối, ví dụ `cogover-dev run --profile <PROFILE> --no-enforce-limits -- npm run dev`; kết luận PASS bằng lần chạy không có cờ này.

Từ CLI `0.23.0`, thêm `--runtime-v2` để process của ứng dụng trả lời như Runtime V2 ở các khác biệt mà hướng dẫn [Tương thích Runtime V2](runtime-v2-compatibility.md#11-kiểm-thử) liệt kê, ví dụ `COGOVER_LOCAL_PORT=<PORT> cogover-dev run --profile <PROFILE> --allow-writes=false --runtime-v2 -- npm run dev`: không có `Intl`; `toLocaleString`, `toLocaleDateString`, `toLocaleTimeString`, `localeCompare`, `toLocaleUpperCase`, `toLocaleLowerCase` bỏ qua locale và tùy chọn; giờ địa phương GMT+7 (`TZ` được đặt). Chỉ process ứng dụng thay đổi (npm, tsx, nodemon giữ Node.js như cũ). Không tái hiện thông điệp lỗi, `error.stack`, giới hạn bộ nhớ và thời gian; `Atomics` vẫn có ở local; code top-level chạy một lần mỗi process nhưng biến mà một request đổi vẫn còn ở request sau. Không có option này thì `run` như trước. Backend dùng `--runtime-v2` cho mọi lần chạy local kiểm định dạng, sắp xếp, ngày giờ; nó không thay việc đọc cảnh báo `RUNTIME_V2_*` lúc publish và gọi version trên Workspace.

Build và publish tại đúng thư mục project:

```bash
npm run build
cogover-dev publish
cogover-dev activate <VERSION_ID_FROM_PUBLISH>
```

Backend starter `build` chỉ typecheck; publish tự đóng gói `src/`. Frontend `build` phải sinh `dist/index.html`; CLI tự đóng gói `dist/`, không build hộ. CLI kiểm tra trước khi upload cùng giới hạn kích thước với server (backend: ZIP 20 MiB, 512 entry, 20 MiB sau giải nén, 5 MiB mỗi file; frontend: 80 MiB, 2.048 entry, 80 MiB, 20 MiB mỗi file) theo mục Giới hạn kích thước của [Backend API Reference](custom-backend-module-api-reference.md#giới-hạn-kích-thước) và [Frontend API Reference](custom-frontend-module-api-reference.md#giới-hạn-kích-thước); bước upload file của Workspace có thể áp dung lượng tối đa thấp hơn (`WORKSPACE_UPLOAD_TOO_LARGE`). Publish chờ `READY`/`FAILED`, không tự activate. Archive chỉ có source backend cần thiết hoặc static asset frontend, không có key, session, `.env`, `node_modules`, `local/` hay source map.

### Phần theo điểm vào và Load profile

Cần CLI từ `0.22.0` và Workspace hỗ trợ; cách tổ chức code, quy tắc, khi nào khai báo và cách xử lý từng cảnh báo: [Giữ module nạp nhanh](keep-module-fast-to-load.md).

```bash
cogover-dev publish [zip-file] [--parts | --no-parts]
```

- `--parts` khai báo `entryPointParts: true`, `--no-parts` khai báo `false` cho riêng lần publish đó, ghi đè `cogover.json`; không có cả hai thì không khai báo và áp dụng mặc định của nền tảng (module đầy đủ, trừ khi nền tảng quy định khác). Chỉ dùng cho backend (frontend: `CLI_USAGE`); CLI cũ từ chối hai option này với `CLI_USAGE`. Workspace chưa hỗ trợ bỏ qua khai báo và không in dòng `Runs on:`.
- Khi version `READY` và Workspace có đo, publish in **Load profile**: kích thước và thời gian nạp nguội của module đầy đủ và SDK dùng chung, số phần và số điểm vào có phần theo từng loại, dòng `Runs on:`, các file có trong mọi phần vì chạy code lúc nạp (kèm chuỗi `via`), các phần nạp chậm nhất, điểm vào không có phần của file riêng kèm lý do, và cảnh báo kèm `Hint:`. `--json` trả kèm object `loadProfile`. Cảnh báo không làm publish thất bại. Từ CLI `0.23.0`, dưới mỗi cảnh báo `RUNTIME_V2_*` CLI in các chỗ Workspace tìm thấy (tối đa 20, dạng `file:line construct`, kèm `via` cho lời gọi lúc module nạp), số chỗ còn lại và một dòng gợi ý đọc hướng dẫn tương thích Runtime V2; mã cảnh báo CLI chưa biết được in kèm `message`; `--json` giữ `count` và `findings` của cảnh báo khi Workspace gửi (không có dòng gợi ý). Xử lý: [Cảnh báo lúc publish](runtime-v2-compatibility.md#10-cảnh-báo-lúc-publish). Ví dụ đầy đủ và bảng dòng `Runs on:`: mục [Đọc Load profile](keep-module-fast-to-load.md#6-đọc-load-profile).
- Publish lâu hơn trước vì dựng và đo phần, tuỳ kích thước: module nhỏ thêm vài giây, module vài MB khoảng 10–25 giây; bước dựng phần dừng ở 45 giây.
- Starter đưa `cogover.json` vào `.gitignore`: khai báo `entryPointParts` thì ghi cùng giá trị vào `cogover.example.json` (được commit) và ghi quyết định vào `docs/`, theo mục [Giữ khai báo trong repository](keep-module-fast-to-load.md#52-giữ-khai-báo-trong-repository). Version sẽ activate publish bằng giá trị trong `cogover.json`; `--parts`/`--no-parts` chỉ cho lần publish thử.
- Bố cục `src/` gợi ý để có phần: `main.ts` chỉ import, gom `triggers`/`jobs`/`actions` và gắn router con; `triggers/`, `jobs/`, `actions/` mỗi điểm vào (hoặc nhóm nhỏ liên quan) một file; `routers/` chỉ `createRouter()` và đăng ký route; `handlers/`, `lib/`, `data/` cho hàm xử lý, logic dùng chung và bảng dữ liệu lớn. Tên thư mục không bắt buộc; chi tiết ở mục [Bố cục gợi ý](keep-module-fast-to-load.md#31-bố-cục-gợi-ý).

## Lệnh secrets, inbound và jobs

Ba nhóm lệnh thao tác trên backend Project của `cogover.json` gần nhất, cần Workspace API key có quyền SuperAdmin và Workspace đã bật tính năng tương ứng (`SECRETS_DISABLED`, `JOBS_DISABLED` thì báo dependency). Cách dùng đầy đủ: [Secrets và credentials quick start](get-started-secrets-and-credentials.md), [Inbound webhook quick start](get-started-inbound-webhooks.md), [Background job quick start](get-started-background-jobs.md).

```bash
cogover-dev secrets set <name> [--kind opaque|bearer|basic|header] [--header-name <Header>] [--allowed-host <host>]... [--value-stdin | --value-file <path>]
cogover-dev secrets list [--json]
cogover-dev secrets delete <name> [--yes]

cogover-dev inbound create <name> [--mode key|hmac] [--route-prefix /hooks/<route>] [--expires-at <ISO-8601>] \
  [--hmac-header <Header> --hmac-prefix <prefix> --hmac-timestamp-header <Header> --hmac-tolerance <seconds> --hmac-encoding hex|base64 --hmac-secret-stdin] [--json]
cogover-dev inbound list [--json]
cogover-dev inbound rotate <inbound-id>
cogover-dev inbound revoke <inbound-id> [--yes]

cogover-dev jobs runs [--job <key>] [--status PENDING|RUNNING|SUCCEEDED|FAILED] [--page <n>] [--page-size <n>] [--json]
cogover-dev jobs run <run-id> [--json]
cogover-dev jobs enqueue <key> [--payload-file <path>] [--delay-ms <n>] [--idempotency-key <key>]
cogover-dev jobs schedules [--json]
```

- Giá trị secret và HMAC secret chỉ đi qua prompt ẩn, stdin hoặc file; không có option truyền giá trị trên dòng lệnh và không in ra. `secrets set` tạo mới hoặc cập nhật giá trị của mục cùng tên (tăng `valueVersion`, giữ thiết lập không truyền); `list` chỉ trả metadata.
- `inbound create` in URL webhook; ở chế độ `key`, `inboundKey` chỉ hiển thị đúng một lần khi create/rotate (dạng JSON với `--json`). Không thu vào tool log, chat hay báo cáo; chuyển cho bên gửi qua kênh an toàn. `revoke` là vĩnh viễn.
- `jobs enqueue` tạo run thật trên version active; `jobs runs`/`jobs run` chỉ trả metadata và kích thước payload, không trả nội dung payload. Thêm `--json` khi cần xử lý kết quả bằng chương trình.

## Lưu source trên Git server của Workspace

Mỗi Workspace có Git server tại `https://<WORKSPACE_DOMAIN>/git/`; mỗi Project có tối đa một repository. Cần CLI từ `0.21.0` và Git:

```bash
cogover-dev git setup [--remote <name>] [--no-remote] [--no-create]
cogover-dev git token create [--name <name>] [--print-token]
cogover-dev git token list [--account <account-id>]
cogover-dev git token delete <id> [--account <account-id>] [--yes]
```

- Mặc định lưu source của mọi Project lên repository này, trừ khi người dùng không muốn. Lần đầu báo người dùng repository nào và ai xem được (SuperAdmin, collaborator của repository).
- `git setup` chạy một lần trong thư mục có `cogover.json` (backend và frontend riêng), dùng cùng Workspace API key với `publish`: tạo repository và tài khoản Git nếu chưa có, lưu access token vào credential store của hệ điều hành, `git init` khi cần, cấu hình credential helper và thêm remote `origin`, hoặc `cogover` khi `origin` trỏ nơi khác. Lệnh không commit hay push.
- Commit và push: bản khởi tạo, mỗi tính năng hoặc lần sửa lỗi đã qua test local, trước mỗi lần publish. Activate xong thì gắn tag `cogover-<VERSION_ID>` vào commit đã publish và push tag. Push không publish version.
- Trước commit đầu, `.gitignore` phải loại `.env*`, `.cogover-session.curl`, file phiên và artifact của lần chạy E2E (trace, HAR, video, screenshot, báo cáo, log chạy, file lưu ID record đã tạo; có thể chứa cookie phiên hoặc dữ liệu thật), `node_modules/`, `dist/`, ZIP; mỗi lần commit xem lại file staged. Tài liệu, ảnh và script E2E được commit vào repository theo [Bố cục repository](#bố-cục-repository).
- Chỉ push lên remote do `git setup` cấu hình, không force push; push bị từ chối thì `git pull --rebase` rồi push lại, có conflict thì dừng và báo người dùng.
- Không lưu được (Workspace chưa bật hoặc chưa hỗ trợ Git, chưa cài Git, `CREDENTIAL_STORE_UNAVAILABLE`, không phải SuperAdmin) thì báo một lần rồi làm tiếp, không tự cài phần mềm hay nới quyền. Thiếu credential store: cài lại CLI bằng `npm install --global @cogover/dev-cli --allow-scripts=keytar` (npm từ 12). Git gọi `cogover-dev git credential`, nên CLI phải có trên `PATH`.
- Token chỉ nằm trong credential store: không in, ghi file, đưa vào URL remote hay commit; `--print-token` chỉ khi người dùng cần token cho công cụ khác. Quản lý repository qua API: mục Repository của module trong [Backend API Reference](custom-backend-module-api-reference.md#repository-của-module) và [Frontend API Reference](custom-frontend-module-api-reference.md#repository-của-module).

## Bố cục repository

Mỗi Project (thư mục có `cogover.json`) là một repository; file nằm ngoài thư mục Project không thuộc repository nào và không được lưu. Full-stack có một repository cho backend và một cho mỗi frontend: thư mục cha (nếu có) chỉ chứa các thư mục Project, ví dụ `backend/` và `frontend/`; không đặt tài liệu, ảnh, E2E hay file nào khác của dự án ở thư mục cha hoặc thành project ngang hàng. Quy tắc áp dụng cả khi người dùng chưa lưu source lên Git.

| Nội dung | Repository và thư mục |
|---|---|
| Tài liệu chỉ thuộc một phía | `docs/` của repository đó |
| Tài liệu chung cho các phía (contract API, kiến trúc, bàn giao) | `docs/` của repository backend; README của frontend dẫn tới tài liệu này. Dự án không có backend thì đặt ở repository frontend |
| Ảnh, font, icon dùng trong giao diện | Repository frontend, nơi build đóng gói được (`src/assets/` với template) |
| Ảnh minh hoạ tài liệu (screenshot, sơ đồ) | Cùng repository với tài liệu dùng nó, ví dụ `docs/images/`, tham chiếu bằng đường dẫn tương đối |
| E2E gọi API của backend (route, trigger, job, action, webhook trên Workspace) | `e2e/` của repository backend |
| E2E trên trình duyệt, kể cả luồng đi từ frontend tới backend | `e2e/` của repository frontend đang được kiểm thử |
| File phiên, artifact và log của lần chạy test, file lưu ID record đã tạo | Không commit: thêm vào `.gitignore` của repository chứa E2E |

- `docs/` và `e2e/` nằm ngoài `src/` nên không vào ZIP publish: backend chỉ đóng gói `src/`, frontend chỉ đóng gói `dist/`. Tài liệu và test không chứa credential, cookie hay token; cấu hình E2E qua biến môi trường.
- E2E chạy bằng lệnh riêng (ví dụ `npm run test:e2e`), không nằm trong `npm test` hay lệnh unit test và không tính vào coverage, vì E2E gọi Workspace thật và có thể ghi dữ liệu. E2E có `tsconfig` riêng (ví dụ `e2e/tsconfig.json`) và không nằm trong `include` của tsconfig ứng dụng, để build, typecheck, lint và `npm run dev` của ứng dụng không phụ thuộc dependency của E2E.
- Sub-agent E2E và sub-agent Review backend chỉ tạo/sửa file trong `e2e/` của repository được giao và không commit; agent chính xem lại rồi commit `e2e/`. Sub-agent Frontend/Backend không sửa file trong `e2e/` và không stage thư mục này trong commit của mình.

## Tạo session cho cURL

Chạy trong project có `cogover.json` trỏ tới Workspace đích:

```bash
cogover-dev auth session --format curl --output .cogover-session.curl
```

- Luôn dùng `--output` trong tác vụ của agent: không có `--output`, credential xuất ra stdout và không được thu vào tool log/câu trả lời; không dùng shell redirection thay `--output`.
- CLI ghi file mới mode `0600` trên POSIX và thêm rule `.gitignore`; file chứa ba cookie `HttpSessionId`, `XSRF-TOKEN`, `AuthToken` cùng hai header CSRF/XSRF bằng `XSRF-TOKEN`. CLI từ chối ghi đè file đã có, symlink và file tracked: tên đã tồn tại thì chọn tên mới dùng nhất quán ở cURL, hoặc chỉ xóa file session cũ do chính tác vụ tạo khi đã dùng xong.
- File chứa **session thật**, chỉ gửi đến đúng origin đã tạo phiên. Không đính kèm, mở/in nội dung, commit hay đưa vào ZIP; xóa sau khi dùng. CLI không tự refresh file export: tạo file mới trước thời điểm hết hạn CLI báo hoặc khi phiên bị revoke. Auth expiry tính theo giây, khác timestamps project/version tính theo millisecond.
- Session là danh tính do Workspace API key xác thực: không thể chọn tùy ý user và không mặc nhiên trùng caller của Project key. Không kết luận quyền user thường bằng test với phiên admin.

## Mẫu bàn giao backend

Điền domain/slug/route/method và payload thực sự đã kiểm thử. Ví dụ dùng route POST `/lookup`, chỉ hợp lệ khi backend đã đăng ký route đó; request tới root project bỏ toàn bộ `/lookup`, không thêm dấu `/` cuối. Tạo `request.json` theo input schema, không kèm secret.

```bash
cogover-dev auth session --format curl --output .cogover-session.curl
curl --silent --show-error --include \
  --config .cogover-session.curl \
  --request POST 'https://<WORKSPACE_DOMAIN>/api/v1/ts-projects/<PROJECT_SLUG>/lookup' \
  --header 'x-req-type: 9' \
  --header 'x-req-service: 3' \
  --header 'Content-Type: application/json' \
  --data-binary @request.json
```

- Không dùng `--location`, `--verbose` hoặc `--trace` cho request này (chuyển tiếp/lộ credential).
- Routing không nằm trong file export, truyền theo endpoint: `x-req-service` `3` cho production active version, `4` cho quản lý project/version/policy/key, `6` cho preview chính xác version. `x-req-type: 9` bắt buộc với cả ba service và không phải `x-req-service: 6`; request production giữ service `3`.
- Production (`x-req-type: 9`) trả trực tiếp kết quả handler như local, không có transport envelope; không tự bọc `body` vào request production. Preview dùng envelope riêng gồm `input`, `versionId`, `mode`, `showDebugData` theo Backend API Reference.
- Route ghi dữ liệu: thêm `Idempotency-Key` riêng cho từng thao tác, giữ key khi retry cùng thao tác và dùng key mới cho thao tác khác; ghi rõ mẫu cURL ghi dữ liệu thật và output dự kiến. GET dùng query/params theo contract route, không gửi POST/body mẫu một cách máy móc. Response text/binary: bàn giao cách đọc/lưu đúng content type.
- Bàn giao cả lệnh tạo session và lệnh cURL, không bàn giao file session chứa credential. Backend đã deploy không cần chạy local server hoặc đăng nhập Project key để dùng cURL production.

## Xử lý lỗi và retry

- CLI im lặng chờ credential quá thời hạn hợp lý (ví dụ hơn 60 giây) trong khi đọc key trực tiếp từ native store vẫn thành công: không mặc định key sai. Kiểm tra prompt/credential service; dừng lệnh đang chờ, đọc project/version để xác định có mutation hay chưa, rồi dùng fallback `.env` riêng tư chứa `COGOVER_API_KEY` đúng như CLI hỗ trợ: chuyển key trong tiến trình an toàn, không in secret, không truyền literal key trong shell command; giữ nguyên entry có sẵn, hạn chế quyền file (0600 trên POSIX), bảo đảm Git ignore, không đóng gói file; chỉ dọn entry/file do tác vụ thêm khi kết thúc. Đã có version hoặc trạng thái publish chưa rõ thì theo dõi version đó thay vì publish thêm. Đây là lỗi credential store của môi trường, không phải lý do tắt TLS hoặc xin key mới.
- Python HTTPS client báo thiếu CA nhưng system curl xác minh TLS bình thường: dùng curl hoặc CA bundle phù hợp, không tự tắt TLS toàn cục.
- `401`: đối chiếu origin, hạn phiên và tạo lại phiên; không xin lại Workspace API key trước khi kiểm tra credential đã có.
- `403`: kiểm tra caller, quyền dữ liệu, quyền SuperAdmin cho management/preview, key ceiling và policy snapshot theo thao tác. Không sửa quyền rộng để làm test xanh.
- `409`: đọc project/version/idempotency state; không lặp create/publish vô hạn hoặc thay key để né xung đột chưa rõ.
- `READY` nhưng invocation thất bại: kiểm tra active version, route/method, identity approval, input và SDK capability.
- Timeout hoặc `writesMayHaveCompleted`: đối chiếu bản ghi/hiệu ứng bên ngoài trước retry; HTTP lỗi không bảo đảm chưa ghi. Idempotency không tạo transaction cho nhiều writes.
- HTTP status và mã lỗi body: production trả đúng HTTP status handler đã chọn (`400`, `404`, `409`, `422`...) như local; body lỗi là body của response, có `r` bằng HTTP status và `code` (ví dụ `NOT_FOUND`, `VALIDATION_ERROR`). Kiểm tra cả HTTP status lẫn `code`, không xử lý body lỗi như dữ liệu thành công; `x-proxy-error: 1` nghĩa là lỗi của Authorization Server, không phải của handler. Với `x-req-type: 9`, status, header và body text, bytes, mảng hoặc rỗng đều tới client nguyên vẹn như local.
- Custom response cũng cần kiểm chứng: `response.json(body, { status })` giữ status trên production như local khi body là JSON object. `response.ok` của HTTP client chưa đủ xác định thành công: kiểm tra thêm contract nghiệp vụ đã định nghĩa; không coi mọi field tên `ok` hoặc `code` trong dữ liệu bất kỳ là quy tắc lỗi chung.
- Local khác production: kiểm tra SDK/CLI version, caller, mode và header routing (`x-req-type: 9`) trước khi kết luận lỗi nghiệp vụ.
