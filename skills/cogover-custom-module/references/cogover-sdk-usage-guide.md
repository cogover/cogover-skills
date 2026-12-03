# Hướng dẫn sử dụng `@cogover/sdk`

Snapshot tài liệu `@cogover/sdk` `0.16.0` ngày `2026-10-13`, bổ sung `categories` của `notifications.send` (`0.17.0`) ngày `2026-10-23`, `router.route()` gắn router con và mục Giữ module nạp nhanh (`0.18.0`, khai báo `entryPointParts` cần Dev CLI từ `0.22.0` và Workspace hỗ trợ) ngày `2026-11-20`, mục Định dạng số, tiền và ngày giờ cùng các câu Runtime V2 ở mục Giữ module nạp nhanh theo `0.19.0` ngày `2026-12-02`, hàm múi giờ IANA theo `0.20.0` ngày `2026-12-03` (xem thêm [Tương thích Runtime V2](runtime-v2-compatibility.md)), đi kèm [SDK API reference](cogover-sdk-api-reference.md). Sub-agent backend đọc trước khi code để nắm mẫu handler, chọn field khi đọc record (`fields` bắt buộc, `"*"`), đọc record liên kết (`expandLookups`), đếm/tổng hợp record (`records.aggregate`), ngân sách của một lần thực thi (capability call, lời gọi cục bộ, record đọc/ghi, đọc mức đã dùng bằng `limits.usage()`), filter, fetch, secret/credential, mã hoá/giải mã và chữ ký (AES, RSA, ECDSA), định dạng số/tiền/ngày giờ và sắp xếp tiếng Việt không cần `Intl` (`formatNumber`, `formatVnd`, `formatUsd`, `formatDate`, `compareVietnamese`, `sortVietnamese`), múi giờ IANA (`formatInTimeZone`, `toZonedParts`, `fromZonedParts`...), state, lock, push message (làm mới record, toast, message ngầm), background job (enqueue, lịch cron, retry), Custom Module Action cho Process và AI Agent gọi (`defineAction`, schema builder `s`, `effect`, danh tính chạy), khởi chạy Process và AI Agent từ code (`processes.start`/`agents.start`, job nhận kết quả `onComplete`/`onResult`, mục `processes`/`agents` của identity policy, `deliverTo` để agent chủ động nhắn chat cho một nhân sự và kết quả `delivery`), gửi notification và email (người nhận, notification channel, danh mục thông báo `categories`, hộp thư gửi, grant `email` trong identity policy, idempotency key), đọc cơ cấu tổ chức (phòng ban, vị trí, nhân sự, chuỗi quản lý, kiểm tra người duyệt), chọn danh tính, cho phép thao tác theo role của người gọi (Super Admin, danh sách role), record trigger (before-change và after-change), TypeScript config (TypeScript 5.0 trở lên), router (gắn router con bằng `router.route()`), tổ chức file để module nạp nhanh (phần theo điểm vào, quy tắc code chạy lúc nạp, khai báo `entryPointParts`) và nhận webhook; contract chi tiết theo API reference. Object, field và giá trị trong ví dụ chỉ minh họa.

## Custom Backend Module là gì?

**Custom Backend Module** bổ sung logic nghiệp vụ chạy phía server cho một
Cogover Workspace. Module có thể xử lý request, kiểm tra hoặc chuyển đổi dữ liệu,
tự động hoá thao tác record, kiểm tra hoặc điều chỉnh record trước khi lưu, cung
cấp HTTP route hoặc tích hợp Cogover với dịch vụ bên ngoài. Đây là loại module khác với Custom Frontend Module, vốn dùng để xây
dựng giao diện người dùng.

Custom Backend Module được viết bằng TypeScript. `@cogover/sdk` cung cấp type và
API để làm việc với execution hiện tại, dữ liệu Workspace, schema metadata,
logging, outbound HTTPS request, state, distributed lock, push message tới web
client, background job, secret, mã hoá, inbound webhook, Process và AI Agent, và
action mà Process và AI Agent gọi. Cogover thực thi module
theo quyền và giới hạn tài nguyên đã cấu hình cho project.

Quy trình phát triển thông thường:

1. Tạo project TypeScript và cài `@cogover/sdk`.
2. Sinh `workspace.d.ts` để Object và field trong Workspace có type an toàn.
3. Implement default handler và các record trigger của module, rồi typecheck trên
   máy local.
4. Publish module lên Cogover, cấu hình quyền và gọi module qua trigger hoặc HTTP
   route phù hợp.

## Cài đặt và typecheck

```bash
npm install @cogover/sdk
npx tsc --noEmit
```

Đặt declaration `workspace.d.ts` được sinh từ Object metadata cạnh source của
script trong project TypeScript. Typecheck cần TypeScript 5.0 trở lên.

## Bắt đầu nhanh

Ví dụ này giả định `workspace.d.ts` đã khai báo Object `order` và các field được
sử dụng bên dưới.

```typescript
import { defineScript, NotFoundError } from "@cogover/sdk";

interface Input { recordId: string }
interface Output { recordId: string; total: number }

export default defineScript<Input, Output>(async ({ input, data, log }) => {
  const orders = data.object("order");
  const order = await orders.records.get(input.recordId, {
    fields: ["subtotal", "tax", "status"],
  });
  if (!order) throw new NotFoundError("order", input.recordId);

  const total = (order.fields.subtotal ?? 0) + (order.fields.tax ?? 0);
  await orders.records.update(order.id, { status: "processed", total });
  log.info("Order processed", { recordId: order.id, total });
  return { recordId: order.id, total };
});
```

Sinh `workspace.d.ts` từ Object Info metadata và đưa file này vào project
TypeScript của module. Thông tin xác thực của Cogover không được đưa vào code của
module. Quyền truy cập dữ liệu và dịch vụ bên ngoài tuân theo quyền và giới hạn đã
cấu hình cho project.

Runtime áp dụng quyền theo Object, operation và field, hạn mức số capability call,
dung lượng dữ liệu và thời gian chạy cho toàn bộ vòng đời async của handler.

## Đọc danh tính hiện tại và Workspace

Dùng snapshot bất biến `invocation` khi logic cần danh tính hoặc Workspace mà
Cogover đã xác định. Thao tác này không gửi yêu cầu tới Data API:

```typescript
export default defineScript(({ invocation }) => {
  const {workspace} = invocation;
  if (invocation.identity === "system") {
    return {workspaceId: workspace.id, user: null};
  }
  return {
    workspaceId: workspace.id,
    workspaceName: workspace.name,
    accountId: invocation.user.accountId,
    personnelId: invocation.user.membership.personnelId,
  };
});
```

