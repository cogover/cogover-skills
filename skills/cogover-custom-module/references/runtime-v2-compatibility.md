# Tương thích Runtime V2

Snapshot hướng dẫn "Tương thích Runtime V2", mục [Hồ sơ nạp](custom-backend-module-api-reference.md#hồ-sơ-nạp) của Backend API Reference, mục [Định dạng và sắp xếp](cogover-sdk-api-reference.md#định-dạng-và-sắp-xếp) của SDK API reference (`@cogover/sdk` `0.19.0`, mục Múi giờ theo `0.20.0` ngày `2026-12-03`) và `cogover-dev run --runtime-v2` (Dev CLI `0.23.0`) ngày `2026-12-02`, sắp xếp lại cho agent. Đọc khi viết, review, publish hoặc chuyển đổi code Custom Backend Module, và khi kết quả publish có cảnh báo mã bắt đầu bằng `RUNTIME_V2_`. Chỉ áp dụng cho code backend; code frontend chạy trong trình duyệt (custom component, Federation Page, single page app, Layout Rule Script) không bị ảnh hưởng.

## 1. Bối cảnh

- Runtime V2 là runtime mới chạy code Custom Backend Module. Mọi Project sẽ chuyển sang Runtime V2. Nó chạy đúng module đã biên dịch như trước: route, record trigger, background job, Custom Module Action, dịch vụ của `@cogover/sdk`, phân quyền và ngân sách mỗi lượt gọi đều hoạt động như hiện nay. Một vài hành vi JavaScript khác trước (mục 2).
- Viết mọi code backend để chạy đúng trên Runtime V2. Các quy tắc trong tài liệu này đúng trên cả Runtime V2 lẫn runtime trước đây, nên áp dụng ngay, không phụ thuộc Workspace đang chạy runtime nào.
- Không bắt buộc SDK hay Dev CLI mới: `cogover-dev publish` in cảnh báo với phiên bản CLI đang dùng. `@cogover/sdk` `0.19.0` cho import các hàm định dạng và sắp xếp (mục 3, 4) thay vì chép, `0.20.0` thêm các hàm múi giờ (mục 3); `@cogover/dev-cli` `0.23.0` liệt kê các chỗ của từng cảnh báo và có thêm `cogover-dev run --runtime-v2` (mục 11). Version đã sửa phải được publish và activate như thường lệ; Cogover không tự sửa version đã activate.
- Version mà code lúc nạp ném lỗi hoặc vượt giới hạn trên Runtime V2 (ví dụ `new Intl.NumberFormat(...)` ở top-level của một file): publish vẫn thành công, version tiếp tục chạy trên runtime trước nên các lượt gọi vẫn hoạt động, và load profile có cảnh báo `RUNTIME_V2_INIT_FAILED` với `message` kết thúc bằng lỗi. Sửa rồi publish lại.

Những gì không đổi:

- Code TypeScript, `@cogover/sdk`, `cogover.json` và các lệnh publish, activate.
- Định dạng request và response, status code, lớp lỗi và mã lỗi của SDK, identity policy và ngân sách mỗi lượt gọi (số lời gọi, số record đọc và ghi).
- Mỗi request bắt đầu từ module như lúc vừa nạp: biến mà một request thay đổi không được request sau nhìn thấy, như trước.
- Múi giờ là GMT+7. `new Date(...)`, `getHours()`, `getDate()`, `toISOString()` và `Date.UTC(...)` cho kết quả như trước với ngày từ năm 1976 trở đi.
- `eval` và `new Function` vẫn bị cấm.
- JavaScript hiện đại chạy được trên cả hai runtime, ví dụ `Array.prototype.toSorted`, `Object.groupBy`, `Promise.withResolvers`, `Set.prototype.union`, `Array.fromAsync`, `String.prototype.normalize`, biểu thức chính quy có lookbehind, `\p{...}` và cờ `v`, và `toUpperCase()`/`toLowerCase()` với tiếng Việt.

## 2. Khác biệt và việc phải làm

| Khác biệt | Cảnh báo lúc publish | Phải làm | Mục |
|---|---|---|---|
| Không có đối tượng `Intl` | `RUNTIME_V2_INTL` | Định dạng và sắp xếp bằng hàm của SDK hoặc bản chép (mục 3) | 3, 4 |
| `toLocaleString`, `toLocaleDateString`, `toLocaleTimeString`, `localeCompare` bỏ qua locale và tùy chọn | `RUNTIME_V2_LOCALE_METHOD` | Dùng hàm của SDK hoặc bản chép (mục 3) | 3, 4 |
| Code chạy lúc nạp module chỉ chạy một lần | `RUNTIME_V2_TOP_LEVEL_ONCE` | Tính giá trị phụ thuộc thời gian hoặc ngẫu nhiên trong handler | 5 |
| Thông điệp lỗi của engine và `error.stack` khác | `RUNTIME_V2_ERROR_TEXT` | Kiểm tra `error.name`, lớp lỗi SDK hoặc mã lỗi của project | 8 |
| Không có đối tượng `Atomics` | `RUNTIME_V2_ATOMICS` | Bỏ đi | 9 |
| Không giới hạn số câu lệnh; vòng lặp không dừng sẽ dừng theo giới hạn thời gian | không có | Giữ mọi vòng lặp có giới hạn | 7 |
| Một số phương thức có sẵn cần nhiều bộ nhớ hơn với chuỗi rất lớn | không có | Xử lý văn bản lớn theo từng phần | 7 |
| Đệ quy quá sâu ném `RangeError` | không có | Không dựa vào độ sâu đệ quy | 9 |
| Module không khởi động được trên Runtime V2 | `RUNTIME_V2_INIT_FAILED` | Sửa lỗi cảnh báo nêu rồi publish lại | 10 |
| Bước kiểm tra không đọc hết project | `RUNTIME_V2_ANALYSIS_INCOMPLETE` | Tự rà code theo tài liệu này | 10 |

## 3. Số, tiền tệ và ngày giờ

Runtime V2 không có `Intl`, và các phương thức locale định dạng như khi không truyền locale: số không có dấu phân cách hàng nghìn, tùy chọn như `style: "currency"` hay `minimumFractionDigits` bị bỏ qua, ngày có dạng `MM/DD/YYYY` với giờ 12 tiếng.

| Code | Runtime trước | Runtime V2 |
|---|---|---|
| `(1234567.891).toLocaleString("vi-VN")` | `1.234.567,891` | `1234567.891` |
| `(1234567.891).toLocaleString()` | `1,234,567.891` | `1234567.891` |
| `(1234.5).toLocaleString("en-US", { minimumFractionDigits: 2 })` | `1,234.50` | `1234.5` |
| `(1234567).toLocaleString("vi-VN", { style: "currency", currency: "VND" })` | `1.234.567 ₫` | `1234567` |
| `date.toLocaleDateString("vi-VN")` | `29/5/2026` | `05/29/2026` |
| `date.toLocaleTimeString("vi-VN")` | `14:05:09` | `02:05:09 PM` |
| `new Intl.NumberFormat("vi-VN").format(1234.5)` | `1.234,5` | `ReferenceError` |

`date` là 14:05:09 ngày 29/5/2026 theo GMT+7. Code dùng `Intl` ném `ReferenceError` khi chạy tới: trong handler thì request đó lỗi; lúc nạp module thì module không khởi động được trên Runtime V2 (`RUNTIME_V2_INIT_FAILED`).

Quy tắc: không dùng `Intl`, `toLocaleString`, `toLocaleDateString`, `toLocaleTimeString` trong code backend. Dùng `formatNumber`, `formatVnd`, `formatUsd`, `formatDate` (cùng hằng số `VIETNAM_OFFSET_MINUTES`, kiểu `NumberLocale`) và `compareVietnamese`, `sortVietnamese` (mục 4). Đây là hàm thuần: không gọi dịch vụ nào của Cogover, không tính vào ngân sách nào, dùng được ở mọi nơi kể cả lúc module đang nạp, và cho cùng chuỗi kết quả trên Runtime V2, trên runtime trước và trên Node.js.

### Import từ SDK hay chép file

| Điều kiện | Cách dùng |
|---|---|
| `npm ls @cogover/sdk` từ `0.19.0` | **Mặc định:** import từ `@cogover/sdk` |
| Project giữ `@cogover/sdk` dưới `0.19.0` | Chép nguyên văn `src/lib/format.ts` và `src/lib/compare.ts` bên dưới |
| Publish code import các hàm này thất bại vì Workspace chưa hỗ trợ SDK `0.19.0` | Chuyển sang bản chép (cách làm ngay dưới bảng) |

- Workspace build version bằng `@cogover/sdk` của chính nó, như với `router.route()` ([Giữ module nạp nhanh, mục 2](keep-module-fast-to-load.md#2-điều-kiện-phiên-bản-và-môi-trường)): code import các hàm này chỉ publish được trên Workspace mà Cogover đã hỗ trợ `@cogover/sdk` `0.19.0`. Trên Workspace chưa hỗ trợ, typecheck và chạy local vẫn đạt nhưng publish thất bại với lỗi biên dịch nêu tên hàm: version `FAILED` với `buildErrorCode` `TYPESCRIPT_COMPILE_FAILED`, CLI báo `PUBLISH_BUILD_FAILED` kèm `TYPESCRIPT_COMPILE_FAILED: No matching export in "cogover-sdk:@cogover/sdk" for import "formatVnd"` (tên hàm theo import đầu tiên không có). Version đang active không đổi.
- Gặp lỗi đó: chép `format.ts`/`compare.ts` nguyên văn vào `src/lib/`, chỉ đổi các dòng import sang file của project (tên hàm, tham số và kết quả giống hệt bản trong SDK), chạy lại typecheck và test, publish lại (xác nhận như mọi lần publish), rồi báo người dùng: Workspace chưa hỗ trợ import các hàm định dạng từ SDK nên module dùng bản chép trong project, hành vi như nhau. Không cần đổi lại khi Workspace hỗ trợ về sau.
- Mỗi project chỉ dùng một nguồn (SDK hoặc bản chép) cho các hàm này.

Import từ SDK:

```typescript
import { compareVietnamese, formatDate, formatNumber, formatVnd, sortVietnamese } from "@cogover/sdk";

formatNumber(1234567.891);                                 // "1.234.567,891"
formatNumber(1234.5, "en", 2, 2);                          // "1,234.50"
formatVnd(1234567);                                        // "1.234.567 ₫"
formatDate(Date.UTC(2026, 4, 29, 7, 5, 9), "dd/MM/yyyy HH:mm"); // "29/05/2026 14:05"
sortVietnamese(["Bình", "An", "Ân", "Đức", "Dũng"]);       // ["An", "Ân", "Bình", "Dũng", "Đức"]
names.sort(compareVietnamese);
```

Bản chép: chép nguyên văn file dưới vào Project thành `src/lib/format.ts` (không sửa logic; chỉ chỉnh đường dẫn import ở nơi dùng theo quy ước của project):

```typescript
// src/lib/format.ts
// Number, currency, date and time formatting without Intl or toLocale* methods.

export type NumberLocale = "vi" | "en";

const SEPARATORS: Record<NumberLocale, { group: string; decimal: string }> = {
  vi: { group: ".", decimal: "," },
  en: { group: ",", decimal: "." },
};

/** Plain decimal digits of a finite, non-negative number ("1e+21" becomes "1000000000000000000000"). */
function plainDigits(value: number): string {
  const text = String(value);
  const match = /^(\d+)(?:\.(\d+))?e([+-]\d+)$/.exec(text);
  if (match === null) return text;
  const whole = match[1] ?? "";
  const digits = whole + (match[2] ?? "");
  const point = whole.length + Number(match[3]);
  if (point <= 0) return "0." + "0".repeat(-point) + digits;
  if (point >= digits.length) return digits + "0".repeat(point - digits.length);
  return digits.slice(0, point) + "." + digits.slice(point);
}

/** Rounds a plain decimal string to `decimals` digits, half away from zero. Returns [integer, fraction]. */
function roundDigits(text: string, decimals: number): [string, string] {
  const [integer = "", fraction = ""] = text.split(".");
  if (fraction.length <= decimals) return [integer, fraction.padEnd(decimals, "0")];
  const kept = (integer + fraction.slice(0, decimals)).split("").map(Number);
  if (Number(fraction[decimals]) >= 5) {
    let index = kept.length - 1;
    while (index >= 0 && kept[index] === 9) {
      kept[index] = 0;
      index -= 1;
    }
    if (index < 0) kept.unshift(1);
    else kept[index] = (kept[index] ?? 0) + 1;
  }
  const all = kept.join("");
  const cut = all.length - decimals;
  return [all.slice(0, cut), all.slice(cut)];
}

/** The value as a number, or a TypeError: money is never formatted from a string, null or undefined by mistake. */
function checkNumber(value: unknown, name: string): number {
  if (typeof value !== "number") {
    throw new TypeError(name + " expects a number, got " + (value === null ? "null" : typeof value));
  }
  return value;
}

/** A number of decimals: an integer from 0 to 20, or a RangeError. */
function checkDecimals(value: unknown, name: string): number {
  if (typeof value !== "number" || !Number.isInteger(value) || value < 0 || value > 20) {
    throw new RangeError(name + " must be an integer from 0 to 20");
  }
  return value;
}

/**
 * Formats a number like `toLocaleString` did: grouping every 3 digits, at most `maxDecimals` decimals
 * (trailing zeros removed down to `minDecimals`), rounding half away from zero.
 * formatNumber(1234567.891, "vi") === "1.234.567,891"; formatNumber(1234567.891, "en", 2) === "1,234,567.89"
 * Throws a TypeError when `value` is not a number (a string, null, undefined, a bigint) and a RangeError for another
 * locale than "vi" or "en" or decimals that are not integers from 0 to 20.
 */
export function formatNumber(value: number, locale: NumberLocale = "vi", maxDecimals = 3, minDecimals = 0): string {
  checkNumber(value, "formatNumber");
  if (typeof locale !== "string" || !Object.prototype.hasOwnProperty.call(SEPARATORS, locale)) {
    throw new RangeError("formatNumber supports the locales \"vi\" and \"en\", not " + String(locale));
  }
  checkDecimals(maxDecimals, "maxDecimals");
  checkDecimals(minDecimals, "minDecimals");
  if (minDecimals > maxDecimals) throw new RangeError("minDecimals must not be greater than maxDecimals");
  if (Number.isNaN(value)) return "NaN";
  if (!Number.isFinite(value)) return value > 0 ? "\u221e" : "-\u221e";
  const { group, decimal } = SEPARATORS[locale];
  let [integer, fraction] = roundDigits(plainDigits(Math.abs(value)), maxDecimals);
  while (fraction.length > minDecimals && fraction.endsWith("0")) fraction = fraction.slice(0, -1);
  integer = integer.replace(/^0+(?=\d)/, "");
  const grouped = integer.replace(/\B(?=(\d{3})+(?!\d))/g, group);
  const sign = value < 0 || Object.is(value, -0) ? "-" : "";
  return sign + grouped + (fraction.length > 0 ? decimal + fraction : "");
}

/** Vietnamese dong, no decimals: formatVnd(1234567) === "1.234.567 \u20ab" (no-break space before the sign). */
export function formatVnd(value: number): string {
  return formatNumber(checkNumber(value, "formatVnd"), "vi", 0, 0) + "\u00a0\u20ab";
}

/** US dollars, 2 decimals: formatUsd(1234.5) === "$1,234.50", formatUsd(-3) === "-$3.00". */
export function formatUsd(value: number): string {
  const text = formatNumber(Math.abs(checkNumber(value, "formatUsd")), "en", 2, 2);
  return (value < 0 || Object.is(value, -0) ? "-$" : "$") + text;
}

/** Vietnam time (GMT+7, no daylight saving). */
export const VIETNAM_OFFSET_MINUTES = 7 * 60;

const pad = (value: number, length = 2): string => String(value).padStart(length, "0");

/**
 * Formats a date in a fixed time zone (default GMT+7). Tokens: yyyy, MM, M, dd, d, HH, H, hh, h, mm, ss, a (AM/PM).
 * Text in single quotes is copied as is. formatDate(Date.UTC(2026, 4, 29, 7, 5, 9), "dd/MM/yyyy HH:mm") === "29/05/2026 14:05"
 * An invalid date gives "Invalid Date". Throws a TypeError when `value` is neither a Date nor a number, and a RangeError
 * for an offset that is not an integer from -1440 to 1440 or a date outside the years 1 to 9999 in that offset.
 */
export function formatDate(value: Date | number, pattern = "dd/MM/yyyy", offsetMinutes = VIETNAM_OFFSET_MINUTES): string {
  if (typeof value !== "number" && !(value instanceof Date)) {
    throw new TypeError("formatDate expects a Date or a number of milliseconds");
  }
  if (typeof pattern !== "string") throw new TypeError("formatDate expects the pattern as a string");
  if (typeof offsetMinutes !== "number" || !Number.isInteger(offsetMinutes) || Math.abs(offsetMinutes) > 1440) {
    throw new RangeError("offsetMinutes must be an integer from -1440 to 1440");
  }
  const time = typeof value === "number" ? value : value.getTime();
  if (!Number.isFinite(time)) return "Invalid Date";
  const shifted = new Date(time + offsetMinutes * 60_000);
  const year = shifted.getUTCFullYear();
  if (!(year >= 1 && year <= 9999)) throw new RangeError("formatDate supports the years 1 to 9999");
  const hours = shifted.getUTCHours();
  const parts: Record<string, string> = {
    yyyy: pad(year, 4),
    MM: pad(shifted.getUTCMonth() + 1),
    M: String(shifted.getUTCMonth() + 1),
    dd: pad(shifted.getUTCDate()),
    d: String(shifted.getUTCDate()),
    HH: pad(hours),
    H: String(hours),
    hh: pad(hours % 12 === 0 ? 12 : hours % 12),
    h: String(hours % 12 === 0 ? 12 : hours % 12),
    mm: pad(shifted.getUTCMinutes()),
    ss: pad(shifted.getUTCSeconds()),
    a: hours < 12 ? "AM" : "PM",
  };
  return pattern.replace(/'([^']*)'|yyyy|MM|M|dd|d|HH|H|hh|h|mm|ss|a/g,
    (token: string, quoted?: string) => quoted ?? parts[token] ?? token);
}
```

Thay từng lời gọi (với bản chép; import từ SDK thì chỉ khác dòng import):

```typescript
import { formatDate, formatNumber, formatUsd, formatVnd } from "./lib/format";

formatNumber(1234567.891);              // "1.234.567,891"   thay cho (1234567.891).toLocaleString("vi-VN")
formatNumber(1234567.891, "en", 2);     // "1,234,567.89"
formatNumber(1234.5, "en", 2, 2);       // "1,234.50"        thay cho toLocaleString("en-US", { minimumFractionDigits: 2 })
formatNumber(-2.5, "vi", 0);            // "-3"
formatVnd(1234567);                     // "1.234.567 ₫"     thay cho toLocaleString("vi-VN", { style: "currency", currency: "VND" })
formatUsd(-1234.5);                     // "-$1,234.50"
formatDate(Date.UTC(2026, 4, 29, 7, 5, 9), "d/M/yyyy");          // "29/5/2026"   thay cho toLocaleDateString("vi-VN")
formatDate(Date.UTC(2026, 4, 29, 7, 5, 9), "dd/MM/yyyy HH:mm");  // "29/05/2026 14:05"
formatDate(new Date(), "HH:mm 'ngày' dd/MM/yyyy");               // ví dụ "09:30 ngày 02/12/2026"
```

Hành vi và giới hạn, như nhau cho bản trong SDK và bản chép (đã được đối chiếu với `toLocaleString` của runtime trước cho `vi-VN` và `en-US` với số dương và số âm, làm tròn `1.005`, `2.5`, `999.9995`, giá trị tới `1e21` và giá trị rất nhỏ):

- `formatNumber` làm tròn nửa ra xa số 0, như `toLocaleString` đã làm, trên dạng thập phân ngắn nhất của số; không dùng ký hiệu khoa học; `NaN` và vô cực cho `NaN`, `∞`, `-∞`.
- Chỉ nhận số. `toLocaleString` và `Intl` tự đổi giá trị khác thành số mà không báo (`"1234.5"` thành `1.234,5`, `null` thành `0`, `undefined` thành `NaN`); `formatNumber`, `formatVnd` và `formatUsd` ném `TypeError` khi nhận chuỗi, `null`, `undefined` hoặc `bigint`. Tự đổi và kiểm tra giá trị trước, ví dụ `formatVnd(Number(row.amount))`. Locale khác `"vi"`/`"en"` và số chữ số thập phân không phải số nguyên từ 0 đến 20 ném `RangeError`.
- Số 0 âm giữ dấu như `toLocaleString`: `formatNumber(-0)` cho `-0`; `formatVnd(-0.4)` cho `-0 ₫`, `formatUsd(-0.004)` cho `-$0.00`. Không muốn dấu thì làm tròn trước rồi cộng `0`: `formatVnd(Math.round(value) + 0)`.
- `formatVnd` dùng dấu cách không ngắt dòng (` `) trước `₫`, như runtime trước; test so sánh với đúng ký tự đó.
- `formatDate` dùng độ lệch cố định, mặc định GMT+7, không có giờ mùa hè; trước năm 1976 runtime trước dùng độ lệch lịch sử của Việt Nam (ví dụ GMT+8 năm 1970). Truyền độ lệch khác (phút) cho một độ lệch cố định khác, ví dụ `formatDate(value, "dd/MM/yyyy HH:mm", 0)` cho UTC; múi giờ có giờ mùa hè hoặc từng đổi độ lệch dùng [Các múi giờ khác](#các-múi-giờ-khác). Ngày không hợp lệ cho `Invalid Date`; giá trị không phải `Date` hay số ném `TypeError`; độ lệch không phải số nguyên từ -1440 đến 1440, hoặc ngày ngoài các năm 1 đến 9999, ném `RangeError`.
- Không hỗ trợ tên tháng, tên thứ; cần thì tự viết.

### Các múi giờ khác

`formatDate` chỉ biết một độ lệch cố định. Với mọi múi giờ khác, kèm giờ mùa hè và lịch sử của nó, dùng các hàm múi giờ của `@cogover/sdk` từ `0.20.0`: `formatInTimeZone`, `timeZoneOffsetMinutes`, `toZonedParts`, `fromZonedParts`, `resolveZonedParts`, `isSupportedTimeZone`, `supportedTimeZones`, `TIME_ZONE_DATA_VERSION` (chi tiết ở mục [Múi giờ](cogover-sdk-api-reference.md#múi-giờ) của SDK API reference). Các hàm tự mang quy tắc của cơ sở dữ liệu múi giờ IANA (bản `TIME_ZONE_DATA_VERSION`, 2026e), nên kết quả giống nhau trên Runtime V2, runtime trước và máy local. Hướng dẫn sản phẩm không có bản chép cho các hàm này: không tự viết bảng múi giờ.

- Điều kiện publish như bảng [Import từ SDK hay chép file](#import-từ-sdk-hay-chép-file), với SDK `0.20.0`: code import chỉ publish được trên Workspace mà Cogover đã hỗ trợ SDK `0.20.0`; Workspace chưa hỗ trợ thì publish thất bại với lỗi biên dịch nêu tên hàm, ví dụ `PUBLISH_BUILD_FAILED` kèm `TYPESCRIPT_COMPILE_FAILED: No matching export in "cogover-sdk:@cogover/sdk" for import "formatInTimeZone"`. Khi đó, hoặc với project phải giữ SDK dưới `0.20.0`: không có cách thay cho múi giờ có giờ mùa hè hoặc từng đổi độ lệch; chỉ dùng được giờ GMT+7 hay một độ lệch cố định khác bằng `formatDate(value, pattern, offsetMinutes)`. Báo người dùng giới hạn đó và chờ Workspace hỗ trợ trước khi bàn giao yêu cầu theo múi giờ như vậy.

Thay từng chỗ dùng `timeZone` trong `Intl` hay `toLocale*`:

| Trước | Sau (`@cogover/sdk` 0.20.0) |
|---|---|
| `date.toLocaleString("vi-VN", { timeZone: zone })` | `formatInTimeZone(date, zone, "HH:mm:ss d/M/yyyy")` |
| `date.toLocaleString("en-US", { timeZone: zone })` | `formatInTimeZone(date, zone, "M/d/yyyy, h:mm:ss a")` |
| `new Intl.DateTimeFormat("en-GB", { timeZone: zone, day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit", hour12: false }).format(date)` | `formatInTimeZone(date, zone, "dd/MM, HH:mm")` |
| `formatToParts` của một formatter có `timeZone` | `toZonedParts(date, zone)` (các con số: năm, tháng, ngày, giờ, ..., thứ) |
| độ lệch tính từ `formatToParts` | `timeZoneOffsetMinutes(date, zone)` |
| đổi giờ đồng hồ trong một zone ra thời điểm bằng cách thử dần | `fromZonedParts({ year, month, day, hour, minute }, zone)` |
| `try { new Intl.DateTimeFormat("en", { timeZone: zone }) } catch { ... }` để kiểm tra zone | `isSupportedTimeZone(zone)` |
| `Intl.supportedValuesOf("timeZone")` | `supportedTimeZones()` |

```typescript
import { formatInTimeZone, fromZonedParts, isSupportedTimeZone, toZonedParts } from "@cogover/sdk";

const zone = isSupportedTimeZone(branch.timeZone) ? branch.timeZone : "Asia/Ho_Chi_Minh";
formatInTimeZone(Date.UTC(2026, 4, 29, 7, 5), "Asia/Kolkata", "dd/MM/yyyy HH:mm");  // "29/05/2026 12:35"
toZonedParts(Date.UTC(2026, 4, 29, 7, 5), "America/New_York");  // { year: 2026, month: 5, day: 29, hour: 3, ..., weekday: 5, offsetMinutes: -240 }
const dayStart = fromZonedParts({ year: 2026, month: 5, day: 29 }, zone);
```

Giờ đồng hồ không tồn tại (đồng hồ nhảy tiến) hoặc có hai lần (đồng hồ lùi lại) cho thời điểm sau trong trường hợp đầu và thời điểm trước trong trường hợp sau, như `Date` của JavaScript; truyền `{ disambiguation: "earlier" | "later" | "reject" }` để chọn, hoặc gọi `resolveZonedParts` để xem cả hai thời điểm. Tên zone không phân biệt hoa thường, link như `Asia/Saigon` và độ lệch như `+05:30` đều được nhận. Các tên mà cơ sở dữ liệu múi giờ đã bỏ (`US/Pacific-New`, `SystemV/...`), dù `Intl` có thể vẫn nhận, bị từ chối bằng `RangeError`: tự đổi chúng sang một zone hiện hành. Múi giờ không biết ném `RangeError` (`Unknown time zone: <tên>`); giá trị lấy từ dữ liệu hay input thì kiểm bằng `isSupportedTimeZone` trước.

## 4. So sánh và sắp xếp chuỗi

Trên Runtime V2, `localeCompare` so theo mã ký tự, dù truyền locale hay tùy chọn gì: chữ tiếng Việt có dấu đứng sau `z`, chữ hoa đứng trước chữ thường.

| Code | Runtime trước | Runtime V2 |
|---|---|---|
| `["b", "ă", "a", "â", "d", "đ"].sort((x, y) => x.localeCompare(y, "vi")).join("")` | `aăâbdđ` | `abdâăđ` |
| `"a".localeCompare("B")` | `-1` | `1` |
| `"a10".localeCompare("a2", undefined, { numeric: true })` | `1` | `-1` |

Quy tắc: không dùng `localeCompare` (kể cả trong `sort`) cho chuỗi hiển thị cho người dùng. Import `compareVietnamese` và `sortVietnamese` từ `@cogover/sdk` theo cùng điều kiện ở mục 3; bản chép là file dưới, chép nguyên văn thành `src/lib/compare.ts`:

```typescript
// src/lib/compare.ts
// Vietnamese-aware comparison without Intl or localeCompare: letters in Vietnamese alphabet order
// (a ă â b c d đ e ê ... o ô ơ ... u ư ...), then tone marks, then lower case before upper case.

const ALPHABET = "a\u0103\u00e2bcd\u0111e\u00eafghijklmno\u00f4\u01a1pqrstu\u01b0vwxyz";
// A letter followed by one of these marks is another letter of the alphabet (ă, â, ê, ô, ơ, ư).
const MARKED_LETTERS: Record<string, string> = {
  "a\u0306": "\u0103", "a\u0302": "\u00e2", "e\u0302": "\u00ea",
  "o\u0302": "\u00f4", "o\u031b": "\u01a1", "u\u031b": "\u01b0",
};
// Tone marks, in order: huyền, hỏi, ngã, sắc, nặng.
const TONES = ["\u0300", "\u0309", "\u0303", "\u0301", "\u0323"];
// Letters that look like a Vietnamese or English one sort with it (Ð U+00D0 is often typed for Đ but sorts as D).
const LOOK_ALIKE: Record<string, string> = { "\u00f0": "d", "\u00f8": "o", "\u0131": "i", "\u0142": "l" };

interface Unit { primary: number; tone: number; upper: number }

function units(text: string): Unit[] {
  const result: Unit[] = [];
  const chars = Array.from(text.normalize("NFD"));
  for (let index = 0; index < chars.length; index += 1) {
    const char = chars[index] ?? "";
    const lower = char.toLowerCase();
    let letter = LOOK_ALIKE[lower] ?? lower;
    let tone = letter === lower ? 0 : TONES.length + 1;
    while (index + 1 < chars.length && /\p{M}/u.test(chars[index + 1] ?? "")) {
      const mark = chars[index + 1] ?? "";
      const toneIndex = TONES.indexOf(mark);
      if (toneIndex >= 0) tone = toneIndex + 1;
      else letter = MARKED_LETTERS[letter + mark] ?? letter;
      index += 1;
    }
    const code = letter.codePointAt(0) ?? 0;
    const position = ALPHABET.indexOf(letter);
    let primary: number;
    if (position >= 0) primary = 3_000_000 + position;
    else if (/\d/.test(letter)) primary = 2_000_000 + code;
    else if (/\s/u.test(letter)) primary = code;
    else if (/[\p{P}\p{S}]/u.test(letter)) primary = 1_000_000 + code;
    else primary = 4_000_000 + code;
    result.push({ primary, tone, upper: char !== lower ? 1 : 0 });
  }
  return result;
}

function compareLevel(left: Unit[], right: Unit[], key: keyof Unit): number {
  const length = Math.min(left.length, right.length);
  for (let index = 0; index < length; index += 1) {
    const a = left[index]?.[key] ?? 0;
    const b = right[index]?.[key] ?? 0;
    if (a !== b) return a < b ? -1 : 1;
  }
  return left.length === right.length ? 0 : left.length < right.length ? -1 : 1;
}

/** Negative, zero or positive: the order a.localeCompare(b, "vi") gave on the previous runtime, for Vietnamese and English text. */
export function compareVietnamese(a: string, b: string): number {
  const left = units(a);
  const right = units(b);
  return compareLevel(left, right, "primary") || compareLevel(left, right, "tone")
    || compareLevel(left, right, "upper");
}

/** A sorted copy: sortVietnamese(["Bình", "An", "Ân", "Đức", "Dũng"]) returns ["An", "Ân", "Bình", "Dũng", "Đức"]. */
export function sortVietnamese<T>(items: readonly T[], key: (item: T) => string = String): T[] {
  return [...items].sort((left, right) => compareVietnamese(key(left), key(right)));
}
```

Sắp xếp bằng nó (với bản chép; import từ SDK thì chỉ khác dòng import):

```typescript
import { compareVietnamese, sortVietnamese } from "./lib/compare";

names.sort(compareVietnamese);                                  // thay cho names.sort((a, b) => a.localeCompare(b, "vi"))
sortVietnamese(["Bình", "An", "Ân", "Đức", "Dũng"]);            // ["An", "Ân", "Bình", "Dũng", "Đức"]
sortVietnamese(customers, (customer) => customer.name);         // bản sao đã sắp xếp theo tên
```

`compareVietnamese` cho thứ tự của `localeCompare(..., "vi")` trên runtime trước với chữ cái tiếng Việt, tiếng Anh và chữ số: theo bảng chữ cái tiếng Việt (`a ă â b c d đ e ê ... o ô ơ ... u ư ...`), rồi dấu thanh (không dấu, huyền, hỏi, ngã, sắc, nặng), rồi chữ thường trước chữ hoa. Chuỗi viết bằng dấu tổ hợp (`"Thủy"`) và chữ dựng sẵn (`"Thủy"`) được coi là bằng nhau. Đã đối chiếu với runtime trước trên mọi cặp của 90 tên và từ tiếng Việt, tiếng Anh. Giới hạn:

- Chữ số so từng chữ số một (`"10"` đứng trước `"9"`, như trước). Không có tùy chọn so theo số: mã như `a2`, `a10` cần theo số thì tự so phần số.
- Dấu cách, dấu câu và ký hiệu đứng trước chữ số và chữ cái, nhưng thứ tự giữa chúng với nhau có thể khác trước.
- Chữ khác (`ß`, `Æ`, Hy Lạp, Kirin...) đứng sau `z`, trừ `Ð`, `Ø`, `ı`, `ł` được xếp như `D`, `O`, `I`, `L` như trước.

## 5. Code chạy lúc nạp module

Code ở top-level của các file, ngoài mọi handler, chạy khi module được nạp. Trên runtime trước nó chạy lại ở mỗi request; trên Runtime V2 nó chỉ chạy **một lần**, khi version được chuẩn bị, và mọi request bắt đầu từ kết quả đó. Giá trị tính ở top-level từ đồng hồ hoặc ngẫu nhiên giữ nguyên cho mọi request và có thể khác nhau giữa các máy chủ của Workspace:

```typescript
// Trước: chỉ đúng trên runtime trước
const startedAt = Date.now();                 // đứng yên trên Runtime V2
const requestId = Math.random().toString(36); // giống nhau ở mọi request
const today = new Date().toISOString().slice(0, 10);

router.get("/status", () => ({ startedAt, requestId, today }));
```

```typescript
// Sau: tính cho từng request
router.get("/status", () => ({
  startedAt: Date.now(),
  requestId: Math.random().toString(36),
  today: new Date().toISOString().slice(0, 10),
}));
```

Trên Runtime V2, hai lần gọi bản đầu tiên cách nhau vài giây trả về cùng `startedAt` và `requestId`.

- `RUNTIME_V2_TOP_LEVEL_ONCE` nêu từng lời gọi `Date.now()`, `new Date()` không đối số, `Date()`, `Math.random()` và `console` chạy lúc nạp module, kể cả trong hàm mà top-level gọi; khi đó `via` nêu câu lệnh top-level đã gọi hàm.
- `console.log` ở top-level không xuất hiện trong output của request: log trong handler.
- `Intl` dùng ở top-level (ví dụ `const fmt = new Intl.NumberFormat("vi-VN")`) làm module không khởi động được trên Runtime V2 (`RUNTIME_V2_INIT_FAILED`).
- An toàn ở top-level trên cả hai runtime: hằng số, bảng tra cứu, đối tượng cấu hình, biểu thức chính quy, hàm tiện ích thuần, `createRouter()` và đăng ký route, `defineTrigger`, `defineJob`, `defineAction`.
- Cache hoặc bộ đếm khai báo ở top-level và được handler ghi vào bắt đầu rỗng ở mỗi request trên cả hai runtime: không bao giờ mang dữ liệu từ request này sang request sau. Giữ dữ liệu giữa các request bằng [`state.namespace(...)`](cogover-sdk-api-reference.md#project-state).

Các quy tắc này khớp quy tắc "lệnh ở đầu file" của [Giữ module nạp nhanh](keep-module-fast-to-load.md#4-quy-tắc-lệnh-ở-đầu-file): giá trị theo yêu cầu (thời điểm, ID, số ngẫu nhiên, ngày hôm nay) luôn tính trong handler hoặc hàm handler gọi.

## 6. Ngày giờ và múi giờ

Ngày giờ hoạt động như trước, với hai khác biệt nhỏ:

- `date.toString()` kết thúc bằng `GMT+0700` thay vì `GMT+0700 (ICT)`. Chuỗi mà code sẽ đọc lại dùng `toISOString()` hoặc `formatDate`.
- Trước năm 1976, runtime trước dùng độ lệch lịch sử của Việt Nam (ví dụ GMT+8 năm 1970); Runtime V2 luôn dùng GMT+7. `new Date(0).getHours()` trước là `8`, nay là `7`.

Giờ địa phương của các phương thức `Date` (`getHours()`, `getDate()`, ...) là GMT+7 trên cả hai runtime. Lấy giờ ở múi giờ khác bằng các hàm ở [Các múi giờ khác](#các-múi-giờ-khác) thay cho `Intl` hay `toLocaleString` với `timeZone`.

## 7. Vòng lặp, trigger chạy lâu và bộ nhớ

- Không còn giới hạn số câu lệnh. Vòng lặp không dừng bị dừng bởi giới hạn thời gian của lượt gọi, nên mất lâu hơn mới dừng và mã lỗi có thể khác: trigger `beforeChange` lỗi `TRIGGER_TIMEOUT` thay vì `TRIGGER_EXECUTION_FAILED`, Custom Module Action lỗi `TIMEOUT`.
- Trigger `beforeChange` chạy lâu làm chậm các lệnh ghi record khác của Workspace đang chờ nó.
- Giới hạn mọi vòng lặp theo dữ liệu nó đọc, dừng sớm khi chạm giới hạn thời gian hoặc số phần tử:

```typescript
for (let page = 0; page < 20 && cursor; page += 1) {
  // đọc và xử lý một trang
}
```

- Một số phương thức có sẵn cần nhiều bộ nhớ hơn trước với chuỗi rất lớn: `"ab".repeat(900_000).replace(/a/g, "c")` (chuỗi 1,8 triệu ký tự) vượt giới hạn bộ nhớ của một lượt gọi trên Runtime V2, điều không xảy ra trên runtime trước. Xử lý văn bản lớn theo từng đoạn khoảng 100.000 ký tự, hoặc tách thành từng dòng trước.

## 8. Lỗi và stack trace

Thông điệp mà engine JavaScript viết cho lỗi của chính nó và định dạng của `error.stack` khác trên Runtime V2. Thông điệp lỗi của project (`new Error("Order not found")`), tên lỗi, lớp lỗi và mã lỗi của SDK không đổi.

| Code | Runtime trước | Runtime V2 |
|---|---|---|
| `null.x` | `TypeError: Cannot read property 'x' of null` | `TypeError: cannot read property 'x' of null` |
| `({}).foo()` | `TypeError: (intermediate value).foo is not a function` | `TypeError: not a function` |
| `JSON.parse("{")` | `SyntaxError: Unexpected end of JSON input` | `SyntaxError: Expected property name or '}' in JSON at position 1 (line 1 column 2)` |
| dòng đầu của `new Error("boom").stack` | `Error: boom` | `    at <anonymous> (...)` |

Quy tắc: không phân tích `error.stack`, không so `error.message` với thông điệp của engine; kiểm tra loại lỗi:

```typescript
import { PermissionDeniedError, ValidationError } from "@cogover/sdk";

let payload: unknown;
try {
  payload = JSON.parse(text);
} catch (error) {
  // Trước: if (String(error.message).includes("Unexpected token")) ...
  if (error instanceof SyntaxError) throw new ValidationError("The body is not valid JSON");
  throw error;
}

try {
  await orders.records.update(orderId, { status: "approved" });
} catch (error) {
  // Trước: if (/permission/i.test(String(error.message))) ...
  if (error instanceof PermissionDeniedError) return { approved: false };
  throw error;
}
```

- `RUNTIME_V2_ERROR_TEXT` nêu chỗ đọc như văn bản (`split`, `includes`, biểu thức chính quy...) `stack` của lỗi đã bắt (trong `catch`, hàm xử lý `.catch(...)` hay `.then(..., onRejected)`) hoặc của lỗi tạo bằng `new Error(...)`, và chỗ so `message` của lỗi đã bắt với thông điệp engine như `is not a function` hay `Unexpected token`. Lỗi đi tới chỗ đọc qua biến khác, tham số hàm hay thuộc tính đối tượng thì không phát hiện được: tự tìm thêm `.stack` và thông điệp engine trong code.
- Ghi `error.stack` ra log bằng `console.error` vẫn được; chỉ đừng phân tích nội dung.

## 9. Đệ quy, `Atomics` và chuỗi

- Hàm tự gọi quá sâu ném `RangeError` trên Runtime V2, `try`/`catch` bắt được, và giới hạn sâu hơn trước nhiều; trên runtime trước cả lượt gọi kết thúc bằng lỗi vượt giới hạn tài nguyên mà code không bắt được. Không dựa vào hành vi nào: duyệt cấu trúc sâu (chuỗi cha con dài) bằng vòng lặp.
- `Atomics` không tồn tại trên Runtime V2 (`RUNTIME_V2_ATOMICS`); module chạy trên một luồng nên không cần nó. Code kiểm tra `typeof Atomics` (hoặc `typeof Intl`) trước khi dùng không bị báo; trên Runtime V2 nhánh dự phòng của nó là nhánh chạy, nên nhánh đó phải tự cho đúng kết quả.
- Chuỗi mà handler trả về, ghi log hoặc gửi cho dịch vụ SDK được chuyển sang UTF-8; ký tự surrogate đứng lẻ (nửa emoji, ví dụ sau khi cắt chuỗi bằng `slice` giữa emoji) thành `�` (U+FFFD).

## 10. Cảnh báo lúc publish

Cảnh báo nằm trong `loadProfile.warnings` của version ([Hồ sơ nạp](custom-backend-module-api-reference.md#hồ-sơ-nạp)); `cogover-dev publish` in mọi cảnh báo kèm những chỗ đầu tiên; từ Dev CLI `0.23.0`, dưới mỗi cảnh báo `RUNTIME_V2_*` CLI in các chỗ Workspace tìm thấy (tối đa 20, dạng `file:line construct`, kèm `via` cho lời gọi lúc module nạp), số chỗ còn lại và một dòng gợi ý đọc hướng dẫn tương thích Runtime V2; `--json` trả `loadProfile` với `count` và `findings` của từng cảnh báo khi Workspace gửi chúng. Năm cảnh báo `RUNTIME_V2_INTL`, `RUNTIME_V2_LOCALE_METHOD`, `RUNTIME_V2_TOP_LEVEL_ONCE`, `RUNTIME_V2_ATOMICS`, `RUNTIME_V2_ERROR_TEXT` đến từ việc đọc mã nguồn lúc publish, ở mọi Workspace, kể cả Workspace chưa dùng Runtime V2. Chúng chỉ là lời khuyên: báo những gì thấy trong file của project (không trong `@cogover/sdk`), có thể bỏ sót (giá trị đi qua biến khác) và không bao giờ làm publish thất bại. Mỗi cảnh báo có `count` (số chỗ tìm thấy), `findings` (tối đa 20 chỗ: `file`, `line`, `construct`, và `via` với `RUNTIME_V2_TOP_LEVEL_ONCE` nằm trong hàm), `message` nêu 8 chỗ đầu dạng `file:dòng cú pháp`.

| Mã | Ý nghĩa | Agent làm gì |
|---|---|---|
| `RUNTIME_V2_INIT_FAILED` | Không khởi tạo được module đầy đủ trên Runtime V2, runtime mà Workspace đang dùng: code top-level ném lỗi hoặc vượt giới hạn khi nạp; version vẫn chạy trên runtime trước | **Chặn bàn giao.** Đọc lỗi cuối `message`, sửa code lúc nạp (thường là `Intl` ở top-level), publish lại |
| `RUNTIME_V2_INTL` | Code dùng `Intl`; trên Runtime V2 ném `ReferenceError` khi chạy tới | Thay bằng hàm của SDK hoặc bản chép (mục 3, 4) |
| `RUNTIME_V2_LOCALE_METHOD` | Gọi `toLocaleString`, `toLocaleDateString`, `toLocaleTimeString` hoặc `localeCompare`; trên Runtime V2 bỏ qua locale và tùy chọn | Thay bằng hàm của SDK hoặc bản chép (mục 3, 4). Bộ phân tích không biết phương thức thuộc đối tượng nào: phương thức cùng tên do project viết cũng bị báo, kiểm từng chỗ |
| `RUNTIME_V2_TOP_LEVEL_ONCE` | Code lúc nạp đọc đồng hồ, gọi `Math.random()` hoặc ghi console | Chuyển vào handler (mục 5) |
| `RUNTIME_V2_ATOMICS` | Code dùng `Atomics` | Bỏ đi |
| `RUNTIME_V2_ERROR_TEXT` | Code đọc `error.stack` hoặc so `message` với thông điệp engine | Kiểm tra `instanceof`, `error.name`, lớp lỗi SDK hoặc mã lỗi (mục 8) |
| `RUNTIME_V2_ANALYSIS_INCOMPLETE` | Bước kiểm tra không kiểm hết project (file rất lớn, file không đọc được, hết thời gian); cảnh báo khác có thể thiếu chỗ hoặc vắng; `count` 0, `findings` rỗng | Tự rà toàn bộ code theo mục 12, hoặc tách file rất lớn rồi publish lại |

Mọi cảnh báo `RUNTIME_V2_*` là việc phải sửa trước khi bàn giao. Chỉ chấp nhận còn lại khi chỗ được nêu không phải hành vi bị ảnh hưởng (ví dụ `RUNTIME_V2_LOCALE_METHOD` trỏ tới phương thức `toLocaleString()` của chính class trong project, không gọi phương thức có sẵn), ghi `file:dòng` và lý do vào bàn giao. Không có cảnh báo không chứng minh code đúng: bộ phân tích có thể bỏ sót, nên vẫn rà theo mục 12.

## 11. Kiểm thử

`cogover-dev run` chạy code ở máy local bằng Node.js, vốn có `Intl` và định dạng theo locale: chạy local thông thường (không có `--runtime-v2`) và unit test thông thường **không** lộ ra các khác biệt này.

1. Chạy local bằng `--runtime-v2` (Dev CLI từ `0.23.0`), ví dụ `COGOVER_LOCAL_PORT=<PORT> cogover-dev run --profile <PROFILE> --allow-writes=false --runtime-v2 -- npm run dev`, rồi gọi các route có số, tiền, ngày giờ, danh sách sắp xếp. Process của ứng dụng khi đó trả lời như Runtime V2 ở các khác biệt đã nêu: không có `Intl`; `toLocaleString`, `toLocaleDateString`, `toLocaleTimeString`, `localeCompare`, `toLocaleUpperCase`, `toLocaleLowerCase` bỏ qua locale và tùy chọn (`(1234567.891).toLocaleString("vi-VN")` cho `1234567.891`, ngày dạng `MM/DD/YYYY, hh:mm:ss AM`, chuỗi so từng ký tự); giờ địa phương GMT+7 không giờ mùa hè hay độ lệch lịch sử (`TZ` của ứng dụng thành `Etc/GMT-7`), `Date.prototype.toString()` kết thúc bằng `GMT+0700` không có tên múi giờ. Chỉ process ứng dụng thay đổi; npm, tsx, nodemon giữ Node.js như cũ. Không tái hiện: nội dung thông điệp lỗi và `error.stack`, giới hạn bộ nhớ và thời gian, việc không có `Atomics` (vẫn có ở local; cảnh báo `RUNTIME_V2_ATOMICS` nêu mọi chỗ dùng), và việc top-level chỉ chạy một lần mỗi version: ứng dụng local nạp mỗi module một lần mỗi process nên giá trị top-level cũng chỉ tính một lần, nhưng khác trên Cogover, biến mà một request đổi vẫn còn đổi ở request sau. Không có `--runtime-v2` thì `run` chạy như trước. `--runtime-v2` không thay việc đọc cảnh báo lúc publish (bước 2) và gọi version trên Workspace (bước 5).
2. Publish rồi đọc cảnh báo: output `cogover-dev publish`, hoặc `loadProfile.warnings` của version (tối đa 20 chỗ mỗi cảnh báo trong `findings`).
3. Trong unit test (file ngoài `src/`), cho các chỗ dùng `Intl` trực tiếp lỗi như trên Runtime V2 bằng cách xoá nó trước khi import code cần test:

   ```typescript
   delete (globalThis as { Intl?: unknown }).Intl;
   const { formatTotal } = await import("../src/lib/report");
   ```

   Sau bước này Node.js vẫn định dạng `toLocaleString` theo locale, nên với các lời gọi đó dựa vào bước 1 hoặc cảnh báo lúc publish.
4. Test hàm định dạng và sắp xếp bằng chuỗi kết quả chính xác, như ví dụ ở mục 3 và 4: so nguyên chuỗi (`"1.234.567 ₫"`, `"29/05/2026 14:05"`, thứ tự `["An", "Ân", "Bình", "Dũng", "Đức"]`), không so bằng `toLocaleString` của Node.js hay biểu thức chính quy lỏng. Thêm ca biên: số âm, `-0`, làm tròn `2.5`, `1.005`, chuỗi/`null` truyền vào (`TypeError`), locale sai (`RangeError`). Múi giờ: so đúng chuỗi cho một zone không có giờ mùa hè (ví dụ `formatInTimeZone(Date.UTC(2026, 4, 29, 7, 5), "Asia/Kolkata", "dd/MM/yyyy HH:mm")` là `"29/05/2026 12:35"`) và một zone có giờ mùa hè, gồm giờ rơi vào gap hay overlap (ví dụ `fromZonedParts({ year: 2026, month: 3, day: 8, hour: 2, minute: 30 }, "America/New_York")` cho 03:30 EDT với `compatible`) theo cách xử lý đã chốt trong contract.
5. Khi Workspace đã chạy Runtime V2, gọi version mới bằng [preview chính xác một version](custom-backend-module-api-reference.md#preview-chính-xác-một-version) trước khi activate, rồi gọi production sau khi activate; đối chiếu chuỗi định dạng và thứ tự sắp xếp trong response với kỳ vọng.

## 12. Chuyển đổi project có sẵn

1. Tìm chỗ cần sửa: đọc cảnh báo `RUNTIME_V2_*` của version gần nhất (load profile của version đã publish, hoặc publish commit hiện tại theo bước 9 của skill: publish cần người dùng xác nhận, chưa cần activate), và tự rà vì cảnh báo có thể bỏ sót, ví dụ `grep -rnE "\bIntl\b|toLocale(Date|Time)?String|localeCompare|\bAtomics\b|\.stack\b" src/`, cùng mọi câu lệnh top-level gọi `Date.now()`, `new Date()`, `Date()`, `Math.random()`, `console`.
2. Import các hàm định dạng, sắp xếp từ `@cogover/sdk` (từ `0.19.0`) hoặc chép `format.ts`/`compare.ts` theo bảng ở mục 3; thay từng lời gọi `Intl`/`toLocale*`/`localeCompare`; chuyển đổi chuỗi, `null` trước khi gọi hàm định dạng.
3. Chuyển giá trị theo request (thời điểm, ID, ngẫu nhiên, ngày hôm nay) và `console` từ top-level vào handler; dữ liệu cần giữ giữa các request dùng `state.namespace(...)`.
4. Thay so khớp `error.message`/`error.stack` bằng `instanceof`, `error.name`, lớp lỗi SDK; bỏ `Atomics`; giới hạn vòng lặp; chia nhỏ xử lý văn bản lớn; đệ quy sâu đổi sang vòng lặp.
5. Unit test theo mục 11 với chuỗi kết quả chính xác; chạy typecheck, `npm test` và coverage; chạy luồng chính local bằng `cogover-dev run --runtime-v2` (Dev CLI từ `0.23.0`).
   Publish thất bại vì import hàm định dạng từ SDK (mục 3) thì chuyển sang bản chép rồi publish lại.
6. Publish lại (xác nhận theo bước 9 của skill); kết quả publish không còn cảnh báo `RUNTIME_V2_*`, hoặc mỗi cảnh báo còn lại có lý do theo mục 10; không có `RUNTIME_V2_INIT_FAILED`.
7. Activate theo xác nhận, chạy lại tiêu chí nghiệm thu của module (Review backend, E2E) trên version đó, gồm các ca có số, tiền, ngày giờ và danh sách sắp xếp.

## 13. Checklist trước khi publish và bàn giao

- [ ] Kết quả publish không còn cảnh báo mã bắt đầu bằng `RUNTIME_V2_`, hoặc từng chỗ còn lại đã được kiểm và ghi lý do; không có `RUNTIME_V2_INIT_FAILED`.
- [ ] Số, tiền và ngày giờ định dạng bằng hàm của `@cogover/sdk` (từ `0.19.0`) hoặc bản chép `format.ts`, không bằng `Intl` hay `toLocale*`.
- [ ] Ngày giờ theo múi giờ khác GMT+7 dùng hàm múi giờ của `@cogover/sdk` (từ `0.20.0`) với tên zone ghi rõ, không dùng `Intl.DateTimeFormat` hay `toLocaleString({ timeZone })`.
- [ ] Danh sách hiển thị cho người dùng sắp xếp bằng `compareVietnamese` hoặc hàm so sánh của project, không bằng `localeCompare`.
- [ ] Không tính giá trị phụ thuộc thời gian hoặc ngẫu nhiên, không `console` ở top-level của file.
- [ ] Không có code đọc `error.stack` hoặc so khớp thông điệp lỗi của engine.
- [ ] Mọi vòng lặp có giới hạn; văn bản lớn xử lý theo từng phần; không dựa vào độ sâu đệ quy.
- [ ] Luồng có định dạng, sắp xếp đã chạy local bằng `cogover-dev run --runtime-v2` (Dev CLI từ `0.23.0`).
- [ ] Unit test của hàm định dạng, sắp xếp so đúng chuỗi kết quả, kể cả dấu cách không ngắt dòng trước `₫`.
- [ ] Bàn giao nêu: kết quả publish không có cảnh báo `RUNTIME_V2_*` (hoặc danh sách còn lại kèm lý do); hàm định dạng, sắp xếp import từ SDK hay dùng bản chép, và lý do khi dùng bản chép.