Dùng [`org`](#đọc-phòng-ban-vị-trí-và-quản-lý) cho phòng ban, vị trí và quản lý;
chỉ dùng Record API khi cần các field Personnel mới nhất khác như custom field. Snapshot chỉ chứa các field đã
được tài liệu hoá, không chứa thông tin xác thực thô hay credential của Cogover.

### Cho phép thao tác theo role trong Workspace

`invocation.user.membership` còn cho biết người gọi có phải Super Admin của
Workspace hiện tại hay không và đang giữ những role nào trong Workspace đó. Ví dụ,
chỉ cho phép duyệt khi người dùng là Super Admin hoặc có role người duyệt:

```typescript
const APPROVER_ROLE_ID = "RO0000000001";

export default defineScript(({ invocation }) => {
  const user = invocation.user;
  const canApprove = user !== null && (user.membership.isSuperAdmin
    || user.membership.roles.some((role) => role.id === APPROVER_ROLE_ID));
  if (!canApprove) {
    return {approved: false, reason: "Only approvers can approve this order"};
  }
  return {approved: true};
});
```

- Các giá trị mô tả role của người gọi trong Workspace hiện tại. Mỗi role chỉ có
  `id` và `name`; quyền của role không được cung cấp.
- So sánh role theo `id`, không theo tên: role có thể được đổi tên và `id` của
  role khác nhau giữa các Workspace.
- Cogover vẫn kiểm soát quyền truy cập record và field theo danh tính của người
  dùng. Hãy dùng các field này cho quy tắc nghiệp vụ, không thay thế cho quy tắc
  bảo mật.
- Invocation HTTP phản ánh role tại thời điểm gửi request. Record trigger và
  background job có thể nhận thay đổi role chậm tối đa khoảng một phút.
- Khi phát triển local bằng Cogover Dev CLI, các giá trị được lấy lúc development
  session bắt đầu. Hãy khởi động lại `cogover-dev` để nhận thay đổi role.
- Invocation `system` và `inbound` có `user: null` nên không có membership.

## Đọc phòng ban, vị trí và quản lý

`org` trả lời các câu hỏi về cơ cấu mà không cần đọc record: ai thuộc phòng ban nào,
vị trí nào được áp dụng và ai quản lý ai. Thêm `withDisplay: true` khi cần cả tên, ví
dụ để hiển thị lên màn hình.

```typescript
export default defineScript(async ({ org, invocation, input }) => {
  const { ownerId, departmentId } = input as { ownerId: string; departmentId: string };
  const callerId = invocation.user?.membership.personnelId;
  if (callerId === undefined) {
    return { approved: false, reason: "Only a user can approve this order" };
  }
  // Chỉ quản lý của người phụ trách đơn, trong phòng ban của đơn, mới được duyệt.
  if (!await org.isManagerOf(callerId, ownerId, { departmentId })) {
    return { approved: false, reason: "Only a manager of the owner can approve this order" };
  }
  return { approved: true };
});
```

Lấy danh sách người duyệt của một nhân sự, gần nhất trước, kèm tên:

```typescript
const [chain] = await org.personnel.managerChain(ownerId, {
  departmentId,
  accountOnly: true,   // người duyệt cần có tài khoản
  withDisplay: true,
});
const approvers = chain?.tiers.flatMap(tier =>
  tier.personnel.map(person => ({ id: person.id, name: person.display?.name }))) ?? [];
```

- `level` đánh dấu quản lý: `0` là nhân viên, `1` là cấp quản lý cao nhất của phòng
  ban, `2` là cấp cao nhì. Chuỗi quản lý đi từ phòng ban của nhân sự lên phòng gốc, và
  mọi quản lý của phòng cha đều đứng trên quản lý của các phòng con.
  `vacantDepartmentIds` cho biết những phòng ban không có quản lý.
- Câu trả lời về cấu trúc được lấy từ bộ nhớ và phản ánh thay đổi sau vài giây.
  `withDisplay` tốn tối đa thêm một lần đọc cho mỗi loại dữ liệu; tên theo ngôn ngữ
  của người gọi, trừ khi bạn truyền `language`.
- Đọc nhiều nhân sự bằng `org.personnel.getMany` hoặc một trang
  `org.departments.members` thay vì gọi `get` trong vòng lặp.
- `org` dùng được trong script, trigger (kể cả before-change) và job. Lần thực thi
  không có user cần `allowInternalSystem: true` trong identity policy của project.
- Với các field nhân sự khác như custom field, dùng `data.object("personnel")`, nơi
  quyền record được áp dụng.

## Chọn field cần đọc

Mọi lệnh đọc phải nêu field: các slug mà script dùng, hoặc `"*"` cho mọi field mà danh
tính đang dùng được đọc (với `data.asUser()` hoặc `data.asSystem()`, chỉ các field được
identity policy của project cho phép). Lệnh đọc không có `fields` ném
`ValidationError` (`fields is required: pass field slugs or "*" (@cogover/sdk
0.13.0+)`) trước khi gửi bất cứ gì.

```typescript
const order = await orders.records.get(orderId, { fields: ["code", "amount"] });
const amount = order?.fields.amount; // number | null | undefined
// order?.fields.status không compile được: field này không được yêu cầu.
const everything = await orders.records.get(orderId, { fields: "*" });
```

Nên dùng danh sách field thay cho `"*"`: lệnh đọc trả ít dữ liệu hơn, và kết quả `"*"`
lớn, nhất là từ `getMany` hoặc `list`, có thể vượt giới hạn 1 MiB của một lời gọi.

## Lọc và sắp xếp record

```typescript
import { and, defineScript } from "@cogover/sdk";

export default defineScript(async ({ data }) => {
  const orders = data.object("order");
  return orders.records.list({
    fields: ["code", "status", "total"],
    where: and(
      orders.fields.status.in(["new", "nurturing"]),
      orders.fields.is_active.eq(true),
      orders.fields.total.gte(1_000_000),
    ),
    orderBy: [orders.fields.updated.desc()],
    limit: 50,
  });
});
```

## Đọc nhiều record theo ID

`records.getMany` đọc tối đa 200 record bằng một capability call. `fields` là bắt
buộc, và các ID không đọc được sẽ được báo lại thay vì bị bỏ qua:

```typescript
const accounts = data.object("account");
const { records, missingIds } = await accounts.records.getMany(accountIds, {
  fields: ["name", "credit_limit"],
});
const accountById = new Map(records.map(record => [String(record.id), record]));
if (missingIds.length > 0) log.warn("Accounts could not be read", { missingIds });
```

ID trùng chỉ được gửi một lần. Thứ tự của `records` không bảo đảm trùng với `ids`, vì
vậy hãy tra cứu record theo `id`. Nên dùng `getMany` thay cho việc gọi `get` trong
vòng lặp: mỗi capability call và mỗi record đọc đều được tính vào ngân sách của lần
thực thi.

## Đọc record liên kết

Giá trị lookup là `{ id, name: "", objectSlug }` trừ khi lệnh đọc yêu cầu record liên
kết, và `system.createdBy.name` cũng là `""`. Dùng `expandLookups` khi script cần tên
hoặc field của record liên kết:

```typescript
const order = await orders.records.get(orderId, {
  fields: ["code", "customer"],
  expandLookups: { customer: ["credit_limit", "tier"] },
});
const customer = order?.fields.customer;
log.info("Customer", { name: customer?.name, creditLimit: customer?.fields?.credit_limit });
```

`expandLookups: true` mở rộng mọi lookup trong các field được trả về. Record liên kết
được đọc một cấp, tối đa 1.000 record mỗi lời gọi, bằng cùng danh tính và quyền với
lệnh đọc; record liên kết không đọc được giữ `name: ""` và không có `fields`. Mở rộng
phải đọc thêm dữ liệu, nên chỉ mở rộng lookup mà script dùng. Giá trị `new` và `old`
của record trigger đã có sẵn tên lookup.

## Đếm và tính tổng record

`records.aggregate` trả số lượng, tổng, trung bình, giá trị nhỏ nhất hoặc lớn nhất mà
không đọc record, có thể nhóm theo tối đa ba field:

```typescript
const byStatus = await orders.records.aggregate({
  where: orders.fields.total.gt(0),
  groupBy: ["status"],
  metrics: { orders: { count: "id" }, revenue: { sum: "total" } },
});
for (const group of byStatus.groups) {
  log.info("Orders by status", { status: group.key.status, ...group.values });
}
```

Không có `groupBy` thì kết quả là `{ values }`. Client của `data.asUser()`, cũng như
`data.object()` trong trigger hoặc job chạy dưới danh tính một người dùng hoặc trong
Development Session local do `cogover-dev run` khởi động, không nhóm được và chỉ hỗ trợ
metric đếm và metric trên field số; ở đó hãy dùng `data.asSystem()`, hoặc thử phần nhóm
trên version đã publish.
Aggregate cập nhật theo các lệnh ghi record sau khoảng
một giây, nên record vừa lưu có thể chưa được tính. Xem
[Aggregate](cogover-sdk-api-reference.md#aggregate) để biết mọi metric và giới hạn.

## Gọi API ngoài bằng `fetch`

```typescript
import { defineScript, fetch } from "@cogover/sdk";

interface Input {
  externalToken: string;
  orderId: string;
}

export default defineScript<Input>(async ({ input }) => {
  const response = await fetch("https://api.example.com/v1/orders", {
    method: "POST",
    headers: {
      authorization: `Bearer ${input.externalToken}`,
      "content-type": "application/json",
    },
    body: JSON.stringify({ id: input.orderId }),
    timeoutMs: 5_000,
  });
  if (!response.ok) return { status: response.status };
  return response.json();
});
```

API tương thích Fetch này dùng lớp network do Cogover quản lý, không cung cấp quyền
network Node.js không giới hạn. Chỉ hỗ trợ URL HTTPS public trên port 443 hoặc trên port
khác mà quản trị viên Workspace đã duyệt đúng origin cho project. V1 không follow
redirect, không cookie jar, không streaming/WebSocket, không IP literal/URL userinfo
và không cho cấu hình proxy, dispatcher, agent, DNS hoặc TLS. Request và response
đều có giới hạn. Với thao tác ghi ra API ngoài, dùng idempotency key của API đích;
timeout hoặc mất response không chứng minh remote chưa xử lý request.

## Dùng secret và credential

Không đặt API token trong source code hay trong input của request. Quản trị viên
lưu chúng cho project qua management API của Cogover, dưới một trong hai dạng:

- **Credential** chỉ dùng cho `fetch`. Ghi tên vào `credential` và Cogover thêm
  header xác thực — `Authorization: Bearer …`, `Authorization: Basic …` hoặc một
  header tuỳ chỉnh — vào request. Code không bao giờ thấy giá trị, và credential chỉ
  được gửi tới các host mà quản trị viên cho phép.
- **Secret** được đọc bằng `secrets.get` khi code cần chính giá trị đó, ví dụ để
  tạo chữ ký hoặc header không chuẩn.

```typescript
import { defineScript, fetch } from "@cogover/sdk";

export default defineScript<{ orderId: string }>(async ({ input, secrets, crypto }) => {
  // Nên dùng: token do Cogover thêm vào và không bao giờ đi vào code.
  const response = await fetch("https://erp.example.com/v1/orders", {
    method: "POST",
    credential: "erp_api",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ id: input.orderId }),
  });

  // Khi cần chính giá trị, đọc secret và ký bằng nó.
  const body = await response.text();
  const signature = await crypto.hmacSha256({ secret: "partner_signing_key" }, body);
  const apiKey = await secrets.get("partner_api_key");
  await fetch("https://partner.example.com/events", {
    method: "POST",
    headers: { "x-api-key": apiKey, "x-signature": signature },
    body,
  });
  return { status: response.status };
});
```

`crypto.hmacSha256({ secret: name }, data)` ký bằng secret mà không cần đọc giá
trị, đủ cho hầu hết chữ ký. Không bao giờ ghi secret vào log, record, state hay
response, và ưu tiên credential thay vì `secrets.get` mỗi khi giá trị chỉ cần cho
một HTTP header. Secret và credential không dùng được trong trigger before-change.

## Mã hoá, giải mã và ký dữ liệu

`crypto` còn mã hoá và ký bằng các key nằm trong secret của project. Truyền
`{ secret: name }` làm key: Cogover resolve key đó và giá trị không bao giờ đi vào
code.

```typescript
import { createRouter, crypto, fetch } from "@cogover/sdk";

const router = createRouter();
router.post("/payments", async ({ request, response }) => {
  // AES-256-GCM với IV ngẫu nhiên; đối tác nhận ciphertext và IV.
  const aesKey = { secret: "partner_aes_key", encoding: "base64" } as const;
  const sealed = await crypto.aesEncrypt(aesKey, JSON.stringify(request.body));

  // RSA: mã hoá giá trị nhỏ bằng public key của đối tác, ký bằng private key của mình.
  const cardToken = await crypto.rsaEncrypt({ secret: "partner_public_key" }, "4111111111111111");
  const body = JSON.stringify({ ...sealed, cardToken });
  const signature = await crypto.sign("RSA-SHA256", { secret: "our_signing_key" }, body);
  const reply = await fetch("https://partner.example.com/payments", {
    method: "POST",
    headers: { "content-type": "application/json", "x-signature": signature },
    body,
  });

  // Xác minh chữ ký ECDSA của đối tác trước khi tin phản hồi.
  const replyBody = await reply.text();
  const valid = await crypto.verify("ECDSA-SHA256", { secret: "partner_public_key_ec" }, replyBody,
    reply.headers.get("x-signature") ?? "");
  return valid ? response.json(JSON.parse(replyBody)) : response.empty({ status: 502 });
});
export default router.toHandler();
```

- `aesEncrypt`/`aesDecrypt` mặc định dùng AES-GCM; `mode: "CBC"` dành cho các hệ
  thống bắt buộc dùng nó. Không truyền `iv` để mỗi lần mã hoá dùng một IV ngẫu
  nhiên mới.
- `rsaEncrypt`/`rsaDecrypt` mặc định dùng RSA-OAEP với SHA-256 và chỉ mã hoá được
  tối đa vài trăm byte; dữ liệu lớn hơn hãy mã hoá bằng AES và chỉ mã hoá AES key
  bằng RSA.
- `sign`/`verify` hỗ trợ RSA (PKCS #1 v1.5 và PSS) và ECDSA, kể cả dạng `base64url`
  và `ieee-p1363` mà JWT dùng. `verify` trả về `false` với chữ ký sai định dạng thay
  vì ném lỗi.
- Giải mã thất bại ném `CogoverApiError` với `code: "DECRYPTION_FAILED"`.
- Key là văn bản PEM lưu trong secret: private key lưu chưa mã hoá ở dạng PKCS #8,
  PKCS #1 hoặc SEC1; public key có thể là certificate. RSA key phải dài 2048 đến
  4096 bit, EC key dùng P-256, P-384 hoặc P-521.

Khi key lấy từ secret, các thao tác này tuân theo quy tắc của secret và không dùng
được trong trigger before-change. API reference mô tả mọi tuỳ chọn và tên thuật
toán JWT tương ứng.

## Định dạng số, tiền và ngày giờ

Runtime V2 không có `Intl`, và các phương thức locale (`toLocaleString`,
`toLocaleDateString`, `toLocaleTimeString`, `localeCompare`) bỏ qua locale và
tùy chọn ở đó. Từ 0.19.0, SDK có các hàm cho cùng chuỗi kết quả ở mọi nơi:

```typescript
import { formatDate, formatNumber, formatUsd, formatVnd, sortVietnamese } from "@cogover/sdk";

formatNumber(1234567.891);                          // "1.234.567,891"
formatNumber(1234567.891, "en", 2);                 // "1,234,567.89"
formatVnd(1234567);                                 // "1.234.567 ₫"
formatUsd(-1234.5);                                 // "-$1,234.50"
formatDate(record.createdAt, "dd/MM/yyyy HH:mm");   // theo GMT+7
sortVietnamese(customers, (customer) => customer.name);
```

Các hàm ném `TypeError` với giá trị không phải số hay ngày, nên field `null`
không bị định dạng nhầm. Code import chúng chỉ publish được trên Workspace mà
Cogover đã hỗ trợ SDK 0.19.0. Xem
[Định dạng và sắp xếp](cogover-sdk-api-reference.md#định-dạng-và-sắp-xếp).

Từ 0.20.0, SDK còn làm việc được với mọi múi giờ IANA, theo quy tắc SDK tự mang
theo, nên kết quả không phụ thuộc runtime:

```typescript
import { formatInTimeZone, fromZonedParts, isSupportedTimeZone } from "@cogover/sdk";

const zone = isSupportedTimeZone(branch.timeZone) ? branch.timeZone : "Asia/Ho_Chi_Minh";
formatInTimeZone(record.createdAt, zone, "dd/MM/yyyy HH:mm");    // theo múi giờ của chi nhánh
const startOfDay = fromZonedParts({ year: 2026, month: 5, day: 29 }, zone);
```

Code import các hàm này chỉ publish được trên Workspace mà Cogover đã hỗ trợ SDK
0.20.0. Xem [Múi giờ](cogover-sdk-api-reference.md#múi-giờ).

## Quyền và giới hạn

- Thông tin xác thực của Cogover không được đưa vào code của module; quyền truy cập
  được giới hạn theo Object, operation và field đã cấu hình.
- TypeScript types không thay thế validation lúc chạy.
- Với mỗi lần thực thi, Cogover giới hạn số capability call, số lời gọi cục bộ (`crypto`,
  `org` không có dữ liệu hiển thị), số record đọc và ghi, kích thước request/response
  và thời gian thực thi. Một HTTP route được gọi 100 capability call và đọc 10.000
  record; một background job được gọi 1.000 lần và đọc 50.000 record. Lời gọi có thể
  vượt ngân sách sẽ ném `RateLimitError` có `details.budget`; chờ không giúp được gì.
- `limits.usage()` (cũng là `context.limits`) cho biết lần thực thi đã dùng bao nhiêu
  mỗi ngân sách, không tốn capability call. Dùng nó để chuyển phần còn lại của một tác
  vụ dài sang background job trước khi hết ngân sách.
- Số tổng và số đếm không cần đọc record: `records.aggregate` chỉ tốn một capability
  call dù có bao nhiêu record.
- Request ghi không được tự retry khi timeout vì kết quả commit có thể chưa rõ.
- Khi Workspace có quá nhiều lần thực thi đang chờ, lời gọi HTTP mới bị từ chối ngay với
  HTTP 429, `code: "RATE_LIMITED"` và header `Retry-After`. Bên gọi nên chờ khoảng đó rồi
  mới gửi lại request, kèm `Idempotency-Key` với thao tác ghi.

## Chạy các lời gọi độc lập cùng lúc

Các lời gọi bắt đầu cùng lúc, ví dụ bằng `Promise.all`, chạy song song, còn lời gọi được
`await` trước khi lời gọi tiếp theo bắt đầu thì chạy riêng. Hãy gộp các thao tác đọc không
phụ thuộc nhau, ghi nhiều record của một Object bằng một `records.batchInsert` hoặc
`records.batchUpdate`, rồi gửi các thao tác ghi độc lập cùng lúc:

```typescript
router.post("/orders/:orderId/confirm", async ({ data, request }) => {
  const orderId = request.params.orderId ?? "";
  const orders = data.object("order");
  const lines = data.object("order_line");
  const [order, products] = await Promise.all([
    orders.records.get(orderId, { fields: ["customer", "status"] }),
    data.object("product").records.list({ fields: ["price"], limit: 50 }),
  ]);
  if (order === null) return { confirmed: false };
  const [, inserted] = await Promise.all([
    orders.records.update(order.id, { status: "confirmed" }),
    lines.records.batchInsert(products.items.map(product => ({
      order: order.id,
      product: product.id,
      price: product.fields.price,
    }))),
  ]);
  return { confirmed: inserted.success };
});
```

Mỗi lời gọi vẫn tính vào ngân sách. Các lời gọi song song không có thứ tự cố định: hãy
`await` thao tác ghi trước `push.refreshRecords` báo về thao tác đó, và không dùng cùng
một `idempotencyKey` cho hai lời gọi trong cùng một `Promise.all`. Khi chạy local, Cogover
Dev CLI chạy các lời gọi lần lượt, kết quả như nhau. Xem
[Lời gọi song song](cogover-sdk-api-reference.md#lời-gọi-song-song).

## Lưu tiến độ nhỏ bằng state

Dùng state cho cursor đồng bộ, checkpoint hoặc cờ điều phối nhỏ cần tồn tại qua
nhiều execution và version deploy. Mỗi giá trị là JSON tối đa 32 KiB:

```typescript
export default defineScript(async ({ state }) => {
  const sync = state.namespace("inventory-sync");
  const current = await sync.get<{ cursor: string }>("cursor");
  const nextCursor = await fetchNextPage(current?.value.cursor);

  const saved = await sync.set("cursor", { cursor: nextCursor }, {
    expectedVersion: current?.version ?? 0,
    ttlSeconds: 86_400,
  });
  return { version: saved.version };
});
```

`expectedVersion` tránh ghi đè thay đổi từ execution khác. Khi gặp
`StateConflictError`, đọc lại rồi quyết định merge/retry ở cấp nghiệp vụ. State
không phải nơi lưu secret hoặc dữ liệu lớn và không nằm chung transaction với record.

## Chống chạy đồng thời bằng distributed lock

```typescript
export default defineScript(async ({ locks }) =>
  locks.withLock("daily-import", { namespace: "inventory", waitMs: 500 }, async lease => {
    await runImport({ fencingToken: lease.fencingToken });
    return { completed: true };
  }));
```

`withLock` release lease sau khi callback chạy xong; khi cả hai cùng lỗi, lỗi của
callback được ném ra. Nếu không lấy được lock sẽ ném `LockUnavailableError`. Lease mặc định 30 giây và không tự renew. Với đoạn xử lý
dài, kiểm tra `expiresAt` và gọi `renew()` trước khi hết hạn. Dùng fencing token ở
hệ thống đích nếu có thể để chặn writer cũ. Lock không thay thế idempotency hay
bảo đảm exactly-once.

## Yêu cầu trang record đang mở tải lại

```typescript
export default defineTrigger({
  key: "recalculate_totals",
  object: "order",
  timing: "afterChange",
  operations: ["update"],
  fields: ["subtotal", "tax"],
}, async ({ records, data, push }) => {
  const items = records.flatMap(record => record.id === null ? [] : [{
    id: record.id,
    fields: { total: (record.new.subtotal ?? 0) + (record.new.tax ?? 0) },
  }]);
  await data.object("order").records.batchUpdate(items);
  // Mọi người đang mở một trong các đơn hàng này sẽ tải lại, kể cả người vừa lưu.
  await push.refreshRecords("order", items.map(item => item.id));
});
```

`push` còn hiển thị toast (`push.toast`) hoặc gửi message ngầm (`push.message`) tới
những người đang xem record chỉ định hoặc tới danh sách personnel ID (`recipients`);
`exclude: ["actor"]` bỏ qua người gây ra execution. Gửi là best-effort và mỗi lời gọi
tính một capability call. API reference liệt kê giới hạn và các trường của message.
## Chạy việc nền bằng job

HTTP route hoặc trigger có thời gian rất ngắn. Hãy chuyển việc dài hơn — duyệt
nhiều record, gọi API ngoài chậm, bảo trì hằng đêm — vào **background job**. Khai
báo job bằng `defineJob` và liệt kê trong named export `jobs`; enqueue một lần chạy
từ route, trigger hoặc job khác bằng `jobs.enqueue`, hoặc để `schedule` cron khởi
chạy.

```typescript
import { defineJob } from "@cogover/sdk";

interface RecalcPayload {
  cursor?: string;
}

// Xử lý một trang mỗi lần chạy và tự enqueue lại với cursor kế tiếp.
export const recalcTotals = defineJob<RecalcPayload>({
  key: "recalc_totals",
  timeoutMs: 60_000,
}, async ({ payload, data, jobs, log }) => {
  const orders = data.object("order");
  const page = await orders.records.list({
    fields: ["subtotal", "tax"],
    limit: 200,
    ...(payload?.cursor ? { cursor: payload.cursor } : {}),
  });
  for (const order of page.items) {
    await orders.records.update(order.id, {
      total: (order.fields.subtotal ?? 0) + (order.fields.tax ?? 0),
    });
  }
  if (page.nextCursor) {
    await jobs.enqueue("recalc_totals", { cursor: page.nextCursor });
    return;
  }
  log.info("Order totals recalculated");
});

// Chạy hằng đêm lúc 02:00 theo múi giờ đã cho, không có payload.
export const cancelStaleOrders = defineJob({
  key: "cancel_stale_orders",
  schedule: { cron: "0 2 * * *", timezone: "Asia/Ho_Chi_Minh" },
}, async ({ data }) => {
  const orders = data.object("order");
  const stale = await orders.records.list({
    where: orders.fields.status.eq("new"),
    fields: ["status"],
    limit: 200,
  });
  for (const order of stale.items) {
    await orders.records.update(order.id, { status: "cancelled" });
  }
});

export const jobs = [recalcTotals, cancelStaleOrders];
```

Khởi chạy batch từ một route:

```typescript
router.post("/recalculate", async ({ jobs, response }) => {
  const { runId } = await jobs.enqueue("recalc_totals", {}, { idempotencyKey: "recalc:daily" });
  return response.json({ runId }, { status: 202 });
});
```

- Job handler nhận `job` (run ID, key, lần thử, nguồn), `payload` đã truyền cho
  `enqueue` (hoặc `null`) và cùng các API `data`, `schema`, `log`, `state`,
  `locks`, `notifications`, `email`, `jobs`, `secrets`, `crypto`, `org`, `processes`,
  `agents` như script.
  Giá trị trả về bị bỏ qua.
- Lần chạy được enqueue từ route hoặc trigger thực hiện dưới danh tính người dùng
  của lời gọi đó. Lần chạy theo lịch không có người dùng: `data.object()` chỉ hoạt
  động khi identity policy cho phép danh tính system, nên hãy duyệt
  `allowInternalSystem` cho project có lịch.
- Lần chạy được giao ít nhất một lần: lần chạy bị gián đoạn do restart sẽ được bắt
  đầu lại, và lỗi tạm thời báo bằng `RetryableError` (hoặc timeout) được thử lại với
  thời gian chờ tăng dần tối đa `maxAttempts` lần. Hãy viết handler idempotent và
  dùng `job.id` hoặc một key nghiệp vụ làm idempotency key cho các lời gọi ra ngoài.
  Mọi lỗi khác làm lần chạy thất bại mà không retry.
- Mỗi lần thử phải hoàn tất trong `timeoutMs` (tối đa 60 giây). Chia việc dài hơn
  thành từng trang và enqueue trang kế tiếp như ví dụ: enqueue không tiêu tốn ngân
  sách tự động hoá, nên chuỗi chỉ bị giới hạn bởi điều kiện dừng của chính handler.
  Thao tác ghi record do job thực hiện vẫn dùng ngân sách và chạy trigger như mọi
  thao tác ghi khác.
- `idempotencyKey` làm lần enqueue lặp lại trả về lần chạy hiện có với
  `duplicate: true`; `delayMs` hoặc `runAt` hoãn lần chạy tối đa 30 ngày. Payload là
  JSON tối đa 64 KiB.

Xem [tài liệu tham chiếu background job](cogover-sdk-api-reference.md#background-job) để biết
mọi tuỳ chọn và quy tắc.

## Cho Process và AI Agent gọi code của bạn

**Custom Module Action** là một thao tác ngắn của module mà Process hoặc AI Agent gọi:
một node **Custom Module Action** trong Process Builder, hoặc một tool thuộc nhóm
**Custom Module** trong AI Agent Builder. Khai báo action bằng `defineAction` và liệt
kê chúng trong named export `actions`. Mô tả input và output bằng schema builder `s`:
cùng một khai báo vừa tạo kiểu cho handler, vừa giúp Cogover kiểm tra dữ liệu, vừa cho
các builder và AI Agent biết action cần gì.

```typescript
import { defineAction, s } from "@cogover/sdk";

export const actions = [
  defineAction({
    key: "check_credit",
    label: "Check customer credit",
    description: "Returns whether an account can buy the given amount on credit, and its remaining credit.",
    exposeTo: ["process", "agent"],
    effect: "read",
    input: s.object({
      accountId: s.recordId("account").describe("ID of the customer account"),
      amount: s.number({ minimum: 0 }).describe("Order amount in the account currency"),
    }),
    output: s.object({
      allowed: s.boolean(),
      remaining: s.number(),
      reason: s.enum(["ok", "limit_exceeded", "account_not_found"]),
    }),
    async handler({ data }, input) {
      const account = await data.object("account").records.get(input.accountId, {
        fields: ["credit_limit", "credit_used"],
      });
      if (!account) return { allowed: false, remaining: 0, reason: "account_not_found" };
      const remaining = Number(account.fields.credit_limit ?? 0) - Number(account.fields.credit_used ?? 0);
      const allowed = input.amount <= remaining;
      return { allowed, remaining, reason: allowed ? "ok" : "limit_exceeded" };
    },
  }),
];
```

- Publish và activate version: khi đó action xuất hiện trong Process Builder và AI
  Agent Builder. Hai builder gọi version đang active, nên hãy giữ `key` ổn định.
- `exposeTo` chọn nơi cung cấp action. Action dành cho AI Agent cần có `description`,
  và các đoạn `describe` giúp agent điền input đúng.
- `effect: "read"` chạy action ở chế độ chỉ đọc. Action `"write"` được thay đổi dữ
  liệu, và tool của AI Agent cho action này mặc định hỏi người phê duyệt.
- Cogover kiểm tra input trước khi handler chạy và kiểm tra output sau khi handler trả
  về. Process hoặc agent chỉ nhận mã của lỗi mà handler ném, nên hãy báo các kết quả dự
  kiến trong output, như `reason` ở trên.
- Node Process hoặc agent quyết định action chạy dưới danh tính nào: người khởi tạo
  Process, một nhân sự được chọn, người mà agent đang thay mặt, hoặc không có người
  dùng. Khi không có người dùng, identity policy đã duyệt phải đặt
  `allowInternalSystem: true`.
- Action có ngân sách của một HTTP route và tối đa 8 giây (`timeoutMs`). Chuyển việc
  dài hơn sang background job bằng `jobs.enqueue`, dùng `action.runId` làm idempotency
  key: bên gọi thử lại sẽ gửi cùng `runId`.

Xem [tài liệu tham chiếu Custom Module Action](cogover-sdk-api-reference.md#custom-module-action)
để biết mọi tuỳ chọn, quy tắc của schema và các lỗi bên gọi nhận được.

## Khởi chạy Process và AI Agent từ code

`processes.start` khởi chạy một Process của Cogover và `agents.start` chạy một AI Agent
từ route, trigger after-change, job hoặc action. Cả hai trả về ngay khi lượt chạy được
tạo; kết quả được giao cho background job chỉ định trong `onComplete` hoặc `onResult`.
Identity policy của project phải cho phép các Process và agent đó trong mục
`processes` và `agents`.

```typescript
import { createRouter, defineJob, s } from "@cogover/sdk";
import type { AgentResultJobPayload, CogoverRecordId, ProcessCompletionJobPayload } from "@cogover/sdk";

const router = createRouter();

// Khởi chạy Process phê duyệt báo giá; job bên dưới nhận kết quả.
router.post("/quotes/:id/submit", async ({ request, processes, response }) => {
  const quoteId = request.params.id;
  const { instanceId } = await processes.start("PIXXXXXXXXXXXX", {
    input: { quote_id: quoteId },
    idempotencyKey: `quote-approval:${quoteId}`,
    onComplete: { job: "quote_approved", payload: { quoteId } },
  });
  return response.json({ instanceId }, { status: 202 });
});

// Nhờ AI Agent phân loại ticket hỗ trợ rồi lưu câu trả lời.
router.post("/tickets/:id/classify", async ({ request, agents, response }) => {
  const ticketId = request.params.id;
  const { runId } = await agents.start("AGXXXXXXXXXXXX", {
    instruction: "Classify this support ticket by product area and urgency.",
    records: [{ objectSlug: "ticket", recordId: ticketId }],
    resultSchema: s.object({
      area: s.enum(["billing", "shipping", "product"]),
      urgent: s.boolean(),
    }),
    idempotencyKey: `classify:${ticketId}`,
    onResult: { job: "ticket_classified", payload: { ticketId } },
  });
  return response.json({ runId }, { status: 202 });
});

export default router.toHandler();

export const jobs = [
  defineJob<ProcessCompletionJobPayload<{ quoteId: CogoverRecordId }>>({ key: "quote_approved" }, async ({ payload, data }) => {
    if (payload?.payload == null || payload.process.state !== "COMPLETED") return;
    await data.object("quote").records.update(payload.payload.quoteId, { status: "approved" });
  }),
  defineJob<AgentResultJobPayload<{ ticketId: CogoverRecordId }, { area: string; urgent: boolean }>>(
    { key: "ticket_classified" },
    async ({ payload, data }) => {
      const result = payload?.agentRun.result;
      if (payload?.payload == null || result == null) return;
      await data.object("ticket").records.update(payload.payload.ticketId, {
        area: result.area,
        urgent: result.urgent,
      });
    },
  ),
];
```

- Process hoặc agent chạy dưới danh tính người dùng của lời gọi và Cogover kiểm tra
  quyền của chính người dùng đó; lời gọi không có người dùng cần `allowSystem` trong mục
  policy tương ứng, và khi đó agent dùng `runAs: "agent"`.
- Hãy truyền `idempotencyKey`: lần start lặp lại trả về lượt chạy đầu tiên với
  `duplicate: true`, và sau `RetryableError`, lần thử lại với cùng key không thể khởi
  chạy lượt thứ hai.
- Một lần thực thi khởi chạy tối đa 20 Process và 5 lượt chạy agent, và mỗi project có
  giới hạn số lượt chạy agent mỗi ngày (`maxRunsPerDay`, mặc định 200).
- `processes.get` và `agents.get` đọc trạng thái hiện tại của lượt chạy mà project đã
  khởi chạy. Đừng chờ kết quả bên trong route: hãy dùng job.
- Để agent chủ động nhắn cho một người, thêm
  `deliverTo: { personnelId, conversation: "new" | "latest" }` vào `agents.start`. Khi đó
  agent có thể gửi tin nhắn chat cho nhân sự đó trong AI chat của agent, và lượt chạy báo
  kết quả trong `delivery` (`SENT`, `NOT_SENT`, `BLOCKED` hoặc `FAILED`) ở `agents.get`
  và ở job `onResult`. Người nhận phải được dùng agent và có seat AI Agent; nếu không,
  `start` ném `CogoverApiError` với một mã `RECIPIENT_...`.
- Với Cogover Dev CLI, lần start là thật, tin nhắn gửi qua `deliverTo` cũng là thật,
  nhưng `onComplete` và `onResult` bị từ chối với `NOT_SUPPORTED`; hãy thử job sau khi
  publish.

Xem [tài liệu tham chiếu Process và AI Agent](cogover-sdk-api-reference.md#process-và-ai-agent)
để biết mọi tuỳ chọn, giới hạn và lỗi.

## Gửi notification và email

`notifications.send` đưa một notification vào danh sách thông báo (biểu tượng chuông)
của người nhận và, theo notification channel của workspace, gửi thêm qua web push,
mobile push và một bản sao email. `email.send` gửi email thật từ một hộp thư dùng
chung của workspace hoặc từ hộp thư cá nhân của người dùng đã khởi đầu execution, và
có thể ghi nhận email trên timeline của một record. Cả hai dùng được trong script,
route, trigger after-change và job; trigger before-change không dùng được.

### Yêu cầu phê duyệt

```typescript
import { defineTrigger } from "@cogover/sdk";

// Record ID của notification channel "Phê duyệt" trong workspace.
const APPROVAL_CHANNEL = "NCHXXXXXXXXXXXX";

export const triggers = [
  defineTrigger({
    key: "leave_request_submitted",
    object: "leave_request",
    timing: "afterChange",
    operations: ["create", "update"],
    fields: ["status", "days"],
    changedFields: ["status"],
    when: { op: "=", field: "status", params: "submitted" },
    runWhen: "onEnter",
  }, async ({ records, trigger, invocation, org, notifications }) => {
    const requesterId = invocation.user?.membership.personnelId;
    if (requesterId === undefined) return;
    // Quản lý gần nhất của người gửi yêu cầu là người phê duyệt.
    const [chain] = await org.personnel.managerChain(requesterId, { accountOnly: true });
    const approverIds = chain?.tiers[0]?.personnelIds ?? [];
    if (approverIds.length === 0) return;

    for (const record of records) {
      await notifications.send({
        to: approverIds,
        exclude: ["actor"],
        sender: "actor",
        title: "Leave request waiting for your approval",
        subtitle: `${record.new.days} day(s)`,
        content: "A leave request was submitted and needs your decision.",
        link: { url: `/app/leave_request/${record.id}` },
        channel: APPROVAL_CHANNEL,
        // Code danh mục: giống nhau ở mọi workspace, khác với record ID của kênh.
        categories: ["process"],
        // Cùng một thay đổi của cùng một record luôn tạo ra cùng một key.
        idempotencyKey: `leave-approval:${trigger.changeId}:${record.id}`,
      });
    }
  }),
];
```

- `to` nhận từ 1 đến 200 personnel ID. Personnel chưa có tài khoản người dùng được bỏ
  qua và trả về trong `skippedPersonnelIds`; `exclude: ["actor"]` bỏ qua người gây ra
  execution, còn `sender: "actor"` hiển thị người đó là người gửi.
- `channel` là record ID của một notification channel của workspace. Kênh quyết định
  hình thức gửi nào (trong web app, web push, mobile push, email) được bật, và mỗi
  người dùng có thể ghi đè; không có kênh thì mọi hình thức đều được bật. Truyền
  `email: false` để không bao giờ gửi bản sao email. Bản sao được gửi từ một địa chỉ
  thông báo của Cogover và được tính vào hạn mức email thông báo hằng ngày theo gói
  của workspace.
- `categories` (SDK từ `0.17.0`) xếp notification vào tối đa 10 danh mục thông báo,
  giúp người nhận lọc danh sách thông báo của mình. Truyền code danh mục như
  `"process"` hoặc `"sales"` (hoặc record ID của danh mục); danh mục không tồn tại
  hoặc không hoạt động bị bỏ qua, và khi không còn danh mục dùng được thì notification
  vào `system`. Danh mục không thay đổi cách gửi — việc đó do `channel` quyết định.
- `link.url` là path của web app bắt đầu bằng `/` hoặc URL tuyệt đối `http(s)`.
  `contentType: "html"` chỉ giữ định dạng cơ bản như đoạn văn, danh sách, bảng và
  liên kết.
- Notification không cần được duyệt trong identity policy.

### Gửi báo giá từ hộp thư dùng chung

```typescript
import { createRouter, NotFoundError } from "@cogover/sdk";

const router = createRouter();

router.post("/quotes/:id/send", async ({ request, data, email, response }) => {
  const quotes = data.object("quote");
  const quote = await quotes.records.get(request.params.id, { fields: ["code"] });
  if (!quote) throw new NotFoundError("quote", request.params.id);

  // Chọn hộp thư theo địa chỉ thay vì hard-code ID.
  const sales = (await email.senders()).find(sender => sender.email === "sales@example.com");
  if (!sales) {
    return response.json({ msg: "The sales mailbox is not available to this module." }, { status: 409 });
  }

  const result = await email.send({
    from: { mailbox: sales.id },
    subject: `Quote ${quote.fields.code}`,
    html: "<p>Dear customer,</p><p>Please find our quote attached.</p>",
    // Ghi nhận email trên timeline của báo giá, có theo dõi lượt mở và lượt bấm.
    record: { object: "quote", recordId: quote.id },
    // Địa chỉ của khách hàng lấy từ field email của báo giá.
    recordEmailFields: ["contact_email"],
    attachments: [{ object: "quote", recordId: quote.id, field: "quote_pdf" }],
    // Bấm hai lần hoặc request bị gửi lại cũng không gửi báo giá hai lần.
    idempotencyKey: `quote-email:${quote.id}`,
  });
  return response.json({ requestId: result.requestId, duplicate: result.duplicate }, { status: 202 });
});

export default router.toHandler();
```

- `from` là `{ mailbox: id }` với hộp thư dùng chung của workspace hoặc `"actor"` với
  hộp thư cá nhân mặc định của người dùng đã khởi đầu execution. Người nhận là địa
  chỉ, `{ email, name }` hoặc `{ personnelId }`, tổng cộng tối đa 50 trong `to`, `cc`
  và `bcc`. Cung cấp đúng một trong `html` và `text`.
- `recordEmailFields`, `attachments` (tối đa 10 file và tổng cộng 20 MB) và
  `appendSignature` cần `record`; `appendSignature` còn cần `from: "actor"`. Các
  record phải đọc được bằng danh tính mặc định của execution.
- Không có `record` thì email chỉ được gửi từ hộp thư (`delivery: "direct"`).

### Cho phép module gửi email

Module chỉ gửi được email từ các hộp thư mà quản trị viên đã cho phép. Quản trị viên
thêm mục `email` vào identity policy của Project và duyệt policy cho version bạn
publish:

```json
{
  "email": {
    "workspaceMailboxIds": ["EMWXXXXXXXXXXXX"],
    "allowActorMailbox": false
  }
}
```

`workspaceMailboxIds` liệt kê các hộp thư dùng chung mà module được gửi từ đó, và
`allowActorMailbox: true` cho phép `from: "actor"`. Mục này tuân theo phần còn lại
của policy: áp dụng cho các caller được chọn trong `callerPersonnelIds`, và cho
execution không có người dùng (job theo lịch, inbound webhook) chỉ khi policy đặt
`allowInternalSystem: true`. Policy có thể chỉ gồm mục `email`. Mọi người gửi khác
bị từ chối bằng `PermissionDeniedError` với
`details.reason === "EMAIL_SENDER_NOT_GRANTED"`; `email.senders()` cho biết các hộp
thư mà execution hiện tại được dùng.

### Gửi theo kiểu best-effort

- Lời gọi thành công nghĩa là Cogover đã tiếp nhận notification hoặc email. Việc gửi
  diễn ra sau đó, và lỗi xảy ra muộn hơn, ví dụ địa chỉ bị từ chối, không được báo
  cho script. Hãy ghi "đã gửi" trong dữ liệu của bạn với nghĩa "đã được tiếp nhận để
  gửi", không phải bằng chứng đã tới nơi.
- Notification hoặc email đã gửi không thể thu hồi.
- Mặc định mỗi project được gửi notification tới 5.000 người nhận và gửi 500 email
  mỗi giờ; vượt quá thì lời gọi ném `RateLimitError` và không gửi gì. Hãy chia đợt
  gửi lớn qua nhiều lần chạy job.

### Dùng `idempotencyKey` trong job và trigger

Job được giao ít nhất một lần và trigger after-change có thể chạy nhiều hơn một lần,
nên lần chạy lại sẽ gửi notification hoặc email thêm lần nữa. Hãy gán cho mỗi message
một `idempotencyKey` không đổi qua các lần thử: lời gọi thứ hai cùng key trong 7 ngày
trả về kết quả đầu tiên với `duplicate: true` và không gửi gì.

```typescript
import { defineJob } from "@cogover/sdk";

const BILLING_MAILBOX = "EMWXXXXXXXXXXXX";

export const overdueReminders = defineJob({
  key: "overdue_invoice_reminders",
  schedule: { cron: "0 8 * * *", timezone: "Asia/Ho_Chi_Minh" },
}, async ({ job, data, email }) => {
  const invoices = data.object("invoice");
  const overdue = await invoices.records.list({
    where: invoices.fields.status.eq("overdue"),
    fields: ["code"],
    limit: 200,
  });
  for (const invoice of overdue.items) {
    await email.send({
      from: { mailbox: BILLING_MAILBOX },
      subject: `Invoice ${invoice.fields.code} is overdue`,
      text: "Our records show that this invoice is overdue. Please arrange payment.",
      record: { object: "invoice", recordId: invoice.id },
      recordEmailFields: ["billing_email"],
      // job.id không đổi qua các lần thử, nên lần chạy lại bỏ qua các email đã gửi.
      idempotencyKey: `${job.id}:${invoice.id}`,
    });
  }
});

export const jobs = [overdueReminders];
```

Lần chạy theo lịch không có người dùng, nên job này cần `allowInternalSystem: true`
trong identity policy cho cả `data.object()` lẫn grant hộp thư, và không dùng được
`from: "actor"`. Lời gọi thực hiện trong lúc một lời gọi trước đó cùng key vẫn đang
gửi ném `CogoverApiError` với `code: "DUPLICATE_IN_PROGRESS"`; hãy để lần chạy thất
bại bằng `RetryableError` hoặc thử lại sau. Xem [Notification](cogover-sdk-api-reference.md#notification)
và [Email](cogover-sdk-api-reference.md#email) trong API reference để biết mọi tuỳ chọn và lỗi.

## Chọn danh tính cho thao tác record

Tiếp tục dùng `data.object("order")` để kế thừa danh tính người gọi. Khi quản trị
viên đã duyệt project và người gọi được chọn danh tính, dùng:

```typescript
const orders = data.object("order");
const order = await orders.records.get(input.recordId, { fields: ["description"] });
if (!order) throw new NotFoundError("order", input.recordId);

// Chọn một thao tác theo yêu cầu nghiệp vụ:
await data.asUser(personnelId).object("order").records.update(order.id, { description: "Delegated update" });
// Hoặc: await data.asSystem().object("order").records.update(order.id, { description: "System update" });
```

`asUser` nhận ID nhân sự, hỗ trợ cả đọc và ghi. `asSystem` hỗ trợ cả đọc và dùng được trong script public
mà không thay đổi người gọi đã xác thực. Cả hai trả client mới, giữ suy luận kiểu
workspace và không ảnh hưởng client đã tạo.

Để đọc theo nhân sự được chọn, dùng cùng client cho `get` và `list`:

```typescript
const delegatedOrders = data.asUser(personnelId).object("order");
const record = await delegatedOrders.records.get(input.recordId, { fields: ["description"] });
const page = await delegatedOrders.records.list({ fields: ["description"], limit: 20 });
// Lấy trang tiếp theo với cùng danh tính:
if (page.nextCursor) {
  await delegatedOrders.records.list({ fields: ["description"], limit: 20, cursor: page.nextCursor });
}
```

Quản trị viên cần cấp quyền đọc riêng với quyền ghi. Các lời gọi đọc áp dụng quyền
của nhân sự được chọn; khi thất bại không tự thử lại bằng hệ thống.

Lỗi quyền không được bắt trả HTTP 403 với `code: "PERMISSION_DENIED"`.
`reason: "IDENTITY_NOT_GRANTED"` nghĩa là project chưa được duyệt để chọn danh tính
đó. Kiểm tra `writesMayHaveCompleted` trước khi cân nhắc retry: các lần ghi trước không
bị rollback. Xem [tham chiếu phản hồi lỗi](cogover-sdk-api-reference.md#errors).

Lựa chọn chưa được cấp quyền bị từ chối, không tự fallback. Project có quyền nâng
cao phải kiểm tra caller được yêu cầu xử lý những record nào; nhìn thấy một record
chưa đủ để kết luận được phép thực hiện nghiệp vụ. Không dùng input request để cấp
quyền hệ thống. Không đưa Cogover API key hoặc đối tượng xác thực vào code của
module; không ghi log hoặc trả về credential của dịch vụ bên ngoài. Xem
[API reference](cogover-sdk-api-reference.md#danh-tính-thực-hiện-thao-tác-record).

## Record trigger

Record trigger chạy code của bạn khi record của một Object được tạo, cập nhật hoặc
xoá. Trigger **before-change** chạy trước khi thay đổi được lưu: trigger có thể từ
chối thay đổi bằng lỗi validation và có thể điều chỉnh giá trị sẽ được lưu. Trigger
**after-change** chạy sau khi thay đổi đã được lưu, dành cho các việc tiếp theo như
cập nhật record liên quan hoặc thông báo cho hệ thống khác; xem
[Trigger after-change](#trigger-after-change). Trigger
chạy cho mọi nguồn ghi — ứng dụng web Cogover, API key, import, automation process
và Custom Backend Module khác — nên quy tắc đặt trong trigger không thể bị vượt qua
bằng cách chọn một đường ghi khác. Các thao tác ghi bảo trì do chính Cogover thực
hiện, như tính lại field formula và rollup, merge record chạy nền và cascade delete,
không chạy trigger.

Khai báo trigger bằng `defineTrigger` và liệt kê trong named export `triggers`.
Default export vẫn là HTTP handler và là tuỳ chọn với project chỉ có trigger. Ví dụ
này giả định `workspace.d.ts` đã khai báo các Object và field được sử dụng.

```typescript
import { defineTrigger, type RecordReference } from "@cogover/sdk";

const referenceId = (value: string | RecordReference | null | undefined): string | undefined =>
  typeof value === "string" ? value : value?.id;

export const triggers = [
  defineTrigger({
    key: "order_credit_check",
    name: "Order credit check",
    object: "order",
    timing: "beforeChange",
    operations: ["create", "update"],
    fields: ["status", "amount", "customer"],
    changedFields: ["status", "amount", "customer"],
    when: { op: "=", field: "status", params: "confirmed" },
    writableFields: ["approval_level"],
  }, async ({ records, data }) => {
    // One read for the whole list, never one read per record.
    const customerIds = records.flatMap(record => referenceId(record.new.customer) ?? []);
    const customers = await data.object("account").records.getMany(customerIds, {
      fields: ["credit_limit"],
    });
    const limitById = new Map<string, number>(
      customers.records.map(customer => [customer.id, customer.fields.credit_limit ?? 0]),
    );

    for (const record of records) {
      const amount = record.new.amount ?? 0;
      const limit = limitById.get(referenceId(record.new.customer) ?? "");
      if (limit === undefined) {
        record.addError("customer", "CUSTOMER_NOT_AVAILABLE", "Select a customer that you can access.");
        continue;
      }
      if (amount > limit) {
        record.addError("amount", "CREDIT_LIMIT_EXCEEDED", "Amount exceeds the customer's credit limit.");
        continue;
      }
      record.new.approval_level = amount > 100_000_000 ? "high" : "standard";
    }
  }),
];
```

Cogover áp dụng các trigger của version project đang active. Ý nghĩa từng thiết lập:

- `fields` chọn các giá trị được đưa vào `record.new` và `record.old`. Chỉ các field
  này và `id` có mặt, nên field không được liệt kê sẽ là `undefined`. Chỉ liệt kê
  những gì handler cần đọc: một lần gọi bị giới hạn 200 KiB.
- `operations` chọn `"create"`, `"update"` và `"delete"`. `record.old` là `null` với
  record được tạo và `record.new` là `null` với record bị xoá; kiểu TypeScript đi
  theo các operation bạn khai báo.
- `changedFields` khiến thao tác cập nhật chỉ chạy trigger khi ít nhất một field
  trong danh sách thay đổi. `record.changedFields` cho handler biết field nào đã đổi.
- `when` chỉ chạy trigger với record khớp điều kiện. Đây là object thuần như
  `{ op: "=", field: "status", params: "confirmed" }`, kết hợp bằng
  `{ op: "and", conditions: [...] }` hoặc `{ op: "or", conditions: [...] }`.
  `runWhen: "onEnter"` chỉ chạy trigger khi record bắt đầu khớp `when`, thay vì chạy
  ở mọi lần ghi có khớp.
- `writableFields` liệt kê các field handler được sửa (chỉ với before-change).
- `order` (1000–8999, mặc định 5000) xác định vị trí của trigger giữa các trigger của
  cùng Object. Trigger chạy sau thấy giá trị do trigger chạy trước đã sửa.
- `timeoutMs` (100–3000, mặc định 2000) là thời gian tối đa của một lần gọi.

**Validate.** Gọi `record.addError(field, code, message?)` để từ chối một record;
truyền `null` làm field với lỗi của cả record. Mã lỗi là định danh viết hoa như
`CREDIT_LIMIT_EXCEEDED`. Message tuỳ chọn là đoạn văn bản tiếng Anh tối đa 500 ký tự,
được Cogover hiển thị cho người dùng cuối khi chưa có bản dịch cho mã lỗi. Record bị
từ chối sẽ không được lưu. Trong batch write, các dòng khác vẫn tiếp tục.

**Sửa giá trị.** Gán field của `record.new`, ví dụ
`record.new.approval_level = "high"`. Chỉ `writableFields` được thay đổi; sửa bất kỳ
field nào khác làm thao tác ghi thất bại với `ValidationError` nêu tên field. Giá trị
được gán dùng cùng định dạng với input của `records.update`, nên field reference nhận
record ID và field date nhận `"yyyy-MM-dd"`. Gán `null` sẽ xoá giá trị của field. Cogover validate lại giá trị cuối cùng trước khi lưu. Trigger
có thể điền field đã tắt nhập thủ công, nhưng không bao giờ sửa được field read-only
như formula, auto number hoặc rollup.

**Xử lý cả danh sách.** Handler nhận tối đa 200 record trong một lần gọi: batch write
hoặc import gọi handler một lần cho mỗi nhóm record, không gọi cho từng record.
Không đọc dữ liệu bên trong vòng lặp. Hãy gom các ID, gọi `records.getMany` một lần
rồi tra cứu kết quả từ một `Map` như ví dụ trên.

**Chỉ đọc.** Trigger before-change được đọc record và schema. Thao tác ghi record,
`fetch`, lock, ghi state, push message, notification và email bị từ chối bằng
`PermissionDeniedError` (`details.reason === "TRIGGER_READ_ONLY"`) với mọi danh tính.
Trigger context có `records`, `trigger`, `invocation`, `data`, `schema`, `log`, `push`,
`notifications` và `email`; không có `request`, `response`, `state` hay `locks`.

**Danh tính.** `data.object()` thực hiện dưới danh tính người đã tạo ra thay đổi, với
quyền của người đó, nên một lời gọi đọc có thể không trả về record mà người này không
nhìn thấy. `data.asUser()` và `data.asSystem()` cần quản trị viên phê duyệt giống
như trong script.

**Tên lookup.** Lookup trong `record.new` và `record.old` có tên của record liên kết.
Record đọc qua `data` có `name: ""` trong lookup trừ khi lệnh đọc dùng `expandLookups`.

**Thời gian và lỗi.** Một lần gọi phải hoàn tất trong `timeoutMs`, và mọi trigger
before-change của một thao tác ghi dùng chung 8 giây. Trigger before-change hoạt
động theo nguyên tắc fail closed: khi handler ném lỗi, hết thời gian hoặc không thể
chạy, thao tác ghi bị từ chối và không có gì được lưu. Hãy giữ handler ngắn gọn và
có kết quả xác định. Xem [tham chiếu record trigger](cogover-sdk-api-reference.md#record-trigger).

### Trigger after-change

Đặt `timing: "afterChange"` để chạy code sau khi thay đổi đã được lưu. Handler chạy
bất đồng bộ, ngay sau thao tác ghi: bên ghi không chờ handler, và handler không thể
từ chối hay sửa thay đổi đã lưu. Khác với trigger before-change, handler được ghi
record, gọi `fetch`, đọc secret, gửi notification và email, và enqueue background job
như một script.

```typescript
import { defineTrigger, fetch, RetryableError } from "@cogover/sdk";

export const triggers = [
  defineTrigger({
    key: "order_confirmed_followup",
    object: "order",
    timing: "afterChange",
    operations: ["create", "update"],
    fields: ["status", "amount", "customer"],
    changedFields: ["status"],
    when: { op: "=", field: "status", params: "confirmed" },
    runWhen: "onEnter",
  }, async ({ records, trigger, data }) => {
    for (const record of records) {
      // record.new holds the saved values; record.id is always set after the save.
      const response = await fetch("https://erp.example.com/orders", {
        method: "POST",
        headers: {
          "content-type": "application/json",
          "idempotency-key": `${trigger.changeId}:${record.id}`,
        },
        body: JSON.stringify({ id: record.id, amount: record.new.amount }),
      });
      if (response.status >= 500) {
        // Temporary problem: ask Cogover to run this handler again later.
        throw new RetryableError("The ERP is temporarily unavailable");
      }
      if (!response.ok) continue; // Permanent problem: retrying would not help.

      await data.object("order_activity").records.create({
        order: record.id,
        activity: "Sent to ERP",
      });
    }
  }),
];
```

- **Giá trị đã lưu.** `record.new` chứa giá trị đúng như đã lưu, gồm record ID và các
  giá trị được gán trong lúc lưu, ví dụ auto number. `record.old` chứa giá trị trước
  thay đổi. Record bị xoá có `record.new === null`.
- **Không chặn, không sửa.** Không được khai báo `writableFields` và không được sửa
  `record.new`. Ở đây `record.addError()` không từ chối gì cả; các lỗi chỉ được ghi
  vào log của project. Để sửa record, hãy gọi `records.update`.
- **Best-effort.** Cogover không bảo đảm handler chạy đúng một lần: handler đôi khi
  có thể chạy nhiều hơn một lần cho cùng một thay đổi, hoặc không chạy. Hãy viết
  handler theo kiểu idempotent — `trigger.changeId` cùng với `record.id` xác định một
  thay đổi của một record — và không bao giờ coi trigger after-change là bảo đảm duy
  nhất cho một quy tắc quan trọng. Hãy đặt các quy tắc đó trong trigger before-change.
- **Retry.** Ném `RetryableError` với lỗi tạm thời. Cogover sẽ chạy lại handler sau,
  mặc định tối đa thêm 5 lần với thời gian chờ tăng dần từ khoảng một giây đến khoảng
  mười phút. Lần gọi hết thời gian cũng được thử lại theo cách đó. Mọi lỗi khác được
  ghi log và không retry, vì vậy hãy bắt các lỗi bạn xử lý được và quyết định lỗi nào
  đáng được retry.
- **Vòng lặp luôn kết thúc.** Thao tác ghi do handler thực hiện sẽ chạy lại các
  trigger, có thể gồm chính trigger đó. Cogover giới hạn các chuỗi như vậy: mỗi thao
  tác ghi tự động dùng một bước trong một ngân sách cố định (10 bước với thay đổi do
  người dùng hoặc API client thực hiện trực tiếp), và trigger after-change ngừng chạy
  khi ngân sách đã hết. Thu hẹp trigger bằng `changedFields`, `when` và
  `runWhen: "onEnter"` để thao tác ghi của chính nó không kích hoạt lại nó.
- **Thứ tự.** Các trigger after-change của một thay đổi chạy độc lập; không dựa vào
  thứ tự tương đối giữa chúng, và hãy đọc lại record khi cần giá trị mới nhất.

Xem [Quy tắc thực thi after-change](cogover-sdk-api-reference.md#quy-tắc-thực-thi-after-change).

## TypeScript config khuyến nghị

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": ["src/**/*.ts", "workspace.d.ts"]
}
```

Chỉ import từ `@cogover/sdk` và local source nằm trong project root. Runtime chặn
Node built-in, package chưa duyệt, URL import, `require()` và dynamic `import()`.

## HTTP route và response đầy đủ

```typescript
import { createRouter } from "@cogover/sdk";

const router = createRouter();
router.get("/orders/:orderId", ({ request, response }) => response.json({
  orderId: request.params.orderId,
  expand: request.query.expand,
}));
router.post<{ description: string }, object>("/orders", ({ request, response }) =>
  response.json({ description: request.body.description }, { status: 201 }));
router.put("/orders/:orderId", ({ request }) => ({ orderId: request.params.orderId }));
router.patch("/orders/:orderId", ({ request }) => ({ orderId: request.params.orderId }));
router.delete("/orders/:orderId", ({ response }) => response.empty());
export default router.toHandler();
```

Route hỗ trợ GET, POST, PUT, PATCH và DELETE. `request` có `method`, `path`, `params`
đã decode, `query` hỗ trợ tên lặp, `headers` an toàn dạng chữ thường và JSON `body`.
Header xác thực không bao giờ lộ vào script. Giá trị trả trực tiếp là JSON HTTP 200.
Các helper `response.json`, `text`, `bytes`, `empty`, `redirect` cho phép đặt status,
response header an toàn và body text/binary. Route thiếu, kể cả path chỉ được đăng ký
cho method khác, trả 404; method ngoài năm method trên trả 405. Project `defineScript()` cũ tiếp tục chạy tại `/`. Cần validate mọi input
nghiệp vụ. Xem [router API reference](cogover-sdk-api-reference.md#http-router-và-request-context).

### Tổ chức route theo nhóm

Từ `@cogover/sdk` `0.18.0`, trên Workspace hỗ trợ (cách kiểm và cách viết khi chưa đủ điều kiện: [Giữ module nạp nhanh](keep-module-fast-to-load.md#2-điều-kiện-phiên-bản-và-môi-trường)).
Khi module lớn dần, có thể đặt mỗi nhóm route liên quan trong một file riêng: tạo router
bằng `createRouter()` trong file đó, export nó, rồi gắn vào router chính bằng
`router.route(prefix, childRouter)`. Việc này là tuỳ chọn; route đăng ký thẳng trên
router chính vẫn hoạt động như cũ.

```typescript
// src/orders-router.ts
import { createRouter } from "@cogover/sdk";

export const ordersRouter = createRouter();
ordersRouter.get("/", () => ({ orders: [] }));
ordersRouter.get("/:orderId", ({ request }) => ({ orderId: request.params.orderId }));

// src/main.ts
import { createRouter } from "@cogover/sdk";
import { ordersRouter } from "./orders-router.js";

const router = createRouter();
router.get("/health", () => ({ ok: true }));
router.route("/orders", ordersRouter);
export default router.toHandler();
```

Route được gắn được chọn như thể đăng ký trên router chính tại vị trí gọi `route()`. Hai
nhóm có thể dùng chung prefix, ví dụ `/me`, miễn route của chúng không trùng nhau. Xem
[`router.route()`](cogover-sdk-api-reference.md#routerrouteprefix-string-router-scriptroutertschema-scriptroutertschema).

### Giữ module nạp nhanh

Hướng dẫn áp dụng, ví dụ trước/sau, checklist và cách đọc Load profile: [Giữ module nạp nhanh](keep-module-fast-to-load.md).

Trên runtime trước, mỗi lượt gọi nạp code module mà nó chạy; trên Runtime V2, module
chỉ được nạp một lần khi version được chuẩn bị, và code chạy lúc nạp chỉ chạy một lần
(xem [hướng dẫn tương thích Runtime V2](runtime-v2-compatibility.md)). Khi module được publish, Cogover có thể chỉ
nạp phần code mà một trigger, job, action hoặc nhóm route cần thay vì cả module, nhờ đó
lượt gọi đầu tiên sau khi publish hoặc sau một thời gian rảnh nhanh hơn nhiều. Load
profile của `cogover-dev publish` cho biết mỗi điểm vào được gì. Để tận dụng:

- Định nghĩa mỗi trigger, job hoặc action (`defineTrigger`, `defineJob`,
  `defineAction`) trong một file khác `src/main.ts` và export từ file đó, trực tiếp
  hoặc trong một mảng được export. `src/main.ts` chỉ import và gom lại.
- Đặt mỗi nhóm route trong một file router chỉ chứa `createRouter()` và các dòng
  đăng ký route, chỉ `src/main.ts` import file đó, và gắn bằng `router.route()`. Hàm
  xử lý và logic dùng chung đặt ở file khác, để một job hay route khác import một hàm
  xử lý không phải nạp theo cả nhóm. Route đăng ký thẳng trên router chính luôn nạp
  cả module.
- Code chạy khi file được nạp có thể tính giá trị và tạo đối tượng của riêng nó: gọi
  hàm và static method của chính module (kể cả ở file khác) mà code của chúng cũng theo
  các quy tắc này, `.map()`, `.filter()`, vòng lặp, `if`, `try`, `throw`, hàm gọi
  ngay, đăng ký route trên router do chính file tạo, thêm vào
  mảng, đối tượng hoặc `Map` do chính file đó tạo (kể cả từ hàm của chính file). Nó
  không được thay đổi gì ở bên ngoài: biến hoặc đối tượng của file khác (registry được
  import, đối tượng cấu hình, danh sách mà một hàm trả về), global hay prototype, tham
  số của hàm, biến của file khác từ một hàm của file đó.
- Nó cũng phải cho cùng kết quả mỗi lần nạp: không dùng `Date.now()`, `new Date()`
  không đối số, `Math.random()`, `Intl` (Runtime V2 không có),
  `performance`, `globalThis`, global do runtime định nghĩa, hay dịch vụ SDK như
  `fetch`, `crypto`, `limits` khi các file đang nạp.
- Lời gọi phương thức của một đối tượng hay class của bạn (`Config.select()`,
  `registry.get()`) chỉ được tính khi không chỗ nào trong project đưa đối tượng hay
  class đó ra chỗ khác hoặc sửa nó, ở bất kỳ đâu, kể cả trong hàm xử lý: truyền nó vào
  một hàm, gán sang biến khác, spread, đặt vào đối tượng hay mảng khác, trả về, ghi
  một thành viên của nó (`registry.get = ...`), tạo thể hiện của class
  (`new Config()`) hay đọc `prototype` của class. Nếu có, Cogover không biết phương
  thức đó chạy code nào, và lời gọi được tính là thay đổi bên ngoài. Chuyển đối tượng
  như vậy thành chuỗi hay JSON cũng thế.
- Những gì Cogover không kiểm được lúc publish được tính là thay đổi bên ngoài: gọi
  tham số, hàm bị gán nhiều lần, phương thức của giá trị mà Cogover không lần ra được
  là code của bạn hay kiểu built-in (trên giá trị như vậy chỉ nhận các phương thức chỉ
  đọc thông dụng như `map`, `filter`, `includes`, `join`, `slice`, `split`, `trim`,
  `toString`), hàm `async` hay generator, `console.log()`; `Object.defineProperty()`,
  `Object.setPrototypeOf()`, `Object.create(prototype)`, `new Object(value)`, gọi
  built-in với đối số spread (`Math.max(...values)` thì được), phương thức hay chuyển
  đổi dữ liệu import từ file JSON, và getter, setter, phương thức
  `toString`/`toJSON`/`Symbol` thay đổi bên ngoài trong đối tượng hay class được tạo khi
  nạp.
- File vi phạm các quy tắc này được nạp, cùng những gì nó import, với mọi điểm vào;
  load profile liệt kê file đó ở `REQUIRED_MODULES` kèm câu lệnh và chuỗi lời gọi dẫn
  tới đó. Hãy chuyển code như vậy vào hàm xử lý, hoặc vào một file mà chỉ các điểm vào
  cần nó mới import.
- Khi `src/main.ts` vi phạm các quy tắc này, mọi điểm vào nạp cả module
  (`MAIN_TOP_LEVEL_EFFECT`). Hãy cấu hình trong một file mà các điểm vào import.
- Khi code ở bất kỳ đâu trong project ghi vào global hay đối tượng built-in (polyfill
  như `URL`, `TextEncoder`, vá prototype, đặt giá trị lên `globalThis`), hoặc cả
  module đổi chúng lúc nạp, mọi điểm vào nạp cả module (`PART_GLOBALS_MODIFIED`).

Điểm vào chỉ chạy bằng module nhỏ khi bạn khai báo project tuân các quy tắc trên: đặt
`"entryPointParts": true` trong `cogover.json` (hoặc publish bằng
`cogover-dev publish --parts`). Không khai báo thì áp dụng mặc định của nền tảng, tức
module đầy đủ trừ khi nền tảng quy định khác; `false` (hoặc `--no-parts`) luôn giữ
module đầy đủ. Load profile mà `cogover-dev publish` in ra cho biết version đang chạy
bằng gì.

Khai báo `true` nghĩa là bạn xác nhận code chạy khi các file nạp không thay đổi gì ngoài
file của nó, và bạn chịu trách nhiệm về khác biệt nếu vi phạm: một điểm vào khi đó có
thể chạy thiếu cấu hình mà file khác đặt lúc nạp, kể cả kiểm tra quyền do chính project
của bạn viết. Cogover đọc code để kiểm hết mức có thể: file bị phát hiện vi phạm được nạp
cùng mọi điểm vào, và các trường hợp ở trên nạp cả module. Cogover không bảo đảm bắt được
mọi vi phạm. Giới hạn đã biết:

- `.name` của class hay hàm (cả `constructor.name`, `error.name`) có thể khác giữa cả
  module và module nhỏ khi hai file định nghĩa class hay hàm cấp module trùng tên: đừng
  dựa vào nó, hãy tự đặt `name` ở chỗ cần;
- giá trị mà Cogover không lần ra được (tham số của hàm, kết quả một lời gọi) có phương
  thức trùng tên một phương thức built-in chỉ đọc được nhận (`map`, `filter`,
  `includes`, `join`...), hoặc có getter, setter, `Proxy`, iterator, phương thức
  `toString`, `valueOf`, `toJSON` hay `Symbol` chạy khi code lúc nạp đọc hay chuyển đổi
  nó, thì không được kiểm;
- đối tượng built-in bị sửa qua tên khác (`const p = Array.prototype; p.x = ...`) rồi
  hoàn tác trong lúc nạp thì không được thấy;
- code lúc nạp phụ thuộc ngày giờ thì chạy như vào ngày publish.

Hãy giữ code như vậy trong hàm xử lý. Xem danh sách `REQUIRED_MODULES` của load
profile: nếu có file thay đổi đối tượng của file khác, hay có lời gọi mà Cogover không
phân giải được, và bạn không chắc là vô hại, thì đừng khai báo `true`. Không chắc thì
đừng khai báo.

## Nhận webhook

Hệ thống bên ngoài có thể gọi một route mà không cần phiên người dùng Cogover thông
qua **inbound access** do quản trị viên tạo cho project. Quản trị viên đưa cho hệ
thống bên ngoài URL có dạng
`https://{WORKSPACE_DOMAIN}/api/v1/ts-projects/{projectSlug}/hooks/{inboundId}/{route}`
cùng với một inbound key hoặc một HMAC signing secret. Cogover xác thực từng lời
gọi và từ chối lời gọi không hợp lệ trước khi module chạy; module thấy lời gọi tại
`/hooks/{route}` với `invocation.identity === "inbound"`.

```typescript
import { createRouter, defineJob } from "@cogover/sdk";

interface PaymentEvent { id: string; orderId: string; status: "succeeded" | "failed" }

const router = createRouter();
router.post("/hooks/payments", async ({ request, invocation, crypto, jobs, response }) => {
  if (invocation.identity !== "inbound") return response.empty({ status: 403 });

  // Tuỳ chọn: nhà cung cấp này còn ký "<timestamp>.<raw body>" bằng secret riêng của họ.
  const timestamp = request.headers["x-payment-timestamp"] ?? "";
  const expected = await crypto.hmacSha256(
    { secret: "payment_signing_secret" }, `${timestamp}.${request.rawBody ?? ""}`);
  if (!crypto.timingSafeEqual(`sha256=${expected}`, request.headers["x-payment-signature"] ?? "")) {
    return response.empty({ status: 401 });
  }

  const event = request.body as Partial<PaymentEvent>;
  if (typeof event.id !== "string" || typeof event.orderId !== "string") {
    return response.json({ error: "Invalid event" }, { status: 400 });
  }
  await jobs.enqueue("sync_payment", event, { idempotencyKey: `payment:${event.id}` });
  return response.json({ received: true }, { status: 202 });
});
export default router.toHandler();

export const jobs = [
  defineJob<PaymentEvent>({ key: "sync_payment" }, async ({ payload, data }) => {
    if (!payload) return;
    // ID từ bên ngoài là chuỗi thường: đọc record trước, rồi cập nhật qua ID của chính record.
    const orders = data.object("order");
    const order = await orders.records.get(payload.orderId, { fields: ["status"] });
    if (!order) return;
    await orders.records.update(order.id, {
      status: payload.status === "succeeded" ? "processed" : "cancelled",
    });
  }),
];
```

- `request.rawBody` là body đúng như đã nhận và `request.contentType` là content
  type của nó, nên handler có thể kiểm tra chữ ký của bên gửi hoặc parse body không
  phải JSON. `request.body` chứa JSON object đã parse, hoặc `{}` với body dạng khác.
- Lời gọi inbound không có người dùng. `data.object()` dùng danh tính system và chỉ
  hoạt động khi identity policy cho phép; `data.asUser()` và `data.asSystem()` tuân
  theo policy như thông thường. Nên xác nhận nhanh rồi enqueue job — job cũng chạy
  dưới danh tính system.
- Nhà cung cấp gửi lại webhook không nhận được trả lời 2xx, nên hãy dùng ID riêng
  của sự kiện làm `idempotencyKey` của job.

Xem [Inbound webhook](cogover-sdk-api-reference.md#inbound-webhook) để biết đầy đủ quy tắc.
