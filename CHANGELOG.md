# Changelog

## 4.43.3 - 2027-01-01

Bổ sung các trường phải gửi lại khi cập nhật để không mất cấu hình, quy tắc tra ID trước khi chia sẻ, và sửa mẫu, tham số chưa đúng.

- `process-creator` 1.7.5:
  - `samples/sample_respond_to_webhook.json`, `samples/sample_sequence_flow_todo.json`, `samples/Webhook_triggered_flow.json`: sửa phần quyền; không cấp cho ai là `[]`, không gửi `owner`.
  - `api-process-builder.md`, `SKILL.md`: loại đối tượng và `option` của quyền, tra ID trước khi chia sẻ; báo kết quả nêu rõ đã bật hay chưa, ai chạy được, quyền của người tạo, nhánh đã thử.
  - `api-process-builder.md`, `api-process-lifecycle.md`, `nodes/webhook-triggered-flow.md`, `nodes/record-triggered-flow.md`: giữ nguyên loại trigger khi sửa; cách sửa webhook đang có xác thực; `conditions` đi kèm `applyConditionsForRecords: true`.
- `object-button` 1.0.5:
  - `references/api-object-buttons.md`, `SKILL.md`: `isBackground`, `confirmBeforeRun`, `confirmTitle`, `confirmMessage`; `popupDisplayType: 5`; gửi lại `autofill`, `autofillFields` ở mọi lần cập nhật; đổi ví dụ header của Call API.
- `object-layout` 1.2.3:
  - `SKILL.md`, `references/layout-update-payload.md`, `references/record-button-placement.md`: nguyên nhân của `42201`; chỉ đổi script hoặc button thì gửi `accessControls` và toàn bộ `pageSettings`, không gửi `content`; quy tắc chia sẻ.
  - `references/layout-json-structure.md`: giá trị của `status`, `type`, `updateRecordMode`, `option: 3`.
- `object-transition-rule` 1.1.1:
  - `references/api-contract.md`: `recordFilter` dùng `type: 6`; cách gửi `shouldFilterRecord`, `recordFilter` khi sửa.
  - `SKILL.md`: flow do skill tự thiết kế phải được người dùng xem và đồng ý trước khi bật.
- `object-filter` 1.1.1:
  - `references/api-filters.md`, `SKILL.md`: giá trị của `type`; quy tắc chia sẻ.
- `object-info` 1.1.2:
  - `references/api-object-fields.md`: các khoá phải gửi lại cho từng option khi cập nhật; `multiple_limit` của field số nhiều giá trị; đọc lại sau khi tắt field.
- `object-path-component` 1.0.3:
  - `SKILL.md`, `references/api-contract.md`: các khoá bắt buộc của mỗi stage khi thay `stages`; giữ `stageDisplayMode`.
- `object-history-tracking` 1.0.3:
  - `SKILL.md`: bật lần đầu tạo Object lịch sử không xoá được qua API, phải nói trước với người dùng.
- `report-builder` 1.2.3:
  - `SKILL.md`, `references/api-contract.md`: trường phải gửi đủ ở service `207`, `209`, `231`; nghĩa `status` của report field; quyền `EXPORT` và quy tắc chia sẻ.
  - `scripts/report_api.py`: cảnh báo khi service `207` thiếu `setting`.
- `dashboard-builder` 1.2.1:
  - `SKILL.md`, `references/api-contract.md`: số dòng mỗi trang là `limit`, mặc định `20`, tối đa `100`.
- `user-permission` 1.2.2:
  - `references/api-personnels.md`, `references/api-departments.md`, `references/api-positions.md`, `references/api-roles.md`: trường phải gửi lại khi sửa quan hệ, phòng ban, vị trí, vai trò; tắt phòng ban ảnh hưởng phòng ban con.
  - `references/api-object-security-rules.md`: không gửi `personnelFilters`, `scopes` rỗng khi sửa; đọc theo từng Object với `withDetails: true`.
- `agent-builder` 1.7.1:
  - `SKILL.md`, `references/config-api.md`: luôn gửi `runAsPersonnelId` đang có khi cập nhật Agent; tra ID trước khi chia sẻ.
- `realtime-agent-assist` 1.0.1:
  - `references/setup.md`: luôn gửi `runAsPersonnelId` đang có khi cập nhật Agent.

## 4.43.2 - 2027-01-01

Sửa hướng dẫn khiến nút cập nhật bản ghi hiện tại bấm được nhưng không đổi dữ liệu; bổ sung quyền với lượt chạy cho người tạo process.

- `object-button` 1.0.4:
  - `references/api-object-buttons.md`: khoá `autofill` phải khớp đích của nút: `source` cho bản ghi hiện tại (`actionType: 12` với `$currentRecord`, `19`), `targetUpdate` cho bản ghi khác, `targetCreate` cho bản ghi được tạo; thêm mẫu cập nhật bản ghi hiện tại; sửa ví dụ `source`, nghĩa của `overwriteType` và `objectTypeSlug`.
  - `SKILL.md`: chọn khoá `autofill` theo đích; bấm thử và đọc lại bản ghi trước khi báo hoàn tất.
- `process-creator` 1.7.4:
  - `SKILL.md`, `api-process-builder.md`: người tạo process không tự có quyền với lượt chạy; mẫu cấp `CANCEL_INSTANCE`, `DELETE_INSTANCE` cho người tạo, kèm lưu ý quyền này áp cho lượt chạy của mọi người và phải hỏi trước khi process có dữ liệu nhạy cảm; thêm hai quyền này vào `starterPermission`.

## 4.43.1 - 2027-01-01

Sửa ví dụ và tham số API không khớp hành vi thực tế; thay số điện thoại và ID process trong mẫu bằng giá trị tổng hợp.

- `user-permission` 1.2.1:
  - `references/api-object-security-rules.md`: ví dụ tạo rule `type: 1` có `filter`, là trường bắt buộc.
  - `references/api-users.md`, `references/api-personnels.md`: phân trang bằng `search_after`; `page` không có tác dụng.
- `object-path-component` 1.0.2:
  - `SKILL.md`, `references/api-contract.md`: bỏ `POST /api/v1/objects/multiple/get` vì endpoint không tồn tại; thiếu option thì đọc `POST /bapi/v1/objects/list` với `includeOptions: true`.
- `process-creator` 1.7.3:
  - `api-process-builder.md`: `PUT /bapi/v1/processes/{id}` cần `id` và `type` trong body, body thay toàn bộ cấu hình của version; `processes/list` bắt buộc `page`, `limit`, lọc bằng `name` hoặc `slug`, không có `keywords`.
  - `SKILL.md`: cách tìm process theo `slug` hoặc `name`.
  - `nodes/create-record-task.md`, `samples/sample_process_user_task_create_record.json`, `samples/sample_process_text_template.json`, `samples/sample_process_send_notification.json`: số điện thoại và ID process tổng hợp.
- `report-builder` 1.2.2:
  - `references/api-contract.md`: service `226` ghi `status` về `1` và service `213` ghi `status` về `0` khi body thiếu `status`.
- `object-layout` 1.2.2:
  - `SKILL.md`: layout mới tạo xếp cuối nên chưa hiện khi Object đã có layout khác (trước đây ghi là thành mặc định); thêm mục "Để người dùng thấy bố cục mới": cách màn hình chọn layout, sửa layout đang dùng hoặc nhờ người dùng kéo layout mới lên đầu danh sách.
- `object-info` 1.1.1:
  - `SKILL.md`, `references/api-object-fields.md`: `format` bắt buộc với field số, ý nghĩa `format.type` và bảy mã `format.format` (`7` là theo Workspace); `decimal`, `currency`, `percent` phải gửi cả `value_limit.min` và `value_limit.max`.
  - `SKILL.md`: checklist Object mới nhắc layout vừa tạo chưa hiện.
- `cogover-customer-portal` 1.0.1:
  - `SKILL.md`, `references/portal-objects.md`, `references/recipes.md`, `references/troubleshooting.md`: sửa lý do phải tạo layout cổng với `isShowInPicker: 0` (layout mới xếp cuối, không tự thành mặc định); cách làm không đổi.

## 4.43.0 - 2026-12-03

Custom Backend Module: ngày giờ theo mọi múi giờ IANA không cần `Intl` bằng hàm múi giờ của `@cogover/sdk` 0.20.0.

- `cogover-custom-module` 1.29.0:
  - `references/runtime-v2-compatibility.md`: mục "Các múi giờ khác" (`formatInTimeZone`, `timeZoneOffsetMinutes`, `toZonedParts`, `fromZonedParts` với `disambiguation`, `resolveZonedParts`, `isSupportedTimeZone`, `supportedTimeZones`, `TIME_ZONE_DATA_VERSION`), bảng thay `toLocaleString({ timeZone })`/`Intl.DateTimeFormat`/`formatToParts`/`Intl.supportedValuesOf`, gap/overlap, tên zone bị bỏ; điều kiện publish với SDK 0.20.0 và lỗi biên dịch khi Workspace chưa hỗ trợ; dự phòng chỉ còn độ lệch cố định qua `formatDate`; test zone có và không có giờ mùa hè; checklist.
  - `SKILL.md`: dòng capability ngày giờ theo múi giờ khác GMT+7, contract ghi tên zone và cách xử lý gap/overlap, quy tắc bước 8, test, mốc phiên bản SDK 0.20.0, sample `28-formatting/time-zones.ts`, ghi chú snapshot.
  - `references/cogover-sdk-usage-guide.md`, `references/cogover-sdk-api-reference.md`: đoạn múi giờ và mục Múi giờ theo SDK 0.20.0.

## 4.42.0 - 2026-12-02

Custom Backend Module: hàm định dạng và sắp xếp import từ `@cogover/sdk` 0.19.0, chạy local như Runtime V2 bằng `cogover-dev run --runtime-v2` (Dev CLI 0.23.0).

- `cogover-custom-module` 1.28.0:
  - `references/runtime-v2-compatibility.md`: mục "Import từ SDK hay chép file": import `formatNumber`, `formatVnd`, `formatUsd`, `formatDate`, `VIETNAM_OFFSET_MINUTES`, `NumberLocale`, `compareVietnamese`, `sortVietnamese` từ `@cogover/sdk` khi project dùng SDK từ 0.19.0; bản chép `src/lib/format.ts`/`compare.ts` (giữ nguyên văn) cho project giữ SDK cũ hoặc khi publish thất bại vì Workspace chưa hỗ trợ SDK 0.19.0 (`PUBLISH_BUILD_FAILED` kèm `TYPESCRIPT_COMPILE_FAILED` nêu tên hàm), kèm cách chuyển và báo người dùng; kiểm thử bằng `cogover-dev run --runtime-v2` (khác biệt được tái hiện và không được tái hiện); CLI 0.23.0 in `count` và tối đa 20 chỗ của mỗi cảnh báo `RUNTIME_V2_*`; các bước chuyển đổi và checklist cập nhật.
  - `SKILL.md`: dòng tài liệu, dòng capability định dạng/sắp xếp, mô tả, mốc phiên bản SDK 0.19.0 và Dev CLI 0.23.0, sample `28-formatting`, quy tắc bước 8 chọn import hay bản chép và xử lý lỗi biên dịch, chạy local bằng `--runtime-v2`, ghi chú snapshot.
  - `references/cogover-sdk-usage-guide.md`: mục Định dạng số, tiền và ngày giờ; các câu Runtime V2 ở mục Giữ module nạp nhanh khớp tài liệu SDK 0.19.0 đã phát hành.
  - `references/cogover-sdk-api-reference.md`: mục Định dạng và sắp xếp (SDK 0.19.0).
  - `references/cli-session-and-delivery.md`: `run --runtime-v2`, cách CLI 0.23.0 in cảnh báo `RUNTIME_V2_*` (`count`, `findings` trong `--json`), mốc phiên bản CLI.
  - `references/keep-module-fast-to-load.md`, `references/backend-review-and-testing.md`: hàm định dạng của SDK hoặc bản chép; `run --runtime-v2` không tái hiện mọi khác biệt.

## 4.41.0 - 2026-12-02

Custom Backend Module viết để chạy đúng trên Runtime V2: hàm định dạng và sắp xếp không dùng `Intl`, giá trị theo request tính trong handler, đọc và xử lý cảnh báo `RUNTIME_V2_*` lúc publish.

- `cogover-custom-module` 1.27.0:
  - `references/runtime-v2-compatibility.md` (mới): những gì không đổi; bảng khác biệt (không `Intl`, `toLocaleString`/`toLocaleDateString`/`toLocaleTimeString`/`localeCompare` bỏ qua locale và tùy chọn, code top-level chạy một lần, thông điệp lỗi engine và `error.stack` khác, không `Atomics`, không giới hạn số câu lệnh, bộ nhớ với chuỗi rất lớn, đệ quy sâu ném `RangeError`) kèm giá trị trước/sau; `src/lib/format.ts` (`formatNumber`, `formatVnd`, `formatUsd`, `formatDate`) và `src/lib/compare.ts` (`compareVietnamese`, `sortVietnamese`) chép nguyên văn cùng hành vi và giới hạn (`TypeError`/`RangeError`, `-0`, `\u00a0` trước `₫`, ngày trước 1976); bảng cảnh báo `RUNTIME_V2_*` và việc agent làm; kiểm thử (chạy local bằng Node.js không lộ khác biệt, xoá `Intl` trong unit test, so đúng chuỗi kết quả, preview đúng version); các bước chuyển đổi project có sẵn; checklist trước khi publish và bàn giao.
  - `SKILL.md`: mô tả; dòng tài liệu cho mọi việc viết, review, publish code backend; dòng capability định dạng/sắp xếp và lưu ý Runtime V2 ở dòng tổ chức file và dòng ngân sách; bước 1 mục 5 ghi chuỗi kỳ vọng và hàm định dạng/sắp xếp trong contract; bước 8 quy tắc code Runtime V2, test chuỗi kết quả và điều kiện kết thúc; bước 9 xử lý cảnh báo `RUNTIME_V2_*` (`RUNTIME_V2_INIT_FAILED` là blocker) và kiểm chuỗi kết quả trên Workspace; bước 10 bàn giao kết quả cảnh báo; ghi chú snapshot.
  - `references/custom-backend-module-api-reference.md`: mục Hồ sơ nạp (trên Runtime V2 module nạp một lần khi version được chuẩn bị), `count`/`findings` của `warnings[]`, bảy mã `RUNTIME_V2_*` và đoạn về năm cảnh báo phân tích mã nguồn; `SCRIPT_ERROR` của Custom Module Action: Runtime V2 không giới hạn số câu lệnh, vòng lặp chạy tới `TIMEOUT`, đệ quy sâu ném `RangeError`.
  - `references/cogover-sdk-usage-guide.md`, `references/cogover-sdk-api-reference.md`: sửa câu "mỗi lượt gọi nạp code module", bỏ `new Intl.Collator()` khỏi danh sách được làm lúc nạp, `Intl` trong danh sách không dùng lúc nạp, giới hạn số câu lệnh của `RESOURCE_LIMIT_EXCEEDED` chỉ còn trên runtime trước.
  - `references/keep-module-fast-to-load.md`: thời gian nạp mỗi lần thực thi là của runtime trước, trên Runtime V2 module nạp một lần; tổ chức file, Load profile và `entryPointParts` giữ nguyên; bỏ `new Intl.Collator()` khỏi danh sách được làm, thêm `Intl` vào danh sách không làm và checklist; `RUNTIME_V2_TOP_LEVEL_ONCE` cho `Date.now()`/`Math.random()`/`console` lúc nạp; dòng `RUNTIME_V2_*` trong bảng cảnh báo.
  - `references/backend-review-and-testing.md`, `references/security-review.md`, `references/performance-testing.md`: điểm review Runtime V2 (locale, top-level, thông điệp lỗi, vòng lặp), giá trị ngẫu nhiên dùng cho bảo mật và trạng thái chống lặp không đặt ở top-level, quyết định quyền không dựa vào nội dung lỗi; đo vòng lặp nặng CPU và chuỗi lớn, `TRIGGER_TIMEOUT` là `FAIL`.

## 4.40.0 - 2026-12-02

Skill mới `realtime-agent-assist`: thiết lập và dùng AI Assist (AI Agent gợi ý realtime cho tư vấn viên trong cuộc gọi).

- `realtime-agent-assist` 1.0.0:
  - `SKILL.md`: phạm vi, điều kiện (project được bật AI Assist, quyền), quy trình tạo AI Agent gợi ý, bật trên hotline/hàng đợi, hướng dẫn TVV, kiểm thử, bàn giao.
  - `references/setup.md`: cách hoạt động, quyền và dữ liệu (chạy bằng quyền TVV, thao tác cần duyệt bị từ chối, tra cứu theo số gọi đến), trường Agent khuyến nghị, model nhận dạng giọng nói và ngôn ngữ (`sttModelId`, `sttLanguage`, List model `REALTIME_STT`), bảng ưu tiên hàng đợi On/Off/Follow hotline so với hotline.
  - `references/agent-prompt.md`: nguyên tắc và mẫu System Prompt cho gợi ý/Hỏi AI/tóm tắt, mã kết quả cố định của tóm tắt, cách tổ chức tài liệu và Tool chỉ đọc, ca chat thử.
  - `references/agent-usage.md`: hướng dẫn TVV: cột Cuộc gọi, softphone thu nhỏ và thanh nút, trạng thái, gợi ý (ghim, gợi ý ngay, phản hồi), Hỏi AI, che OTP/thẻ/CCCD, tóm tắt sau cuộc gọi và ghi vào phiếu.
  - `references/testing.md`: kịch bản gọi thử, ca bổ sung (giữ máy, F5, hàng đợi tắt AI, chuyển máy, chèn chỉ thị), tiêu chí đánh giá, bảng xử lý sự cố.

## 4.39.0 - 2026-11-30

Callbot: nối output tool này làm input tool khác (tìm contact theo số người gọi rồi tìm ticket theo contact, http/AI Agent) trong phạm vi dữ liệu của chính người gọi.

- `callbot-builder` 1.3.0:
  - `references/tools.md`: mục mới "Nối tool (output → input)":
    - khoá `outputs`, `inputs` (`from`, `pick` `all`/`first`/`llm` với `_ref`, `allowExternal`), `scopeFrom`, `promoteToOwn` + `promoteAck`, http `readOnly`;
    - quy tắc phạm vi: chỉ id bản ghi của chính người gọi làm phạm vi được, field lookup chỉ `get`/ghi lookup trừ khi `promoteToOwn`;
    - lỗi khi lưu: chu trình, nguồn không tồn tại, map trùng field, xoá/đổi tên tool nguồn;
    - hành vi lúc chạy: tự chạy tool nguồn ≤ 2 cấp, `need_tool`, `caller_unidentified` khi > 5 hồ sơ trùng số, ghi lookup bằng id do service điền, đọc lại giá trị nối, mô phỏng chạy cả chuỗi.
    - Cập nhật: `search`/`count` cần `callerScopeField` hoặc `scopeFrom`; không có số người gọi thì trả "không tìm thấy" (trước là `adapter_400`); `get` không nhận id do `create` trả về; http `readOnly` không tính vào giới hạn lệnh ghi; tool nguồn tự chạy tính vào `maxToolCalls`.
    - Sửa: số người gọi được chuẩn hoá về dạng quốc tế có `+` trước khi lọc (bỏ ví dụ cũ "số `+91` không khớp"); mọi tham số khai báo của tool kiểu cũ đều bắt buộc với model; `size` chỉ giới hạn dòng model thấy, nối tool dùng tới 5 dòng.
  - `references/testing.md`: mô phỏng chạy chuỗi nối tool; ca kiểm thử nối tool và khách tự khai là người khác; mô phỏng không có số người gọi trả "không tìm thấy".
  - `references/rpc-api.md`: thông báo lỗi `callerScopeField (or scopeFrom) is required`, `tool chaining: ...`.
  - `assets/tool-chaining.spec.example.json` (mới): liên hệ theo số → yêu cầu hỗ trợ theo liên hệ → chi tiết yêu cầu khách chọn (`pick: llm`).
  - `scripts/callbot_api.py`: `apply` tạo/cập nhật tool nguồn trước tool dùng output (báo chu trình), so khoá nối tool theo dạng service lưu (`pick`/`allowExternal` mặc định) để chạy lại không cập nhật thừa, `--prune` xoá tool dùng output trước tool nguồn; trước khi ghi, mô phỏng từng lần lưu/xoá theo đúng thứ tự `apply` sẽ làm, bắt đầu từ cấu hình đang có trên service, và dừng nếu một bước làm input nối trỏ tới tool/output không tồn tại (như service từ chối khi lưu; đổi tên/bỏ output đang dùng phải làm hai lượt); `cogover_agent` thiếu `waitSeconds` không còn bị báo cập nhật thừa.
  - `SKILL.md`: mô tả, phạm vi đọc, mục Nối tool, http `readOnly`, guardrail (phạm vi theo bản ghi người gọi, `allowExternal`), thứ tự `apply`, bàn giao.

## 4.38.1 - 2026-11-27

Layout Rule Script: chặn gán object vào ô lookup qua `.value` (làm crash cả form).

- `layout-scripting` 1.1.1:
  - `references/api-cheatsheet.md`: bảng so sánh lookup giữa `.value` (§7, chỉ `string`/`string[]`) và `rl.setData()` (§7B, nhận object); không suy từ §7B sang §7, không suy từ helper đọc giá trị có xử lý object, không gán kèm tên record. Mục "Sai shape" đổi từ "render blank" thành "blank hoặc CRASH cả form": lookup gán object làm `RecordMultipleSelect` ném `startsWith is not a function`, form bị unmount (trong khung chat omni trông như trang tự reload); thêm ví dụ sai/đúng cho lookup single, lookup multiple và record từ `filterRecords`.
  - `SKILL.md`: Bước 1 và checklist Bước 7 mục 5 nêu rõ lookup multiple là `string[]`, cách grep phát hiện gán object và hậu quả crash.

## 4.38.0 - 2026-11-22

Cảnh báo kích thước lúc publish của Custom Backend Module (`PART_SIZE_HIGH`, `BUNDLE_SIZE_HIGH`) và hướng dẫn giữ phần, module đầy đủ dưới ngưỡng.

- `cogover-custom-module` 1.26.0:
  - `references/keep-module-fast-to-load.md`: vì sao kích thước quan trọng (phần hay module đầy đủ lớn được gọi dày có thể làm môi trường chạy của Workspace khởi động lại, lượt kế tiếp nạp nguội); mục 3.5 mới: ngưỡng 400 KB cho phần và 500 KB cho module đầy đủ (KB thập phân, CLI in KiB), field `partSizeThresholdBytes`/`bundleSizeThresholdBytes`, khi nào `BUNDLE_SIZE_HIGH` không báo, cộng dồn khi nhiều phần cỡ vừa cùng nóng, bố cục file (không gom điểm vào thành file registry, chia router con), dữ liệu dạng object/mảng literal tốn như code còn chuỗi và thân hàm lớn tốn ít hơn (nêu như sự thật, không khuyên đổi dữ liệu sang chuỗi), file tiện ích lớn tách theo chủ đề, cách đọc kích thước phần, checklist; bảng quyết định thêm `BUNDLE_SIZE_HIGH`; ví dụ Load profile, bảng mã cảnh báo, giới hạn kích thước và điểm bàn giao.
  - `references/custom-backend-module-api-reference.md`: field `partSizeThresholdBytes`, `bundleSizeThresholdBytes`, mã `PART_SIZE_HIGH`, `BUNDLE_SIZE_HIGH` và ví dụ.
  - `references/performance-testing.md`: đọc hai cảnh báo mới; dấu hiệu khởi động lại khi đo tải phần hay module đầy đủ lớn.
  - `SKILL.md`: bảng tài liệu, bảng chọn capability, quy tắc tổ chức file ở bước 8, đọc cảnh báo ở bước 9, bàn giao; ghi chú snapshot.

## 4.37.0 - 2026-11-22

Skill mới thiết lập Cogover Customer Portal (cổng khách hàng) từ yêu cầu nghiệp vụ tới kiểm chứng, dựa trên API quản trị đã gọi thật.

- `cogover-customer-portal` 1.0.0 (mới):
  - `SKILL.md`: Customer Portal là gì, tác nhân, quy trình khảo sát → hỏi lại (bảng câu hỏi phải hỏi và mặc định tự quyết) → điều kiện tiên quyết → đường vào trên giao diện → cấu hình theo thứ tự → xuất bản → cấp quyền → vận hành → kiểm chứng → bàn giao; nguyên tắc lưu nháp/xuất bản, ghi đè theo khối, giới hạn phiên `auth-token`.
  - `references/admin-api.md`: endpoint `/api/v1/workspace/customer-portal/...` (cấu hình, logo, xuất bản, tắt cổng, Object, người dùng cổng, trao đổi, duyệt đơn, duyệt đăng ký, nhật ký, tên miền), request/response và mã lỗi thật; danh sách hộp thư `/api/v1/workspaceEmail`.
  - `references/settings-and-features.md`: bảng điều kiện tiên quyết theo tính năng; thương hiệu, thư mời, thông báo email, công nợ, đặt hàng và bảng giá riêng, việc cần làm (`portal_task`, tạo bằng bản ghi hoặc Process), xác nhận số dư, nhóm, tự đăng ký, tra cứu, chat + AI Agent (Trang Live Chat, router, bẫy cập nhật agent thiếu danh tính), gợi ý bài viết, tên miền riêng.
  - `references/portal-objects.md`: preset (đọc slug trạng thái bằng `$object-info`), schema cấu hình Object, tổ hợp `enabled`/`published`/`publishedVersion` và cách bật lại, khoá của bản đã xuất bản khác bản nháp; quy trình an toàn tạo layout dành cho khách (`isShowInPicker: 0` để không thành layout Xem mặc định của nhân viên, `accessControls.items` là ID chuỗi, đọc lại `list`/`view`, khôi phục khi danh sách layout lỗi); đánh giá field khách đang thấy khi khảo sát cổng đang chạy; related list, bộ lọc, khách tạo bản ghi kèm tệp, phạm vi thành viên theo `contactField` từng preset, trao đổi, mẫu PDF, hành động có mã xác nhận (`reasonField` bắt buộc khi cần lý do, phải có trên layout).
  - `references/customer-access-and-operations.md`: cấp quyền cho Liên hệ, tìm `linkId`/`userId` bằng `users?q=`, vòng đời liên kết (hiệu lực ngay), vai trò phía khách (một Tài khoản có nhiều `ADMIN`; đặt mới là thêm), nhiều Tài khoản, nhật ký (mặc định, `cursor`, giới hạn 93 ngày, sự kiện ẩn danh), nhân viên trả lời/duyệt đơn/duyệt đăng ký, nhật ký, phân quyền nhân viên (`customer_portal_setting`, `customer_portal_user` qua `/bapi/v1/roles`), mục menu Cài đặt.
  - `references/troubleshooting.md`: checklist kiểm chứng, kịch bản để người dùng tự thử trên `/portal` (gồm cô lập hai Tài khoản), mã issue/cảnh báo xuất bản, bảng sự cố.
  - `references/recipes.md`: ba công thức (cổng hỗ trợ tối thiểu; hoá đơn + công nợ + báo giá; đặt hàng B2B) và mẫu báo cáo bàn giao.
  - `scripts/customer_portal_api.py`: đổi API Key thành phiên, kiểm Workspace, lệnh `status`, `get`, `mailboxes`, `settings`, `object-update`, `publish`, `unpublish`, `logo`, `grant`, `call`, `batch` (một phiên cho cả chuỗi, `"lockVersion": "current"`, tham chiếu `{{steps.N.<đường dẫn>}}`, `--out` ghi kết quả JSON); chặn ghi khi thiếu `--apply` (đặt trước hoặc sau lệnh con), không in bí mật, chờ và thử lại khi `auth-token` bị giới hạn ngắn.
- `cogover-overview` 1.3.0: thêm `$cogover-customer-portal` vào bản đồ điều phối skill.
- `object-layout` 1.2.1: `accessControls[].items` khi ghi là mảng ID dạng chuỗi, response `view` trả dạng object (option 1 là `[{"id": "all", ...}]`); gửi lại dạng object với `option: 2` bị 400 `r: 43201` (nhân sự) hoặc làm `list`/`view` layout của Object trả `Internal Server Error` (role), cách khôi phục; layout mới nhất thành layout mặc định (kể cả với Super Admin khi quyền giao cho người khác), `isShowInPicker: 0` để ẩn khỏi bộ chọn và không làm mặc định; mẫu `jq` dựng `accessControls` cho `PUT`.
- README, plugin: 26 skill.

## 4.36.1 - 2026-11-20

Giới hạn bundle JavaScript sau biên dịch của Custom Backend Module nâng từ 4 MiB lên 6 MiB, bằng giới hạn tổng source.

- `cogover-custom-module` 1.25.1:
  - `references/custom-backend-module-api-reference.md`: bảng giới hạn kích thước, ví dụ `Compiled JavaScript exceeds the 6 MiB limit`, bundle chứa cả `@cogover/sdk` nên source sát 6 MiB vẫn có thể vượt giới hạn bundle.
  - `references/keep-module-fast-to-load.md`: mục Giới hạn kích thước theo giới hạn mới; 6 MiB là trần publish, không phải mức nên nhắm tới (bundle lớn nạp lâu, bundle nhiều code cỡ vài MB có thể bị từ chối ở bước kiểm bundle lúc publish); khuyến nghị tổ chức theo điểm vào, tách dữ liệu lớn, theo dõi `LOAD_TIME_HIGH`.
  - `SKILL.md`: ghi chú snapshot.

## 4.36.0 - 2026-11-20

Custom Backend Module nạp nhanh hơn nhờ phần theo điểm vào: tổ chức file theo điểm vào, router con, khai báo `entryPointParts` và đọc Load profile sau publish.

- `cogover-custom-module` 1.25.0:
  - `references/keep-module-fast-to-load.md` (mới): vì sao module lớn nạp chậm và phần theo điểm vào; điều kiện phiên bản (`@cogover/sdk` từ `0.18.0`, Dev CLI từ `0.22.0`, Workspace hỗ trợ) và cách kiểm trước khi dùng; bố cục `src/` gợi ý, ví dụ trước/sau cho trigger/job/action và cho ba route trong router con, cách viết khi chưa đủ điều kiện; thủ tục kiểm Workspace hỗ trợ (Workspace build bằng SDK của chính Runtime, version cũ luôn `loadProfile: null`, kiểm bằng lần publish theo cách cũ); quy tắc "lệnh ở đầu file" kèm ví dụ sai/đúng (cấu hình thư viện, registry, quy tắc quyền, polyfill, dữ liệu JSON) và checklist rà soát; khai báo `entryPointParts` (`true`/`false`/không khai báo, trách nhiệm của tác giả) với bảng quyết định theo Load profile (`LOAD_TIME_HIGH` hoặc lợi ích ước tính từ 200 ms, hoặc người dùng yêu cầu tường minh; module nhỏ không có lợi), giữ khai báo trong `cogover.example.json`; `REQUIRED_MODULES` an toàn về hành vi (file được đưa vào mọi phần), rủi ro nằm ở vi phạm không được phát hiện; kiểm Workspace hỗ trợ bằng sự có mặt của field `loadProfile`; đọc Load profile, bảng dòng `Runs on:` và bảng mã lý do/cảnh báo → cách xử lý; giới hạn kích thước; kiểm thử và bàn giao.
  - `references/cogover-sdk-usage-guide.md`, `references/cogover-sdk-api-reference.md`: `router.route(prefix, router)` (SDK `0.18.0`), mục Tổ chức route theo nhóm và Giữ module nạp nhanh.
  - `references/custom-backend-module-api-reference.md`: tham số publish `entryPointParts`, `loadProfile` trong chi tiết version (mục Hồ sơ nạp: field, `entryPointParts.requested`/`effective`/`effectiveFor`, `requiredModules`, bảng `reason` và mã cảnh báo), giới hạn tổng source 6 MiB (bundle vẫn 4 MiB).
  - `references/cli-session-and-delivery.md`: `"entryPointParts"` trong `cogover.json`, `cogover-dev publish --parts`/`--no-parts`, Load profile sau publish, bố cục `src/` gợi ý.
  - `references/get-started-background-jobs.md`: job định nghĩa trong `src/jobs/hello-job.ts`, `src/main.ts` chỉ gom lại. `references/get-started-custom-backend-module.md`, `references/get-started-record-trigger.md`, `references/write-records-efficiently.md`: ghi chú bố cục file và Load profile.
  - `references/backend-review-and-testing.md`, `references/security-review.md`, `references/performance-testing.md`: rà bố cục và quy tắc code chạy lúc nạp khi khai báo `entryPointParts: true` (đặc biệt kiểm tra quyền), kiểm thử lại trên version khai báo, đo thời gian nạp bằng Load profile và lượt gọi đầu sau activate.
  - `SKILL.md`: mô tả, dòng mới trong bảng tài liệu theo nhánh và bảng chọn capability; bố cục file ở bước 1, 7 và 8; quyết định khai báo và đọc Load profile ở bước 9; bàn giao; `timeoutMs` của trigger before-change ghi đúng 100–3.000 ms (mặc định 2.000), tổng 8 giây cho một thao tác ghi.

## 4.35.0 - 2026-11-16

Cập nhật `callbot-builder` theo các tính năng mới của Callbot (stringeex-callbot master): hồ sơ ghi v2, chặn sửa hồ sơ khách, múi giờ theo callbot, action RPC mới, và thêm 3 mẫu tiếng Việt đã kiểm chứng. Nối tiếp 4.34.0 (`callbot-builder` 1.1.0, signing key).

- `callbot-builder` 1.2.0:
  - `references/tools.md`: hồ sơ ghi v2 (`config.v: 2`): nguồn `bot`/`fixed`/`server`/`choice`, khoá server (`caller.*`, `call.number`, `now`, `run_as`, `session.id`), `range`, `appendCallNumber`, `callSummary`, `sensitive`, giới hạn `maxPerSession`/`maxPerNumberPerDay`, giá trị cố định theo kiểu (`time_duration` tính ms, lookup nhân sự theo email), field bắt buộc của Object, luồng `invalid_args` → `need_confirmation` → `confirm_pending`, mẫu Task gọi lại; `update` chỉ sửa bản ghi bot tạo trong cuộc gọi và không áp dụng cho lead/contact/account; tool `cogover_task`; `set_outcome` field `datetime` nhận giờ địa phương; lý do `end_call`; kinh nghiệm viết kịch bản cho tool ghi; cấu hình tool trên Sarvam Voice Agents.
  - `references/rpc-api.md`: action `get_object_fields`, `get_tool_function`, `get_test_call_defaults`; `test_call` nhận `toNumber`/`fromNumber`; bộ lọc `list_sessions` (`direction`, `phone`, `outcome`, thời lượng, `hasToolCalls`); `providerOptions.timezone` và biến hệ thống theo múi giờ, thứ tiếng Việt/tiếng Anh theo ngôn ngữ bot; `message` của tool call trong mô phỏng; mã lỗi mới.
  - `references/testing.md`: đọc `message` của tool call, biến chiến dịch khi mô phỏng, gửi tuần tự trong một phiên, ca kết thúc cuộc gọi và hẹn giờ, gọi thử tới số khác, lọc phiên.
  - `references/vi-templates.md`, `assets/vi-an-phat/*.spec.json` (mới): 4 callbot tiếng Việt (CSKH gọi vào, telesale chăm sóc lead, nhắc và xác nhận lịch kỹ thuật, khảo sát hài lòng sau sửa chữa) dựng và mô phỏng trên Workspace thật (bản khảo sát dựng bằng chính skill qua `apply`), kèm bảng lỗi kịch bản thường gặp và câu sửa.
  - `references/testing.md`: model mô phỏng (`gpt-4.1-mini`) điền mọi field tuỳ chọn của `set_outcome` và đôi khi nói ghi chú hành động; kiểm các hành vi này bằng cuộc gọi thật.
  - `references/collections-template.md`, `assets/collections-spec.example.json`: bỏ `update` Lead (đã bị chặn); hẹn trả nợ và hẹn gọi lại là task tạo bằng hồ sơ ghi v2 gắn Lead, lead mới bằng hồ sơ ghi, kết quả và ngôn ngữ vào `set_outcome`; `timezone: Asia/Kolkata` thay cho quy đổi UTC+7 trong kịch bản; kết thúc cuộc gọi đúng lượt. Đã mô phỏng lại hai nhánh PTP và gọi lại.
  - `scripts/callbot_api.py`: `rpc --object` (cho `get_object_fields`), `simulate --var KEY=VALUE` (kiểm tra tên biến, tối đa 20) và in `message` của tool call, `sessions` thêm bộ lọc (`--direction`, `--phone`, `--outcome`, `--end-reason`, `--has-tool-calls`, thời lượng); `apply` so config hồ sơ ghi v2 sau khi chuẩn hoá như service lưu (bỏ `snapshot`, điền mặc định, không phụ thuộc thứ tự field service trả về) và không so `params` sinh tự động; `apply --resave-tools` lưu lại tool hồ sơ ghi để cập nhật schema Object.
  - Đổi provider cho mẫu tiếng Việt: CSKH dựng và mô phỏng thêm trên `gemini_live` (`gemini-3.8-live`, `language: vi-VN`) và `qwen_omni_rt` (`qwen3.8-omni-flash-realtime`); mô tả tool hồ sơ ghi chỉ nói khi nào dùng và kết thúc bằng dấu chấm (service nối "Tạo <objectLabel>." ngay sau); `rpc --tool` nhận cả tên tool.
  - Mã lỗi: `400 validation` cho body callbot/tool sai (trước ghi nhầm là `invalid_params`), `invalid_phone_number`/`invalid_hotline` của gọi thử; `get_object_fields` cần Super Admin; `end_call` chỉ bị chặn sau kết quả tool có dữ liệu.

## 4.34.0 - 2026-11-10

Callbot: bảo đảm project Stringee có signing key, vì thiếu key thì cuộc gọi vào callbot thất bại (`NO_SECRET`).

- `callbot-builder` 1.1.0:
  - `SKILL.md`: thêm bước A.5. Service callbot tự tạo `signing_secret_key` (32 ký tự chữ và số) cho project chưa có key mỗi khi tạo, sửa hoặc bật callbot; skill đọc kết quả `signingKey` và báo "đã có" hoặc "đã tạo mới", không in key. Mục C: phân biệt nguyên nhân bot im lặng qua log (`NO_SECRET`, `insufficient_credit`, `is not portal admin`). Bàn giao: thêm trạng thái signing key.
  - `scripts/callbot_api.py`: `apply` in `projectSigningKey` từ response tạo/sửa/bật callbot, cảnh báo khi `failed` hoặc `project_not_found`.
  - `references/project-signing-key.md`: ý nghĩa của `signingKey`. Khi service không tự tạo được (thiếu quyền `UPDATE`, service bản cũ): master/vn-release thì cấp quyền hoặc dùng helper; prod chỉ đọc, kèm lệnh SQL cho quản trị DB.
  - `scripts/ProjectSigningKey.java`: helper `check`/`ensure` chạy trong pod `stringeex-callbot`, nhận project hoặc Workspace ID, tự chặn ghi ngoài namespace thử nghiệm.
  - `references/testing.md`: nhắc kiểm tra signing key trước cuộc gọi thật.

## 4.33.0 - 2026-11-09

Dựng Callbot (voice AI agent) của Cogover Call Center từ nhu cầu khách hàng bằng API, kèm mẫu thu hồi nợ đa ngôn ngữ (Hindi/Bengali).

- `callbot-builder` 1.0.0 (mới):
  - `SKILL.md`: quy trình chuẩn hoá nhu cầu (hướng gọi, ngôn ngữ, kết quả, dữ liệu, guardrail, danh tính thực thi), chọn provider/model/giọng (Sarvam `language: auto` tự nhận diện ngôn ngữ), viết kịch bản không mâu thuẫn luật nền của nền tảng, thiết kế tool, guardrail, tạo bằng spec, kiểm thử bằng mô phỏng/gọi thử/cuộc gọi thật và bàn giao.
  - `references/rpc-api.md`: RPC `POST /api/v1/call-center` (service 17) — action, body, quyền Super Admin, mã lỗi, ràng buộc trường callbot, danh mục provider/model/giọng.
  - `references/tools.md`: tool `cogover_object` (giới hạn theo số khách, `update` tự tìm bản ghi người gọi, `writableFields`, xác nhận ghi), `system` (`set_outcome` + `campaignAction`, `end_call`, `switch_to_consultant`), `http`, `cogover_agent`; thiết kế field cho bot (ngày dạng văn bản, slug option); cách thiết kế để không bị chặn khi ghi lại giá trị từ kết quả tool hoặc kết thúc ngay sau kết quả tool; giới hạn số lệnh ghi mỗi cuộc gọi.
  - `references/testing.md`: mô phỏng (model text của nền tảng thay cho model của callbot, số khách lấy từ hồ sơ nhân sự, tool ghi chạy thử, các chặn lúc chạy không áp dụng, 10 phiên/giờ), gọi thử, cuộc gọi thật, đọc lịch sử phiên và đối chiếu bản ghi.
  - `references/collections-template.md`, `assets/collections-spec.example.json`: mẫu callbot thu hồi nợ Hindi/Bengali (xác minh danh tính, hẹn trả nợ, hẹn gọi lại, quy tắc ứng xử, đối chiếu quy định).
  - `scripts/callbot_api.py`: lệnh `rpc`, `bapi`, `apply` (dry-run mặc định, kiểm tra trước khi ghi, in từng bước, chạy lại được), `simulate`, `sessions`, `session`; chỉ HTTPS, không gửi lại lệnh ghi khi lỗi mạng, đổi phiên khi 401, không in token phiên, che số điện thoại và ẩn biến hệ thống khi in phiên.

## 4.32.0 - 2026-10-29

Gửi Mẫu email tới từng Liên hệ/Lead như thao tác Soạn Email trên bản ghi, thay cho việc dựng Process + nút để gửi hàng loạt.

- `record-email` 1.0.0 (mới):
  - `SKILL.md`: quy trình nhập danh sách từ Excel (báo dòng thiếu/sai/trùng email trước khi tạo bản ghi), chọn mẫu, hộp thư dùng chung và bố cục, cá nhân hoá `{$record.*}` (nhãn option, field trống, `--var`), chạy thử, gửi thử cho chính người dùng, xác nhận rồi mới gửi, chia đợt theo giới hạn hộp thư, báo cáo trạng thái gửi/mở.
  - `scripts/record_email.py`: lệnh `mailboxes`, `templates`, `layouts`, `send` (mặc định chạy thử, `--apply` mới gửi; chống gửi trùng mẫu, chặn biến chưa thay, nghỉ giữa các email, giới hạn số bản ghi mỗi lần), `status`.
  - `references/api-contract.md`: payload gửi email của màn Soạn Email, cách ghép bố cục/chữ ký, các field của `email_template`, `email_layout`, `email_message` và giới hạn đã kiểm chứng.

## 4.31.0 - 2026-10-24

Hướng dẫn tối ưu ghi dữ liệu và xử lý tải cao cho Custom Backend Module, theo việc nâng năng lực chạy đồng thời của TypeScript Runtime.

- `cogover-custom-module` 1.24.0:
  - `references/write-records-efficiently.md` (mới): ví dụ kích hoạt bảo hành từ bản tuần tự sang `getMany` + `batchInsert`/`batchUpdate` chạy song song bằng `Promise.all`, client xử lý HTTP `429` với `Retry-After`, kích hoạt hàng loạt bằng background job và các lưu ý khi gọi song song.
  - `references/custom-backend-module-api-reference.md`: response `429` `RATE_LIMITED` có header `Retry-After` khi Workspace bận, lời gọi module chạy đồng thời, field `maxConcurrentRuns` của module (`null` hoặc 1–64), SDK call song song.
  - `references/cogover-sdk-api-reference.md`, `references/cogover-sdk-usage-guide.md`: mục Lời gọi song song, lưu ý `state.set` và lock khi nhiều lời gọi chạy cùng lúc.
  - `references/batch-writes-and-checkpoints.md`: mục Lời gọi đồng thời của cùng module (`locks`, `expectedVersion`, `maxConcurrentRuns: 1`, `Idempotency-Key`, chờ `Retry-After`, kiểm thử đồng thời trên version đã publish).
  - `SKILL.md`: mô tả, hai dòng bảng tài liệu theo nhánh, hướng dẫn code ghi nhiều/gọi song song và lời gọi đồng thời, ngày snapshot tài liệu.

## 4.30.0 - 2026-10-23

Notification gửi từ Custom Backend Module được xếp vào danh mục thông báo để người nhận lọc trong danh sách.

- `cogover-custom-module` 1.23.0:
  - `notifications.send` nhận `categories` (`@cogover/sdk` từ `0.17.0`): tối đa 10 `code` (ví dụ `process`, `sales`, `system`; ổn định giữa các Workspace) hoặc record ID của Object `notification_category`, mỗi phần tử khớp `^[A-Za-z0-9_-]{1,64}$`, bỏ trùng; danh mục không tồn tại hoặc không hoạt động bị bỏ qua, không còn danh mục hợp lệ thì vào `system`, không truyền thì Workspace gán theo loại notification. Danh mục chỉ nhóm notification, khác `channel` quyết định hình thức gửi.
  - `references/cogover-sdk-api-reference.md`, `references/cogover-sdk-usage-guide.md`: kiểu `NotificationMessage.categories`, ví dụ và quy tắc trên.
  - `SKILL.md`: bảng tài liệu theo nhánh, bảng chọn capability, hướng dẫn code notification và kiểm thử danh mục trên Workspace thật.

## 4.29.0 - 2026-10-22

AI Agent có Tool chuyển giọng nói thành văn bản để phân tích ghi âm trong bản ghi.

- `agent-builder` 1.7.0:
  - `references/tools.md`: category `SPEECH` type `SPEECH_TO_TEXT` — config `objectSlug`, `sourceFieldSlug` (field file), `targetFieldSlug` (field `long_text`), `language` (`auto`/`vi`/`en`/`hi`), `channelLayout` (`MIXED`, `CUSTOMER_LEFT`, `CUSTOMER_RIGHT`); quy tắc `call_log` (kênh trái luôn là khách hàng, nguồn mặc định `record_file`); mã lỗi `4019`/`4020`/`4021`; input `record_id`, `language`, `overwrite`; dùng lại transcript đã có không tốn credit, định dạng transcript `[mm:ss] Vai: ...`, giới hạn file, credit theo giây âm thanh (mỗi kênh tính riêng).
  - `references/chat-testing.md`: ca kiểm thử Tool SPEECH, dòng trong ma trận xác minh, cách xử lý khi Agent trả lời như không có công cụ (hội thoại tạo với Agent khác, Skill/Tool chưa gắn hoặc đang tắt, ô chọn Agent không hiện đủ khi nhiều Agent).
  - `SKILL.md`: mô tả, hướng dẫn chọn Tool SPEECH khi Agent cần phân tích ghi âm và các ca kiểm thử.

## 4.28.0 - 2026-10-21

Records API nhận tham số `write_mode` để chọn Process kích hoạt theo bản ghi chạy ngay hay chạy dần.

- `object-record` 1.3.0: mục Chế độ ghi `write_mode` cho tạo, cập nhật, xoá (`import` mặc định: ghi hàng loạt, Process kích hoạt theo bản ghi được xếp hàng chạy dần và lượt chạy sinh ra cũng ghi theo `import`; `interactive`: như thao tác trên giao diện, Process kích hoạt gần như ngay). Phiên đổi từ `/bapi/v1/auth-token` ghi qua `/api/v1` cũng mặc định `import` và nhận `write_mode`; phiên đăng nhập Web thường và nhập từ file Excel không đổi được. Bảng lỗi thêm `r: 100006` (giá trị `write_mode` sai) và cách xử lý khi Process chạy chậm sau khi ghi qua API.
- `process-creator` 1.7.2: kiểm thử Triggered record ghi bản ghi test với `write_mode: "interactive"`.
- `cogover-api-auth` 1.1.1: mục gọi `/api/v{N}` bằng phiên nhắc mặc định `import` khi ghi bản ghi và cách chọn `interactive`.

## 4.27.1 - 2026-10-20

Socket listener của `@cogover/client-sdk` dùng chung kết nối socket của nền tảng từ `0.4.1`.

- `cogover-custom-module` 1.22.1:
  - `references/cogover-client-sdk-guide.md`: trong Cogover, SDK nhận push qua kết nối socket của nền tảng nên tab không mở thêm websocket; chỉ single page app chạy riêng (hoặc nền tảng chạy SDK dưới `0.4.1`) mới tự mở kết nối. `unauthorized` chỉ có khi SDK tự mở kết nối. Thêm `0.4.1` vào bảng phiên bản tối thiểu.

## 4.27.0 - 2026-10-19

Frontend của Custom Module có hướng dẫn dùng `@cogover/client-sdk`, gồm nhận push message của Custom Backend Module.

- `cogover-custom-module` 1.22.0:
  - `references/cogover-client-sdk-guide.md` (mới): ba phần của gói (UI component, data hook, socket listener) và dạng frontend được dùng. UI component và data hook chỉ dùng trong custom component và Federation Page (template React, chỉ import gốc `@cogover/client-sdk` cùng `styles.css`, không tự bọc `LibraryProvider`, toast chỉ gọi `showToastMessage`); single page app chỉ dùng socket listener qua `@cogover/client-sdk/socket`. Module nhúng dùng bản SDK của nền tảng (shared không có `requiredVersion`), cách kiểm tra phiên bản trên Workspace và phiên bản tối thiểu theo tính năng. Nhận push bằng `useSocketListener` hoặc `createSocketListener`: event, payload, tuỳ chọn `objectSlug`/`objectId` + `recordId` và `source`, trạng thái kết nối, quy tắc huỷ đăng ký, không hiện lại toast, kiểm tra `data` của message và không render HTML.
  - `SKILL.md`: mô tả, dòng mới trong bảng tài liệu theo nhánh; mục Push message trỏ tới API lắng nghe phía frontend thay cho câu chỉ dùng khi template có API đã xác minh.

## 4.26.1 - 2026-10-19

Quy trình do AI tạo hiển thị task đúng kích thước như khi kéo thả trong trình thiết kế.

- `process-creator` 1.7.1: mọi node (task, event, gateway) bắt buộc `dc:Bounds` 60×60. Bounds khác (vd task 200×80 hoặc 100×80 mặc định của bpmn.io) làm trình thiết kế vẽ icon vuông giữa khung rộng: khoảng trống hai bên icon, đường nối dừng ở mép khung không chạm icon. `scripts/validate_bpmn_geometry.py` thêm mã `NODE_SIZE_NOT_STANDARD` — lỗi ở mode `request`, cảnh báo ở mode `response`. Sửa process cũ có node lệch cỡ: đưa về 60×60 giữ tâm rồi tính lại waypoint.

## 4.26.0 - 2026-10-14

AI Agent có sẵn hai công cụ hệ thống: đổi và tính ngày giờ theo múi giờ, chạy code chỉ đọc để phân tích dữ liệu.

- `agent-builder` 1.6.0:
  - `references/tools.md`: mục Công cụ hệ thống. `convert_datetime` luôn có (text ↔ epoch, đầu/cuối ngày, tuần, tháng, quý, năm, cộng/trừ thời gian, nhiều mốc mỗi lần gọi); `run_code` có khi Agent bật `codeExecutionEnabled`, chạy JavaScript chỉ đọc theo danh tính thực thi để so khớp, join, tính toán trên nhiều bản ghi, có giới hạn thời gian và số bản ghi đọc. Múi giờ mặc định (tài khoản người dùng → Workspace → `Asia/Ho_Chi_Minh`), bộ lọc `date_time` nhận text ngày giờ, kết quả bản ghi có `<slug>_text`. Lưu ý Agent CSKH chạy bằng nhân sự cố định.
  - `references/config-api.md`: trường Agent `codeExecutionEnabled` (tạo mặc định bật, cập nhật không gửi thì giữ nguyên, nhân bản kế thừa Agent nguồn, response luôn `true`/`false`).
  - `SKILL.md`: quyết định `codeExecutionEnabled` ở bước tạo Agent.

## 4.25.0 - 2026-10-14

AI Agent trả lời câu hỏi đếm và thống kê trên bản ghi, cấu hình `maxTurns`, sửa hướng dẫn index tài liệu và tương quan sự kiện chat theo lượt; Records API thêm endpoint thống kê.

- `agent-builder` 1.5.0:
  - `references/tools.md`: Tool `RECORD` type `LIST` cho Agent thêm `count_records` (một dòng tổng số bản ghi khớp bộ lọc) và `aggregate_records` (nhóm theo một field, đếm và tùy chọn `sum`/`avg`/`min`/`max` của field số; `sort_by`, `order`, `top_n` 1–200, `include_empty`; kết quả chính xác, các nhóm ngoài `top_n` gộp một dòng), cùng phạm vi và quyền với `list_records`; `list_records` nhận `size: 0` để chỉ lấy tổng. Toán tử lọc theo bản ghi liên quan `in_query`/`not in_query` trên field lookup/reference (Object đích trong phạm vi Tool, tối đa 10.000 bản ghi đích, không lồng). Bảng tên công cụ Agent nhận theo từng type và cách gộp Tool cùng type. Hướng dẫn cấu hình type `LIST` cho câu hỏi đếm/thống kê, dùng `aggregate_records` thay vì đọc nhiều trang.
  - Phạm vi Object của Tool `RECORD`: gửi đúng một trong `object_slug`/`object_slugs`, `object_slugs` không rỗng (`4020`); có `app` thì mọi Object phải có trên menu của App đó (`4021` `object_slug '...' does not belong to app '...'`). Cách xử lý: bỏ `app` (link bản ghi dùng đường dẫn `/settings/o/...`) hoặc tách Tool theo App. Sửa câu cũ cho rằng `object_slugs` rỗng vẫn được ưu tiên và config chỉ có `app` được nhận.
  - Không có category Tool `REPORT`: tạo bị từ chối `4017`; câu hỏi dạng báo cáo dùng `count_records`/`aggregate_records`, số liệu cần saved report dùng Tool `CUSTOM_MODULE` gọi action đọc report.
  - `references/config-api.md`: trường Agent `maxTurns` (số nguyên 1–80 hoặc `null`, mặc định 25; tạo/cập nhật/nhân bản; lỗi `4024`): số lần gọi model mỗi câu hỏi, chạm giới hạn thì vòng cuối không có công cụ và Agent trả lời bằng thông tin đã có thay vì lỗi `MAX_TURNS`; node AI Agent của Process chỉ hạ được giá trị này. Mã lỗi thường gặp tách theo Agent/Tool, thêm `4017`, `4024` và nghĩa của `4020`/`4021` với `RECORD`.
  - `references/data-rag.md`: bỏ bước gọi API index riêng trên `/api/v1/ai-agent` (phiên Web App nhận HTTP `403`). Index qua API cấu hình: file Markdown tạo bằng 70 và file được duyệt bằng 75 tự được gửi index, file còn `NOT_INDEXED` index lại bằng 77, theo dõi bằng 73. Mã lỗi trạng thái của 74–77 (`4142`, `4144`, `4145`, `4146`, `4003`, `4141`) và `4402` khi Workspace chưa có gói AI Agent hoặc hết credit (file vẫn được tạo/duyệt). `references/api-gaps.md` cập nhật theo.
  - `references/chat-testing.md`: sự kiện của lượt gửi bằng service 11 có `turnId` và `userMsgSeqId` nhưng không có `userMsgChatServerId`; chỉ tin đầu của service 10 có `userMsgChatServerId`, sự kiện mồi/lời chào không có id tin người dùng. Mục Lọc sự kiện theo lượt: service 11 lọc theo `turnId` trong response, service 10 bỏ sự kiện mồi rồi khóa theo `turnId` đầu tiên.
  - `scripts/chat_probe.py`: không bỏ sót sự kiện của lượt service 11 (lọc theo `turnId` biết trước, giữ nguyên cách xử lý service 10); cờ `--follow-up` gửi thêm một lượt bằng service 11 và kiểm tra lượt đó (kết quả ở `followUp`, lỗi `FOLLOW_UP_TURN_ID_MISSING`); thêm fixture self-test cho sự kiện mồi và sự kiện không có `userMsgChatServerId` nhưng đúng `turnId`.
  - `SKILL.md`: `maxTurns` trong bước tạo Agent, quy tắc phạm vi App và công cụ đếm/thống kê của Tool `RECORD`, quy trình Data/RAG mới, tương quan sự kiện theo lượt khi kiểm thử.
- `object-record` 1.2.0: mục F `POST /bapi/v1/records/aggregate` (API Key Bearer, cùng giới hạn tần suất với `/records/list`): bộ lọc như `/records/list`, `group_by` 0–3 field, `stats` tối đa 10 (`count`, `sum`/`avg`/`min`/`max`, `distinct`), `group_limit` 1–10000 (mặc định 1000). Response `total`, `groups[]` (`key`, `count`, `<type>_<field>`), `truncated`; dạng giá trị của `key` theo kiểu field, nhóm `null` cho bản ghi không có giá trị, field bị ẩn với người gọi trả HTTP 400/403. `/records/list` nhận `size: 0` để chỉ lấy `total`. Hướng dẫn dùng aggregate hoặc `size: 0` cho đếm/thống kê thay vì phân trang, báo cáo cần lưu dùng `$report-builder`.

## 4.24.0 - 2026-10-14

- `cogover-custom-module` 1.21.0: thêm hai vai sub-agent độc lập, review bảo mật và kiểm thử hiệu năng. Cả hai chỉ báo lỗi kèm bằng chứng, không sửa source hay commit; sub-agent phụ trách code sửa.
  - `references/security-review.md` (mới): bắt buộc với mọi project có code, chạy ở bước 8 trên commit sẽ publish và review phần chênh lệch của mỗi commit publish sau đó. Danh mục backend (danh tính và quyền, input, secret và crypto, inbound webhook, gửi ra ngoài, lạm dụng tài nguyên, lỗi và log), frontend (secret trong bundle, phân quyền chỉ ở giao diện, XSS, phiên và lưu trữ), dependency, repository và gói publish. Năm mức phát hiện: Nghiêm trọng/Cao chặn publish và không giới hạn số vòng sửa (sau 2 vòng chưa đóng thì báo người dùng); Trung bình/Thấp sửa tối đa 2 vòng, phần còn lại ghi rủi ro chấp nhận và báo người dùng trước khi publish; phát hiện Nghiêm trọng/Cao `PLAUSIBLE` chỉ được publish để preview, chưa activate. Không thử khai thác trên Workspace; ca cần chứng minh lúc chạy chuyển sang bước 9.
  - `references/performance-testing.md` (mới): bắt buộc khi route, action, trigger hoặc job xử lý nhiều record, có trigger before-change, báo cáo/dashboard hoặc frontend tải nhiều dữ liệu. Ngưỡng nằm trong contract và được xác nhận cùng 1A, kèm ngưỡng đề xuất khi người dùng chưa nêu (mỗi loại ngân sách không quá 70% `limit`, thời gian không quá 50% giới hạn). Đo ở bước 9 trên version đã activate và đã PASS kiểm thử chức năng, với dữ liệu đại diện trên Workspace test; không load test, gặp `429` thì dừng. Cách đo từng loại (preview service `6` với `showDebugData`, production service `3`, `durationMs` của action, trigger runner, `jobs run`, service `200`, trình duyệt). Tối đa 2 vòng sửa, hết 2 vòng thì dừng và báo người dùng số đo cùng phương án, không tự nới ngưỡng.
  - `SKILL.md`: mô tả, bảng tài liệu theo nhánh, bảng phân vai sub-agent và quy tắc độc lập; bước 1 mục 5 thêm khối lượng dữ liệu lớn nhất và ngưỡng hiệu năng vào contract; 1A nêu review bảo mật và đo hiệu năng; điều kiện kết thúc bước 8 thêm cổng review bảo mật; bước 9 thêm mục 10 Hiệu năng (mục Process thành 11, dọn dẹp thành 12); bàn giao kèm báo cáo bảo mật và hiệu năng. `references/backend-review-and-testing.md` nêu ranh giới với hai vai mới và cập nhật số mục dọn dẹp.

## 4.23.1 - 2026-10-14

- `cogover-custom-module` 1.20.1: quy định bố cục repository cho dự án Custom Module, để tài liệu, ảnh và E2E không nằm ở thư mục cha ngoài mọi repository.
  - `references/cli-session-and-delivery.md` thêm mục Bố cục repository: mỗi Project là một repository, thư mục cha chỉ chứa các thư mục Project. Tài liệu riêng một phía ở `docs/` của repository đó, tài liệu chung ở `docs/` của repository backend (README frontend dẫn tới). Ảnh dùng trong giao diện ở repository frontend, ảnh minh hoạ tài liệu đi cùng tài liệu. E2E gọi API ở `e2e/` của repository backend, E2E trình duyệt ở `e2e/` của repository frontend. File phiên, artifact, log chạy và file ID record vào `.gitignore`.
  - E2E chạy bằng lệnh riêng, không nằm trong `npm test` hay coverage, có `tsconfig` riêng để không ảnh hưởng build/typecheck/lint của ứng dụng. Sub-agent E2E và Review backend chỉ ghi vào `e2e/` và không commit; agent chính commit `e2e/`; sub-agent Frontend/Backend không sửa và không stage `e2e/`.
  - Sửa `references/frontend-e2e-testing.md` từng ghi thư mục E2E không được commit và cho phép đặt E2E thành project ngang hàng: nay script E2E được commit cùng repository frontend, chỉ artifact của lần chạy bị loại.
  - `references/backend-review-and-testing.md`: script kiểm thử API ở `e2e/` của repository backend, working tree sạch tính ngoài `e2e/`, báo cáo nêu đường dẫn script. `SKILL.md` cập nhật bước 7, phân vai sub-agent, bảng tài liệu theo nhánh và mục Git của bàn giao; `references/full-stack-integration.md` dẫn tới quy tắc bố cục.

## 4.23.0 - 2026-10-13

AI Agent chủ động nhắn chat cho nhân sự: cấu hình Tool và node AI Agent của Process. Nội dung đã kiểm chứng trên một Workspace thử nghiệm bằng API của từng skill; điểm chưa chạy thử (người nhận thiếu seat, giới hạn số tin) ghi theo tài liệu sản phẩm.

- `agent-builder` 1.4.0:
  - Bảng category/type thêm `PERSONNEL_CHAT` / `SEND_MESSAGE`; mục `PERSONNEL_CHAT` trong `references/tools.md`: config `{"conversationMode": "NEW" | "LATEST"}`, ví dụ tạo Tool, mã lỗi khi lưu, input của công cụ, điều kiện người nhận (thuộc Workspace, quyền `EXECUTE` trên Agent, seat AI Agent), dòng ghi người yêu cầu ở đầu tin, giới hạn số tin, phê duyệt từng tin, không có trong hội thoại với khách hàng, tắt Tool có hiệu lực ngay.
  - Lượt chạy nền đã chỉ định người nhận (`deliverTo` của `agents.start`, người nhận trên node AI Agent của Process) không cần gắn Tool này.
  - `references/chat-testing.md`: ca kiểm thử Tool `PERSONNEL_CHAT`; `references/api-gaps.md`: xác nhận người nhận khác đã thấy tin cần API đọc hội thoại của người đó.
- `process-creator` 1.7.0:
  - `nodes/ai-agent-task.md`: block `delivery` (`recipientPersonnelId` là ID cố định, resource hoặc "Current User"; `conversationMode` `NEW`/`LATEST`), bốn output `deliveryStatus`, `deliveryErrorCode`, `deliveryChatSessionId`, `deliveryConversationId`, mục Validate khi lưu (mã `65`, `77` kèm `fieldKey`), bảng lỗi người nhận lúc chạy và cách rẽ nhánh theo `deliveryStatus` (xét `output.status` trước để không so sánh giá trị `null`).
  - Sửa hai quy tắc đã lỗi thời: `runAs.personnelId` nhận ActionValue (ID cố định, resource `TEXT`/`RECORD` nhân sự, "Current User" là người thao tác gần nhất trên lượt chạy); lượt chạy không có người khởi tạo với `AGENT_DEFAULT` dùng nhân sự mặc định của agent.
  - Mẫu mới `samples/sample_ai_agent_proactive_chat.json`; `nodes/runtime-validation.md`, `SKILL.md` và `samples/README.md` cập nhật theo.
  - `api-process-builder.md`: tạo Process thành công có thể trả HTTP `200` hoặc `201`.

## 4.22.0 - 2026-10-13

- Cập nhật `cogover-custom-module` 1.20.0 theo `@cogover/sdk` 0.16.0: AI Agent chủ động nhắn chat cho một nhân sự từ code. `agents.start` nhận `deliverTo: { personnelId, conversation, title }` (`conversation` là `"new"`, mặc định, hoặc `"latest"` để nối hội thoại gần nhất của agent với người nhận; `title` một dòng tối đa 80 ký tự): agent tự soạn tin và tự quyết định có gửi hay không, tin tới AI chat của agent với nhân sự đó. Kết quả gửi nằm ở `delivery` của `agents.get` và `agentRun.delivery` của job `onResult` (`status` `SENT`/`NOT_SENT`/`BLOCKED`/`FAILED`, `errorCode`, `chatSessionId`, `conversationId`, `newConversation`; `null` khi không có `deliverTo`), tách khỏi `status` của lượt chạy. Người nhận phải là nhân sự của Workspace, được dùng agent và có seat AI Agent; không đạt thì `start` ném `CogoverApiError` `RECIPIENT_NOT_FOUND`, `RECIPIENT_ACCESS_DENIED`, `RECIPIENT_AI_SEAT_REQUIRED` hoặc `DELIVERY_UNAVAILABLE` (cùng mã ở `details.upstreamCode`) và không lượt chạy nào được tạo. Identity policy không cần mục riêng cho người nhận. Hai kiểu mới `AgentDeliveryTarget`, `AgentDelivery`.
- SDK API reference: mục Process và AI Agent dựng lại từ trang tiếng Việt của SDK 0.16.0 theo cách của 4.18.0 (link giữa các trang đổi sang anchor trong file): tiểu mục Gửi tin nhắn chat cho một nhân sự kèm ví dụ, `delivery` với bảng `delivery.status` và `delivery.errorCode`, ví dụ job đọc `agentRun.delivery`, quy tắc `idempotencyKey` khi `deliverTo` khác nhau, bốn mã lỗi về người nhận. Bản dựng lại đồng thời đưa vào thay đổi trước đó chưa có trong snapshot: năm mã tính phí credit AI (`INSUFFICIENT_CREDITS`, `AI_SUBSCRIPTION_REQUIRED`, `AI_SEAT_REQUIRED`, `AGENT_CREDIT_LIMIT_EXCEEDED`, `MODEL_NOT_PRICED`) mà `agents.start` ném và `error.code` của lượt chạy trả về, cũng được thêm vào mục Errors. SDK usage guide (snapshot ngày 2026-10-13) thêm ý `deliverTo` và ghi chú tin nhắn gửi qua Dev CLI là thật.
- `SKILL.md` của `cogover-custom-module`: bảng tài liệu theo nhánh, câu snapshot (SDK `0.16.0`, ngày `2026-10-13`) và bảng chọn capability backend nêu `deliverTo`; bước 3 phân biệt `deliverTo` với notification, email, toast do code soạn sẵn; bước 5 nêu người nhận không cần mục policy; bước 7 điều kiện SDK `0.16.0`; bước 8 quy tắc code (`instruction` nêu khi nào đáng gửi, kiểm tra `delivery.status` riêng với `agentRun.status`, mã lỗi về người nhận và mã tính phí credit AI, đưa người nhận vào `idempotencyKey` khi một việc nhắn nhiều người); kiểm thử local (bước 8) và trên Workspace (bước 9) với người nhận là personnel test đã biết trước; bước 10 bàn giao. `cli-session-and-delivery.md` nêu lượt chạy agent có `deliverTo` gửi tin nhắn chat thật trên local.

## 4.21.0 - 2026-10-06

Bài học từ một dự án triển khai nhiều phân hệ (Process, Object, layout, quyền, App, báo cáo, Custom Backend Module) trên một Workspace thử nghiệm. Mỗi đề xuất đã qua review độc lập. Nội dung ghi rõ mức chắc chắn: *đã kiểm chứng có đối chứng*, *đã sửa và chạy đúng*, hoặc *quan sát, cần kiểm chứng*. Không sửa reference là snapshot tài liệu sản phẩm. Ba điểm còn chờ kiểm chứng trên Workspace sạch để lại changeset sau: giới hạn số dòng mỗi trang của `records/list`, hành vi giữ chỗ ngân sách của App Finance, export document template.

- `cogover-api-auth` 1.1.0: thêm tiểu mục Response, giới hạn tần suất và xác nhận giao diện vào quy ước chung.
  - Đọc đúng shape response theo contract của skill chuyên trách; chỉ bóc `body` khi contract nêu endpoint còn bọc.
  - `429`/`r: 42900` retry có giới hạn; các agent dùng chung một key thì chia chung hạn mức.
  - Lệnh ghi bị timeout hoặc `5xx` thì đọc lại trước khi gửi lại.
  - Truy vấn nặng thì thu hẹp phạm vi trước khi tăng timeout; phân trang đọc tới đủ `total`.
  - Read-back qua API không chứng minh giao diện hiển thị đúng. Chỉ xác nhận bằng trình duyệt người dùng đã đăng nhập sẵn, không nhập mật khẩu thay. Chưa xem thì báo "đã lưu, chưa kiểm tra giao diện".
- `object-info` 1.1.0:
  - Đọc schema theo `slugs`, chia lô nhỏ; response `200` thiếu `items` coi là đọc thất bại.
  - Tiểu mục Formula tính khi đọc và khi lưu (`calculation_mode`): field dùng để lọc hoặc sắp xếp phải là formula tính khi lưu.
  - `formula-validation.md` thêm mục Bẫy thường gặp khi viết Formula:
    - khoảng trắng trước `$`, tiền tố `$record.`, null từng cấp lookup;
    - ngày trống thành 1970; chuỗi trông giống số bị ép kiểu nên gắn đơn vị;
    - nhãn lựa chọn đọc bằng `getSelectedOptions()`;
    - sửa ví dụ `price * quantity`.
  - Điều kiện quan hệ `reference` của `rollup_summary`, các mã lỗi tương ứng.
  - Dòng `personnel` trong bảng Object đặc biệt: `name` là mã, họ tên dùng field họ tên.
  - Mục Checklist hoàn thiện Object mới: quyền, list view, layout, filter, menu/report, kiểm tra giao diện.
- `object-record` 1.1.0:
  - Cách xử lý mã lỗi ghi `r: 37/47/48/14/25` (riêng `r: 41` ở mức quan sát).
  - Mục Trường hợp không hỗ trợ của bộ lọc, kèm cách thay thế.
  - Mục Dữ liệu kiểm thử: marker, số nhỏ, snapshot, phần dư không hoàn tác, không xoá chứng từ App chuẩn đang giữ số liệu, hỏi người dùng trước thao tác không hoàn tác.
- `create-cogover-objects` 1.1.0: chọn kiểu quan hệ cho phép rollup; mã có số 0 đầu dùng Short text; link checklist Object mới.
- `object-filter` 1.1.0: filter "Tất cả" tự sinh của Object mới chỉ có cột hệ thống, cần cấu hình cột nghiệp vụ; formula tính khi đọc không dùng để lọc.
- `object-layout` 1.2.0: layout tiêu chuẩn tự sinh không nhận `content`; `title: null` gây `42201`, mẫu jq không gửi `title` khi rỗng. Tiểu mục Kiểm tra trên giao diện cho form Tạo/Xem và inline edit.
- `object-button` 1.0.3: giới hạn điều kiện hiển thị theo contract của skill; kiểm tra giao diện trước khi báo hoàn tất.
- `layout-scripting` 1.1.0: R4 chỉ là lớp giao diện, khoá dữ liệu dùng security rule. Case 7: tự điền người yêu cầu và thông tin liên quan khi tạo record.
- `object-transition-rule` 1.1.0: mục Tác động tới Process, nút và action của App.
  - Thiếu cặp chuyển thì bước cập nhật của Process lỗi `resultCode: 1`; Records API trả `r: 48`.
  - Flow trỏ option đã xoá làm update bị từ chối (`r: 436`). Snapshot, liệt kê rồi hỏi xác nhận trước khi loại khỏi rule.
- `user-permission` 1.2.0:
  - Mục Khoá sửa theo trạng thái: security rule loại 2 kèm script layout; sửa dữ liệu đã khoá đi qua Process, hỏi xác nhận phạm vi trước khi backfill.
  - `name` phòng ban dạng mảng bản dịch; manager là `level: 1`.
  - Sửa câu "partial update" trong `api-positions.md`.
- `app-menu-manager` 1.1.0:
  - Mục Route runtime trong App: `/reports/{slug}`, `/dashboards/{slug}`, `/{appSlug}/o/{objectSlug}/{recordId}`. `redirectToPage` của Send Notification không có `/` đầu.
  - Quét link trong Process khi tách hoặc đổi App.
  - Kiểm chứng cây menu theo mọi target. ACL Menu Item chỉ xác nhận trên giao diện của persona, vì cây menu qua API vẫn có thể trả item (quan sát).
- `dashboard-builder` 1.2.0: mục Lỗi hiển thị đã gặp: report nguồn có hai cấp group làm chart trống, ô KPI thấp bị cắt số, aggregate trùng hậu tố slug (quan sát). Nghiệm thu bằng route `/dashboards/{slug}` trên trình duyệt người dùng đã đăng nhập sẵn; sửa câu hạn chế mở giao diện cho thống nhất.
- `report-builder` 1.2.1: report nguồn cho chart dùng một group hàng; ACL người xem đưa vào report contract.
- `build-cogover-app` 3.1.0: cổng `DONE` cần bằng chứng giao diện; dữ liệu test và phần dư theo mục Dữ liệu kiểm thử; menu "của tôi" theo persona; link record theo App; mỗi agent song song dùng thư mục tạm riêng.
- `process-creator` 1.6.0:
  - Nội dung người đọc (email, thông báo, form) in field đã sẵn sàng hiển thị: họ tên thay mã nhân sự, số tiền đã định dạng, nhãn lựa chọn, giá trị trống. `$number.format` trong Text Template ghi mức cần kiểm chứng.
  - Ngôn ngữ người dùng ngay từ đầu; quyết định so sánh theo `value` ổn định của option.
  - Send Email: chốt sender ở Bước 1, người nhận lookup nhiều giá trị thì Loop, bản ghi debug chỉ là bằng chứng `PARTIAL`.
  - Scheduled/Triggered: sau khi publish version thay thế, vô hiệu hoá version bị thay (căn cứ tài liệu lifecycle, chưa quan sát version cũ chạy trùng); hỏi xác nhận khi process đang được dùng.
  - Luồng duyệt: đọc lại bản ghi trước gateway, nhánh chặn khi bản ghi bị huỷ lúc đang chờ.
  - Điều kiện gateway an toàn với null, kiểu dữ liệu và rollup.
  - Chiến lược kích hoạt lại của trigger; cấu trúc `taskPerformer` (performer biến và cố định ở group riêng).
  - Giới hạn Get Records; Update Record bị transition rule chặn nhưng `SKIP_ERROR` che lỗi.
  - Quét `Process_Debug_data` sau mỗi lượt chạy, đọc đủ trang trước khi kết luận thiếu lượt.
  - `Math.round(n, places)`; submit `select_list` theo `value`.
  - Ví dụ `SELECT_LIST` trong `gateway.md` và ghi chú điều kiện trên field formula trong `record-triggered-flow.md`, `get-records-task.md`.
- `cogover-custom-module` 1.19.0:
  - Reference mới `backend-review-and-testing.md`: backend có ghi dữ liệu cần review code và E2E bằng sub-agent khác sub-agent viết code; kiểm thử trên dữ liệu test, không sửa tay số liệu đang kiểm thử.
  - Bước 1 thêm khảo sát và spike khi module ghi số liệu do backend khác duy trì. Liệt kê mọi đường làm đổi giá trị; quy tắc dựa trên rollup/formula của record cha cần trigger trên Object con.
  - `batch-writes-and-checkpoints.md` thêm mục Ghi số liệu do backend khác duy trì: ghi delta, khoá → đọc lại → tính → ghi, nhật ký nhiều bước, đối soát. Ví dụ đã typecheck với SDK `0.15.0`, chưa chạy trên Workspace.
  - Cách tạo `objects.json` cho generator.
  - Xin xác nhận publish và activate theo từng version, mỗi thao tác một lệnh; hoãn activate khi đang có kiểm thử thủ công trên cùng record.
  - `npm test` chạy cả test nghiệp vụ trong `test/`.
- `cogover-overview` 1.2.1: nguyên tắc đo hành vi backend của App chuẩn bằng dữ liệu test trước khi thiết kế logic bổ sung.

## 4.20.1 - 2026-10-02

- Cập nhật `cogover-api-auth` 1.0.3: quy ước request chung thêm quy tắc body có ký tự ngoài ASCII phải gửi từ file JSON UTF-8 không BOM bằng `--data-binary @file`, không viết inline trong lệnh shell, vì trên Windows tham số dòng lệnh đi qua code page ANSI làm hỏng dấu tiếng Việt trước khi gửi (đã gặp ở mô tả Project và repository Git).

## 4.20.0 - 2026-10-02

- Cập nhật `cogover-custom-module` 1.18.0: source của mọi Project mặc định được lưu trên Git server của Workspace, trừ khi người dùng không muốn. Bước 4 không gửi `createGitRepository` (server tạo kèm repository); bước 7 chạy `cogover-dev git setup`, commit và push bản đầu, sau đó commit, push mỗi tính năng hoặc lần sửa lỗi đã qua test local và trước mỗi lần publish; bước 9 gắn tag `cogover-<VERSION_ID>` sau khi activate; bước 10 bàn giao link repository và commit/tag cuối. Không lưu được thì báo một lần rồi làm tiếp. `cli-session-and-delivery.md` gom quy tắc: báo người dùng ai xem được repository, `.gitignore` loại `.env*`, session export, file phiên/báo cáo E2E, `node_modules/`, `dist/`, ZIP; chỉ push lên remote do `git setup` cấu hình, không force push, `pull --rebase` khi bị từ chối và dừng khi có conflict.

## 4.19.0 - 2026-10-01

- Cập nhật `cogover-custom-module` 1.17.0 theo Dev CLI 0.21.0: nhóm lệnh `git` lưu source của Project backend hoặc frontend trên Git server của Workspace (`https://{WORKSPACE_DOMAIN}/git/`). `git setup [--remote <name>] [--no-remote] [--no-create]` chạy một lần trong thư mục có `cogover.json`, dùng cùng Workspace API key với `publish`: tạo repository của Project (`GIT_REPOSITORY_MISSING` với `--no-create`, `GIT_DISABLED` khi Workspace chưa bật Git) và tài khoản Git của người chạy nếu chưa có, tạo access token lưu trong credential store của hệ điều hành, `git init` nhánh `main` khi cần, ghi credential helper vào cấu hình của repository, giữ remote đúng hoặc thêm `origin`, hay `cogover` khi `origin` trỏ nơi khác; không commit, push hay sửa lịch sử. `git token create [--name <name>] [--print-token]`, `git token list`, `git token delete <id> [--yes]` (`--account` cho token của user khác) và `git credential <get|store|erase>` là helper do Git gọi. Cần Git (helper cần Git 2.26 trở lên); token Git chỉ nằm trong credential store, không có fallback `.env`, nên với npm 12 trở lên cài CLI bằng `npm install --global @cogover/dev-cli --allow-scripts=keytar`, thiếu credential store thì `git setup` dừng; hiện chỉ SuperAdmin quản lý tài khoản Git, repository và token, mọi thành viên đã đăng nhập xem được tài khoản Git của chính mình.
- Backend API Reference và Frontend API Reference dựng lại từ bản tiếng Việt ngày 2026-10-01 theo cách của 4.17.0 (file ID mẫu thay bằng `<PRIVATE_ZIP_FILE_ID>`), lần này đưa vào mục Git repository mà 4.18.0 để ngoài snapshot: tổng quan Git, object tài khoản Git, liệt kê tài khoản và thành viên Workspace, tạo, khoá, mở khoá, xoá tài khoản Git (`/api/v1/ts-projects/git/...`, service `4`), object repository, liệt kê, tạo, archive, xoá repository trong giới hạn `repositoryLimit`, quyền `read`/`write`/`admin` trên repository, access token (hai quyền cố định, tối đa 20 token mỗi tài khoản, giá trị chỉ trả một lần), dùng Git over HTTPS, phiên thao tác dưới danh nghĩa user khác chỉ đọc (`IMPERSONATION_NOT_ALLOWED`) và bảng mã lỗi Git; repository của module (field `git` với `LINKED`/`NONE`/`DISABLED` trên mọi project object, `createGitRepository` mặc định `true` khi tạo module, `git.error` khi tạo repository lỗi nhưng module vẫn được tạo, `POST /api/v1/ts-projects/{projectId}/git/repository` và `/git/repository/unlink`, cùng hai route tương ứng dưới `/api/v1/ts-projects/frontend/{projectId}`, repository được archive khi xoá module). Frontend API Reference đồng thời đưa vào các thay đổi trước đó chưa có trong snapshot: giới hạn kích thước ZIP frontend (80 MiB, 2.048 entry, 20 MiB mỗi file) cùng bảng `buildErrorMessage`, `file_id` phải là ZIP private của chính Workspace. Dữ liệu mẫu của mục Git dùng giá trị tổng hợp: organization `example`, username `jane.doe-example`/`admin-example`, account ID `AC00000000101`/`AC00000000100`, personnel ID `PE000000000101`, URL repository dạng `https://{WORKSPACE_DOMAIN}/git/example/<repository>`.
- Backend quick start thêm mục 10 và Frontend quick start thêm mục 6 Lưu mã nguồn trên Git server của Workspace (snapshot ngày 2026-10-01): `cogover-dev git setup`, remote `cogover` khi project clone từ starter GitHub, `--allow-scripts=keytar`, push không publish version. `cli-session-and-delivery.md` thêm lệnh `git` từ CLI 0.21.0 vào câu phiên bản, lệnh cài đặt kèm `--allow-scripts=keytar`, dòng credential của `git setup`/`git token` và mục Lưu source trên Git server của Workspace (remote, quyền SuperAdmin, token chỉ trong credential store, `--print-token` chỉ khi người dùng thực sự cần, push không thay publish/activate); đồng thời thay câu cũ "CLI giới hạn ZIP upload 10 MiB" bằng giới hạn hiện hành CLI kiểm tra trước khi upload (backend ZIP 20 MiB, 512 entry, 5 MiB mỗi file; frontend 80 MiB, 2.048 entry, 20 MiB mỗi file; `WORKSPACE_UPLOAD_TOO_LARGE` khi Workspace giới hạn upload thấp hơn).
- `SKILL.md` của `cogover-custom-module`: bảng tài liệu theo nhánh thêm hàng lưu source trên Git server và quản lý repository/tài khoản Git/token; câu snapshot nêu Backend quick start, Frontend quick start, Backend API Reference và Frontend API Reference ngày `2026-10-01` cùng lệnh `git` từ Dev CLI `0.21.0`; bước 4 nêu `createGitRepository` mặc định `true` và `git.error`; bước 7 nêu điều kiện của `cogover-dev git ...` (CLI `0.21.0`, Git, credential store với `--allow-scripts=keytar` trên npm 12 trở lên, SuperAdmin để tạo tài khoản, repository, token); bước 10 thêm quy tắc tuỳ chọn lưu source trên Git server của Workspace khi người dùng muốn (chạy `git setup` trong thư mục của từng Project, commit, push lên remote lệnh in ra, bàn giao URL repository, không thay publish/activate, không đưa token vào output, file hay commit).

## 4.18.0 - 2026-09-30

- Cập nhật `cogover-custom-module` 1.16.0 theo `@cogover/sdk` 0.15.0 và Dev CLI 0.20.0: Custom Module Action (`defineAction` với `key`, `label`, `description` bắt buộc khi mở cho agent, `exposeTo` `process`/`agent`, `effect` `read` chỉ đọc hoặc `write`, `timeoutMs` 1.000–8.000; schema builder `s` không có `pattern`, lồng tối đa 3 cấp, 50 property, input + output tối đa 16 KiB; named export `actions` tối đa 50; context `action.runId` và `invocation.source` với `runAs` của node Process hoặc `initiatorPersonnelId` của agent; kiểm tra input/output theo schema, lời gọi lặp cùng `runId` trả kết quả đã lưu 7 ngày, bên gọi chỉ nhận mã lỗi và thông báo cố định) và khởi chạy Process/AI Agent từ code (`processes.start`/`get` với job `onComplete`, `agents.start`/`get` với job `onResult`, `idempotencyKey` gắn với danh tính, `RetryableError` có `writesMayHaveCompleted`, tối đa 20 `processes.start` và 5 `agents.start` mỗi lần thực thi, 1.000 Process mỗi ngày mỗi project, agent lồng tối đa 3 cấp, ngân sách tự động hoá `MAX_HOP_EXCEEDED`). SDK API reference và SDK usage guide dựng lại từ các trang tiếng Việt của SDK 0.15.0 theo cách của 4.17.0, thêm hai mục Custom Module Action và Process và AI Agent sau Cơ cấu tổ chức. Backend API Reference dựng lại từ bản tiếng Việt ngày 2026-09-30: route danh mục `GET /api/v1/ts-projects/actions?consumer=process|agent` và route chi tiết (mọi thành viên đang hoạt động, service `4`), `ACTION_MANIFEST_INVALID`, mã lỗi bên gọi nhận, mục `processes`/`agents` của identity policy (`processInfoIds`, `agentIds`, `allowSystem`, `maxRunsPerDay`, `allowAutoApprove`), `enqueuedBy` `action:<key>`, `process:<instanceId>`, `agent:<runId>`; không đưa mục Git repository vào snapshot này. `cli-session-and-delivery.md` nêu CLI 0.20.0 xếp `processes.start`/`agents.start` là thao tác ghi, trần 20/5 mỗi lần gọi và `NOT_SUPPORTED` cho `onComplete`/`onResult` trên local.
- `SKILL.md` của `cogover-custom-module`: bảng chọn loại module, bảng tài liệu theo nhánh (hai hàng mới, điều kiện SDK `0.15.0`/CLI `0.20.0`) và bảng chọn capability backend (hai dòng Custom Module Action, khởi chạy Process/AI Agent; before-change không có `processes`/`agents`); sub-agent AI Agent mới dùng `$agent-builder`, sub-agent Process gồm node Custom Module Action; bước 1 chốt contract action và lần khởi chạy; bước 3 thay hướng dẫn cũ "chưa có cơ chế Process gọi backend" bằng node Custom Module Action và tool `CUSTOM_MODULE`, không nối bằng Send HTTP Request/HTTP tool; bước 5 mục `processes`/`agents`, `allowInternalSystem` cho node `SYSTEM`, kiểm tra `initiatorPersonnelId` khi agent chạy bằng danh tính cố định, policy hợp lệ gồm `fetch`, `processes`, `agents`; bước 7–8 export `actions`, quy tắc code action (effect, schema, output cho kết quả dự kiến, idempotent theo `runId`, danh tính) và `processes`/`agents`, kiểm thử local; bước 9 manifest action, tác động của activate lên node/tool đang dùng, kiểm thử qua Process và AI Agent thật; bước 10 bàn giao bảng action và lần khởi chạy.
- Cập nhật `process-creator` 1.5.0: thêm `nodes/custom-module-action-task.md` (node `CUSTOM_MODULE_ACTION`, `renderKey` `CUSTOM_MODULE_ACTION_TASK`, `bpmn2:sendTask` + `elEx:customModuleActionTask`; `actions[].data` gồm `projectSlug`, `actionKey`, `inputs[]` ActionValue và cách ép kiểu theo schema, `runAs` `PROCESS_STARTER`/`PERSONNEL`/`SYSTEM` và ràng buộc với Scheduled/Triggered/webhook, `continueOnFailure`, snapshot `inputSchema`/`outputSchema` lấy từ danh mục action; output `$action.<slug>.output` gồm `status`, `result`, `errorCode`, `errorMessage`, `runId`, `durationMs`; mã validate `70`–`76` và `28`, kiểm tra lại khi xuất bản, lỗi lúc chạy, kịch bản kiểm thử) và mẫu `samples/sample_custom_module_action.json` (chưa chạy trên Workspace). `SKILL.md` thêm node vào bảng thu thập thông tin, bảng node, support matrix và file tham khảo; `normal-flow.md` thêm mục Normal Flow do Custom Backend Module khởi chạy bằng `processes.start` (Process ID, biến input/output, lượt chạy không có người khởi tạo); `runtime-validation.md` thêm tiêu chí PASS.
- Cập nhật `agent-builder` 1.3.0: `tools.md` thêm category `CUSTOM_MODULE`/`INVOKE_ACTION` (chọn action từ danh mục `consumer=agent`, `config` `projectSlug`/`actionKey` và `effect` do server đặt, `description` được để trống để Agent đọc mô tả action, không dùng `parameters`, `requiresApproval` mặc định theo `effect` và vẫn bắt phê duyệt khi action đổi sang `write`, lỗi `4020`/`4021`, `4047` `CUSTOM_MODULE_ACTION_NOT_FOUND`, HTTP 503 `CUSTOM_MODULE_ACTION_UNAVAILABLE`, danh tính chạy và `initiatorPersonnelId`, kết quả và mã lỗi Agent nhận, kiểm thử, Agent do module khởi chạy bằng `agents.start`); `config-api.md` bổ sung mã lỗi; `api-gaps.md` nêu Tool `CUSTOM_MODULE` là phương án khi cần tham số có schema; `SKILL.md` hướng dẫn chọn Tool này ở bước 5, phân quyền và kiểm thử.

## 4.17.0 - 2026-09-29

- Cập nhật `cogover-custom-module` 1.15.0 theo `@cogover/sdk` 0.14.0 và Dev CLI 0.19.0: ngân sách của một lần thực thi (mặc định HTTP route và trigger after-change 100 capability call, 200 lời gọi cục bộ gồm `crypto` và `org` không có `withDisplay`, 10.000 record đọc, 10.000 record ghi; trigger before-change 20, 50, 4.000, không ghi; background job 1.000, 1.000, 50.000, 50.000; `records.get` tính 1, `getMany` số ID, `list` theo `limit`, `expandLookups` tính record liên kết, `records.aggregate` không tính; lời gọi có thể vượt ngân sách ném `RateLimitError` có `details.budget`/`limit`/`used`/`requested` mà không được gửi, sau 1.000 lời gọi bị từ chối lần thực thi bị kết thúc; capability call chạy lần lượt kể cả với `Promise.all`) và `limits.usage()`/`ctx.limits` (`LimitsApi`, `LimitUsage`, `LimitCounter`, `CAPABILITY_UNAVAILABLE` ngoài handler). SDK API reference dựng lại từ các trang tiếng Việt của SDK 0.14.0 theo cách của 4.14.0 (ghép theo thứ tự cũ, mục Đọc giới hạn trong code đặt sau Giới hạn của một lần thực thi, link giữa các trang đổi sang anchor trong file, ID role và UUID mẫu thay bằng giá trị tổng hợp); SDK usage guide dựng lại (mục Quyền và giới hạn). Backend API Reference dựng lại toàn bộ từ bản tiếng Việt hiện hành (file ID mẫu thay bằng `<PRIVATE_ZIP_FILE_ID>`): preview trả `usage`, `operations` và `durationMs` cả khi lỗi, lần chạy job có `durationMs`/`usage` của lần thử gần nhất; đồng thời đưa vào các thay đổi trước đó chưa có trong snapshot: mục `fetch` của identity policy duyệt origin HTTPS trên port khác 443, giới hạn kích thước ZIP/source/bundle cùng bảng `buildErrorCode` và `buildErrorMessage`, trạng thái policy khi lưu/activate/disable, giới hạn giá trị secret/credential và `allowedHosts` có port, `url` của inbound access là path tương đối không kèm `routePrefix`, cập nhật HMAC theo kiểu gộp, bảng `lastErrorCode` và `actorPersonnelId` của lần chạy job, enqueue qua management API chạy dưới danh tính Super Admin gọi, `timeoutMs`/`maxAttempts` của lịch, response lỗi khi gọi module (`405`, `409`, `Content-Type`, lỗi `500` không kèm chi tiết).
- `SKILL.md`: bảng tài liệu theo nhánh thêm hàng thiết kế theo ngân sách (Giới hạn của một lần thực thi, Đọc giới hạn trong code, preview `usage`/`operations`, `usage` của lần chạy job, chạy local); điều kiện phiên bản nêu ngân sách và `limits` từ SDK `0.14.0`, áp ngân sách khi chạy local và `durationMs`/`usage` trong `jobs runs` từ Dev CLI `0.19.0`, snapshot Backend API Reference ngày `2026-09-29`; bảng chọn capability backend thêm dòng ngân sách của lần thực thi, route nêu ngân sách route, đọc record tính ngân sách record đọc, `records.aggregate` không tính, `org` có `withDisplay` là capability call; bước 1 ước lượng ngân sách theo khối lượng dữ liệu lớn nhất; bước 7 điều kiện SDK/CLI; bước 8 quy tắc code (số tổng bằng `records.aggregate`/saved report, job chia trang bàn giao trước khi hết ngân sách bằng `limits.usage()`, không chờ, không bắt rồi gọi tiếp, không đổi `RateLimitError` có `details.budget` thành `RetryableError`, chỉ `429` không có `details.budget` và hạn mức theo giờ mới thử lại sau, giữ `code`/`details` thay vì thông báo chung, `CAPABILITY_UNAVAILABLE` ngoài handler), `crypto` tính lời gọi cục bộ thay cho capability call, test khối lượng lớn, chạy local với `--no-enforce-limits` để đo; bước 9 đo `usage`/`operations` bằng preview và `durationMs`/`usage` của job run; bước 10 bàn giao mức dùng ngân sách. `cli-session-and-delivery.md` mô tả áp ngân sách khi chạy local (khác biệt với Cogover, `--no-enforce-limits`); `report-data-reuse.md` bỏ con số cũ "route tối đa 20" và nêu ngân sách record đọc; `batch-writes-and-checkpoints.md` phân biệt `RateLimitError` có `details.budget` với HTTP `422` chung và cách định vị lời gọi chạm giới hạn.
- Background job quick start theo bản tài liệu mới (ngày `2026-09-29`): hàng sự cố `RateLimitError` phân biệt lỗi có `details.budget` (lần chạy đã hết một ngân sách, xử lý ít record hơn mỗi lần chạy và tiếp tục ở lần chạy mới, retry chạm lại đúng ngân sách đó) với lỗi không có `details.budget` (giảm số enqueue, tối đa 50, hoặc chờ hàng đợi). Sửa `SKILL.md` (bảng chọn capability backend, bước 3, bước 5, bước 9) theo SDK API reference, Backend API Reference và Background job quick start: run do quản trị viên enqueue qua CLI hoặc management API chạy dưới danh tính Super Admin đứng sau Workspace API key hoặc phiên đã gọi (`enqueuedBy: "management"`, `actorPersonnelId`), không phải danh tính system, nên không cần `allowInternalSystem` và không chứng minh policy cho run theo lịch hoặc từ webhook; chỉ run theo lịch và run từ inbound webhook chạy danh tính system.

## 4.16.0 - 2026-09-29

- Report API bằng phiên Web App chuyển từ `POST /api/v1/report-server` (`x-req-type: 6`) sang `POST /api/v1/report` với `x-req-type: 9`: response `{r, msg, data}` ở root, không còn envelope `{serviceVersion, service, id, type, body}`. `/api/v1/report-server` nhận `x-req-type: 9` nhưng vẫn bọc `body`. Trước khi đổi đã chạy đủ 27 service được ghi trong skill (`200`–`246`, gồm tạo/sửa/xoá trên Report Type và saved report thử rồi dọn) trên cả hai path: cùng `r`, `msg`, dữ liệu và trạng thái đọc lại; chỉ khác lớp proxy (envelope, lỗi phiên HTTP `401` kèm `x-proxy-error: 1` thay cho HTTP `403`, body không phải JSON object trả HTTP `400`).
- Cập nhật `report-builder` 1.2.0: `SKILL.md` và `api-contract.md` mục Gọi bằng phiên Web App dùng `/api/v1/report`, `x-req-type: 9`; lỗi nghiệp vụ vẫn trả HTTP `200` với `r != 0` (`404` Report Type không tồn tại, `5000` saved report không tồn tại, `5001` sai service); service `200` không có `setting: true` trả `r: 32` với HTTP `200` qua phiên Web App. Sửa contract theo response thực tế (kiểm chứng trên cả Public API và phiên Web App): service `231` cần ít nhất một relation, `relations: []` kể cả khi có `src_object_id` trả `r: 4` `Relations are required` (validator của `scripts/report_api.py` chặn trường hợp này); service `239` trả `data.exists` với `msg: "Failed"` kể cả khi `r: 0`; sau `202` backend tự tạo một section cho mỗi object trong graph và report field cho mọi field của các object đó (gồm `workspace_id`, `object_type`), nên `227` chỉ dùng cho field còn thiếu, field đã có trả `r: -1` `already exists`; `211`/`222` phân trang, mặc định 50 dòng, đọc đủ bằng `size` hoặc `page` từ `1`.
- Cập nhật `cogover-custom-module` 1.14.0: `report-data-reuse.md`, `SKILL.md` và `full-stack-integration.md` gọi báo cáo bằng phiên người dùng cuối qua `/api/v1/report`, `x-req-type: 9`, kiểm tra `r` ở root; ví dụ TSX dùng `SuccessResponse` và `REQUEST_TYPE.TS_PROJECT` (giá trị `9`, template chưa có hằng số riêng cho Report) thay cho `SuccessServiceResponse`/`REQUEST_TYPE.REVERSE_PROXY`; lỗi phiên nhận biết bằng HTTP `401` kèm `x-proxy-error: 1`.

## 4.15.0 - 2026-09-29

- Chuyển các endpoint Web App trả kết quả trực tiếp sang reverse proxy `x-req-type: 9` thay cho `6`: response là `{r, msg, data, meta}` ở root, không còn envelope `{serviceVersion, service, id, type, body}`. Đã chạy thử request chỉ đọc bằng `x-req-type: 9` và đối chiếu với `6` trước khi sửa.
- Cập nhật `agent-builder` 1.2.0: `config-api.md` gửi `x-req-type: 9` tới `/api/v1/config-server`, đọc `r`, `msg`, `data`, `meta` ở root; lỗi cũng ở root và có thể kèm HTTP `400` (`5001` sai `x-req-service`, `5000` payload sai kiểu, `19000` phiên/CSRF không hợp lệ). `data-rag.md` đổi các thao tác Data/RAG sang type `9`; `chat-testing.md` bỏ câu so sánh với envelope `body` cũ.
- Cập nhật `dashboard-builder` 1.1.0: `api-contract.md` gửi `x-req-type: 9` tới `/api/v1/dashboard-server`, ví dụ response ở root và bảng HTTP status/`r` đã quan sát (thành công `200`/`r: 0`, service không tồn tại `500`/`5001`, filter field không tồn tại `500`/`5000`, `AuthToken` không hợp lệ `401`/`r: 2` kèm `x-proxy-error: 1`, cookie/CSRF sai `400`/`19000`); đối chiếu component theo `chartId`. `SKILL.md` kiểm tra HTTP status và `r` ở root. `scripts/dashboard_api.py` gửi header `9`, đọc `r` ở root (vẫn nhận envelope cũ làm dự phòng) và ghi rõ `x-proxy-error: 1` trong thông báo lỗi.
- Cập nhật `process-creator` 1.4.0: cả `/api/v1/workflow` (kích hoạt, xuất bản, version, đọc lượt chạy, form User Task, việc cần làm) và `/api/v1/run-workflow-server` (tạo lượt chạy, submit, rollback, đổi trạng thái, xoá, giá trị resource) gửi `x-req-type: 9` thay cho `1`/`6`, đọc `r`, `msg`, `data`, `meta` ở root (`data.instanceId` khi tạo lượt chạy, `meta.errors[]` khi lưu version, `data[]` với `r` từng phần tử khi đổi trạng thái/xoá hoặc đọc giá trị resource); mẫu curl dùng `x-req-type: 9`. Ghi lỗi đã quan sát: `r: 410` kèm HTTP 403 (thay cho `_httpStatusCode`), `5001` sai `x-req-service` (HTTP 200 ở `/api/v1/workflow`, HTTP 400 ở run-workflow-server), `400` body không phải một JSON object.
- Giữ nguyên `x-req-type: 6` cho `/api/v1/report-server` trong `report-builder` và `cogover-custom-module`: endpoint này nhận `x-req-type: 9` nhưng vẫn trả envelope `body` (chỉ đổi `type` thành `9`).

## 4.14.1 - 2026-09-29

- Cập nhật `cogover-custom-module` 1.13.1 theo tài liệu `@cogover/sdk` 0.13.0 đã chốt: dựng lại SDK API reference và SDK usage guide. Identity policy chỉ giới hạn field khi đọc qua `data.asUser()`/`data.asSystem()`; lệnh đọc và `records.aggregate` qua `data.object()` không cần policy, theo quyền của danh tính đang dùng; `"*"` là mọi field danh tính đó được đọc. Development Session local của `cogover-dev run` không nhóm được bằng `records.aggregate`. `count`/`countDistinct` nhận field số, ngày, lựa chọn, `boolean`, `lookup_normal`, text, `email`, `phone`, `auto_number`, không nhận `reference`, `file`, `url`, `formula`, `rollup_summary`. `expandLookups` bị từ chối có `details.objectSlug`/`details.fieldSlug`. Phải sinh lại `workspace.d.ts` tạo trước 0.13.0.
- Thêm `references/read-records-efficiently.md` (hướng dẫn Đọc record hiệu quả: chọn `fields`, `expandLookups`, `records.aggregate` có và không nhóm, nâng project lên 0.13.0, xử lý lookup `name` rỗng). `SKILL.md` trỏ tới bài này ở bảng tài liệu theo nhánh và quy tắc đọc record của bước 8. Sửa hai câu trong `SKILL.md` và `report-data-reuse.md` về `"*"`, về policy cho field của aggregate và về loại field của `count`.

## 4.14.0 - 2026-09-29

- Cập nhật `cogover-custom-module` 1.13.0 theo `@cogover/sdk` 0.13.0: `records.get`/`getMany`/`list` bắt buộc `fields` (danh sách slug hoặc `"*"` là mọi field danh tính gọi và identity policy được đọc; thiếu thì `ValidationError` `fields is required: pass field slugs or "*" (@cogover/sdk 0.13.0+)`, version publish bằng SDK cũ đọc không có `fields` cũng bị từ chối), kiểu kết quả thu hẹp theo field đã chọn, lookup không mở rộng trả `name: ""` (field `reference` vẫn có tên) và `system.createdBy.name` là `""`; `expandLookups` (`true` hoặc chọn field theo từng lookup) đọc record đích một cấp, tối đa 1.000 record, kiểm quyền theo danh tính gọi và tốn thêm lượt đọc; `records.aggregate` (count, countDistinct xấp xỉ, sum, avg, min, max; `groupBy` 1–3 field kiểu choice, boolean, `lookup_normal`, ngày, số, tối đa 5.000 nhóm, `truncated`; `asUser()` và `data.object()` chạy dưới danh tính người dùng khác người gọi HTTP (trigger cho thay đổi do người dùng, job có người dùng, Development Session) không group và chỉ có `count` trên `id`, metric trên field số; dữ liệu trễ khoảng 1 giây); khi mở rộng, `createdBy.name` là field `name` của record nhân sự, tên hiển thị lấy bằng `org.personnel.get` với `withDisplay: true`; `new`/`old` của record trigger vẫn có tên lookup; typecheck cần TypeScript từ 5.0. SDK API reference và SDK usage guide dựng lại từ tài liệu tiếng Việt của SDK 0.13.0 (API reference ghép các trang theo thứ tự cũ, link giữa các trang đổi sang anchor trong file; usage guide thêm mục Chọn field cần đọc, Đọc record liên kết, Đếm và tính tổng record), đồng thời cập nhật các thay đổi của 0.12.1/0.12.2 còn thiếu.
- `SKILL.md`: quy tắc luôn truyền `fields` tối thiểu, `"*"` chỉ khi thực sự cần, `expandLookups` chỉ khi cần tên/field record đích và chỉ cho đúng lookup, không dựa vào tên lookup hay `createdBy.name` khi không mở rộng, số liệu đơn giản trên một Object dùng `records.aggregate` thay vì quét record; bảng tài liệu theo nhánh thêm hàng đọc record, bảng chọn capability backend thêm hai dòng đọc record và `records.aggregate`; bước 1, 1A chốt nguồn số liệu gồm `records.aggregate`; bước 7 điều kiện SDK 0.13.0 và TypeScript 5.0, cách nâng project cũ (sinh lại `workspace.d.ts` vì generator 0.13.0 `import type` `RecordReference`/`FileValue`/`UrlValue`, file cũ lỗi hoặc thành `any` khi `skipLibCheck`); bước 8 quy tắc code đọc record và trigger đọc `getMany` với `fields` tối thiểu. `report-data-reuse.md`: mục mới chọn `records.aggregate` hay saved report (một Object, điều kiện động của script, tối đa 5.000 nhóm, trễ khoảng 1 giây, chạy dưới danh tính gọi so với nhiều Object/join, nhóm theo kỳ, formula, dashboard dùng chung, người dùng cấu hình), giới hạn theo danh tính (nhóm trong trigger/job có người dùng qua `data.asSystem()`, kiểm thử nhóm trên version đã publish vì Development Session không nhóm được), backend cần số liệu để quyết định thì xét `records.aggregate` trước các phương án cũ, kiểm thử và bàn giao chỉ số tính bằng aggregate. Quick start backend thêm quy tắc `fields` và `createdBy` trong response mẫu; Record trigger quick start nêu lookup trong `new`/`old` có tên và runner local trả lookup `name: ""`; `batch-writes-and-checkpoints.md` đọc bằng `getMany`/`list` với `fields` cần dùng.

## 4.13.0 - 2026-09-25

- Cập nhật `cogover-custom-module` 1.12.0: báo cáo, dashboard, KPI hoặc số liệu tổng hợp từ một hoặc nhiều Object phải kiểm tra bằng `$report-builder` trước; báo cáo tính được thì agent đọc `$report-builder` để xây hoặc tái sử dụng saved report và đặt ACL theo đối tượng dùng module, module đọc kết quả báo cáo bằng phiên của người dùng cuối thay vì quét record (chỉ quét record khi báo cáo không biểu diễn được, kèm lý do; chỉ cần bảng/biểu đồ chuẩn thì dùng `$dashboard-builder`). Thêm `references/report-data-reuse.md`: bảng giới hạn báo cáo, bước 2B xây báo cáo và phân quyền (ACL Report Type/saved report theo role, phòng ban, vị trí; quyền View Object nguồn; kiểm chứng bằng persona trong/ngoài ACL), frontend gọi `/api/v1/report-server` service `200` với `setting: true` bằng phiên người dùng (code mẫu cho template và single page app), bảng chọn nơi gọi theo loại module; backend chưa gọi được báo cáo bằng phiên người dùng cuối nên nêu các phương án khi backend cần số liệu để ra quyết định.
- Thêm yêu cầu E2E frontend bằng sub-agent độc lập: `references/frontend-e2e-testing.md` (tách khỏi sub-agent Frontend/Backend, test hộp đen từ tiêu chí nghiệm thu, script tái chạy được như Playwright, tạo phiên trình duyệt test bằng `$cogover-api-auth` qua `POST /bapi/v1/auth-token` khi người dùng không cung cấp tài khoản, persona theo `$user-permission`, bảo vệ cookie trong trace/HAR, ca kiểm thử theo dạng frontend, thời điểm chạy và báo cáo). `SKILL.md`: bảng sub-agent thêm Báo cáo và E2E frontend; bước 1 khảo sát báo cáo có sẵn, chốt nguồn số liệu, đối tượng xem báo cáo, nơi gọi và kế hoạch E2E; 1A nêu các lựa chọn này; bước 2B mới; bước 7–10 thiết lập, điều kiện PASS, kiểm thử trên Workspace và bàn giao E2E/báo cáo. `full-stack-integration.md`, `get-started-federation-page.md` và `get-started-custom-module.md` trỏ tới hai reference mới.
- Cập nhật `report-builder` 1.1.0: `api-contract.md` thêm mục gọi Report API bằng phiên Web App (`POST /api/v1/report-server`, `x-req-type: 6`, `x-req-service`, body là payload, response bọc `body`, chạy dưới quyền người sở hữu phiên); service `200` không có `setting: true` trả `r: 32` (`Wait for response`) kèm `data.id`, có `setting: true` trả `rows`/`summary`/`total` đồng bộ.

## 4.12.0 - 2026-09-25

- Cập nhật `cogover-custom-module` 1.11.0 theo reverse proxy `x-req-type: 9` của Authorization Server và Dev CLI 0.16.0: mọi request `/api/v1/ts-projects/...` (production service `3`, quản lý `4`, preview `6`) gửi `x-req-type: 9` thay cho `6`; response là nguyên HTTP status, header và body của Runtime, không còn transport envelope `{serviceVersion, service, id, type, body}`, nên production trả giống local (status khác `200` đi qua cả với body text/bytes/mảng/rỗng); lỗi do chính Authorization Server sinh ra có header `x-proxy-error: 1` và body `{"r", "msg"}`; body request hỗ trợ `Content-Encoding: gzip`, response lớn có thể nén gzip khi gửi `Accept-Encoding: gzip`. Backend/Frontend API Reference thêm đoạn contract response; quick start backend, background job, crypto, secret và cơ cấu tổ chức đổi header và bỏ `jq '.body'`/ví dụ envelope; `cli-session-and-delivery.md` và `full-stack-integration.md` bỏ quy tắc unwrap envelope, kiểm tra lỗi theo HTTP status, `code` và `x-proxy-error`; frontend theo `custom-frontend-module-template` dùng `createServiceHeader({ service: 3, type: REQUEST_TYPE.TS_PROJECT })`, đọc thẳng `response.data` và nhận biết lỗi proxy bằng `isProxyError`; CLI 0.16.0 dùng `x-req-type: 9`.

## 4.11.0 - 2026-09-24

- Cập nhật `cogover-custom-module` 1.10.0 theo `@cogover/sdk` 0.12.0 và Dev CLI 0.15.0: bổ sung đọc cơ cấu tổ chức (`org`, SDK 0.11.0: `me`, `personnel.get`/`getMany`/`managerChain`, `departments.get`/`tree`/`ancestors`/`members`/`managers`/`managerChain`, `positions.list`/`get`/`members`, `isManagerOf`, `isInDepartment`; dữ liệu cấu trúc từ bản cơ cấu đã cache, `withDisplay`/`language` cho tên hiển thị, `level` membership là cấp quản lý, quy tắc dựng chuỗi quản lý với `vacantDepartmentIds`/`truncated`, `ORGANIZATION_UNAVAILABLE`), gửi notification (`notifications.send`: 1–200 personnel, `exclude: ["actor"]`, notification channel, link, sender, bản sao email, không cần grant, 5.000 người nhận mỗi giờ) và email (`email.send`/`email.senders`: hộp thư dùng chung hoặc hộp thư của actor, người nhận theo địa chỉ/personnel/field email, ghi nhận timeline record, đính kèm file field, 500 email mỗi giờ), cả hai có `idempotencyKey` 7 ngày, `DUPLICATE_IN_PROGRESS`, bị từ chối trong trigger before-change và session chỉ đọc. Thêm `get-started-organization-structure.md`; SDK API reference (mục Notification, Email, Cơ cấu tổ chức, context có `notifications`/`email`/`org`, lỗi mới) và SDK usage guide (mục Đọc phòng ban, vị trí và quản lý; Gửi notification và email) lên 0.12.0; Backend API Reference thêm mục `email` của identity policy (`workspaceMailboxIds`, `allowActorMailbox`, `EMAIL_SENDER_NOT_GRANTED`, policy phải có ít nhất một grant); quick start background job và inbound webhook trỏ tới mục contract Identity policy.
- `SKILL.md`: bảng chọn loại module, bảng tài liệu theo nhánh (hàng notification/email và cơ cấu tổ chức, `notification_channel` qua `$object-record`, dữ liệu phòng ban/nhân sự qua `$user-permission`) và điều kiện phiên bản nêu SDK `0.11.0`/`0.12.0`, CLI `0.14.0`/`0.15.0`; bảng chọn capability backend thêm ba dòng; bước 1 chốt contract người nhận, kênh, hộp thư, câu hỏi cơ cấu; bước 3 cho phép trigger after-change và job gửi notification/email, Process giữ luồng có User Task/AI Agent; bước 5 grant `email` và policy hợp lệ cho execution không có người dùng; bước 6–8 key chỉ đọc cho `org`, quy tắc code `org`/notification/email và idempotency, thử local tới người nhận test; bước 9 kiểm thử trên Workspace; bước 10 bàn giao. `cli-session-and-delivery.md`: CLI 0.14.0 đọc `org` local, 0.15.0 xếp notification/email là thao tác ghi, session ghi được gửi tới người thật. Hàng repo mẫu [cogover-sdk-samples](https://github.com/cogover/cogover-sdk-samples) thêm nhóm `org`, notification, email (SDK ghim `0.12.0`; sample notification/email gửi tới người thật, cần notification channel và mục `email` của identity policy).
- Cập nhật `cogover-overview` 1.2.0 theo khả năng hiện tại của Custom Backend Module: bảng Custom Module và Tầng 2 liệt kê HTTP route, record trigger before/after-change, background job/lịch, inbound webhook, secret/credential và crypto, notification/email/push message, cơ cấu tổ chức và role người gọi; thay hướng dẫn cũ "chạy theo sự kiện record hoặc lịch thì phối hợp Process, backend không tự đăng ký trigger hoặc lịch" bằng tiêu chí chọn giữa Custom Backend Module và Process (Process giữ luồng có User Task, chờ giữa các bước, AI Agent, automation tự cấu hình; không dùng cả hai cho cùng quy tắc, lịch hoặc thông báo); mục Thông báo và Tích hợp email thêm `notifications.send`/`email.send` của backend (cùng `notification_channel`, hộp thư được grant trong identity policy); mục Vai trò và phân quyền nêu quy tắc trong code theo cơ cấu tổ chức/role là lớp bổ sung, không thay Data Security.

## 4.10.0 - 2026-09-24

- Cập nhật `cogover-custom-module` 1.9.0 theo `@cogover/sdk` 0.10.0 và Dev CLI 0.14.0: `invocation.user.membership` bổ sung `isSuperAdmin` (người gọi có role Super Admin của Workspace) và `roles` (danh sách `CurrentWorkspaceRole` `{ id, name }` sắp theo tên, không kèm quyền của role). SDK API reference thêm mục "Role của người dùng hiện tại trong Workspace", SDK usage guide thêm mục "Cho phép thao tác theo role trong Workspace": so theo role `id`, chỉ dùng cho quy tắc nghiệp vụ và không thay security rules, trigger/job nhận thay đổi role chậm khoảng một phút, Dev CLI lấy giá trị lúc development session bắt đầu, `user: null` với invocation `system`/`inbound`.
- `SKILL.md`: bảng chọn capability backend thêm dòng quy tắc theo Super Admin/role; bảng tài liệu theo nhánh và điều kiện phiên bản nêu SDK `0.10.0`, CLI `0.14.0`; bước 1 chốt role và role ID trong contract caller; bước 8 quy tắc code (đọc từ context, so theo `id`, xử lý `user: null`, hàm kiểm tra thuần, `403`) và lưu ý local; bước 9 kiểm thử Super Admin/có role/không role bằng caller phù hợp; bước 10 bàn giao quy tắc theo role. `cli-session-and-delivery.md`: CLI 0.14.0 truyền `isSuperAdmin`/`roles` vào script local.

## 4.9.0 - 2026-09-23

- Cập nhật `cogover-custom-module` 1.8.0 theo `@cogover/sdk` 0.9.0: bổ sung mã hoá đối xứng AES (`crypto.aesEncrypt`/`aesDecrypt`, AES-128/192/256, GCM mặc định với IV ngẫu nhiên, tag nối cuối ciphertext hoặc `separateTag`, `aad`, CBC khi bên ngoài bắt buộc), mã hoá/giải mã RSA (`rsaEncrypt`/`rsaDecrypt`, OAEP-SHA256 mặc định, OAEP-SHA1, PKCS1, giới hạn kích thước và mã hoá lai với AES) và ký/xác minh RSA, RSA-PSS, ECDSA (`sign`/`verify`, định dạng `der`/`ieee-p1363`, bảng JWT `RS*`/`PS*`/`ES*`); key PEM hoặc `{ secret: name }` (RSA 2048–4096 bit, EC P-256/P-384/P-521), `DECRYPTION_FAILED` khi giải mã thất bại, `verify` trả `false` với chữ ký sai định dạng. SDK API reference (mục Mã hoá và chữ ký tách Hash/HMAC, Key, AES, RSA, chữ ký, Giới hạn), SDK usage guide (mục Mã hoá, giải mã và ký dữ liệu) và Crypto quick start theo bản tài liệu mới; Backend API Reference thêm `POST /api/v1/ts-projects/inbound/list` liệt kê inbound access toàn workspace.
- `SKILL.md`: bảng chọn capability backend thêm dòng mã hoá/chữ ký; bảng tài liệu theo nhánh và điều kiện phiên bản SDK nêu `0.9.0`; bước 1 chốt thuật toán/mode/padding/encoding với bên kia; bước 6A lưu AES key và private key thành secret OPAQUE (PEM qua `--value-file`); bước 8 quy tắc code và kiểm thử round-trip/tương thích; bước 9 kiểm thử crypto trên Workspace; bước 10 bàn giao thuật toán và secret chứa key.

## 4.8.0 - 2026-09-22

- Cập nhật `cogover-custom-module` 1.7.0 theo `@cogover/sdk` 0.8.0 và Dev CLI 0.13.1: bổ sung background job (`defineJob`, named export `jobs`, `jobs.enqueue` với `delayMs`/`runAt`/`idempotencyKey`, lịch cron năm trường với múi giờ IANA, retry bằng `RetryableError`, ít nhất một lần, danh tính system cho run theo lịch/quản trị viên/webhook), secret và credential (`fetch({ credential })` BEARER/BASIC/HEADER với host được phép, `secrets.get` OPAQUE, `crypto.hmacSha256({ secret })`, giới hạn 20 thao tác/invocation), crypto (`sha256`, `hmacSha256`, `randomBytes`, `randomUUID`, `timingSafeEqual`) và inbound webhook (route `/hooks/`, inbound access KEY/HMAC, `invocation.identity === "inbound"`, `request.rawBody`/`contentType`). Thêm bốn quick start `get-started-background-jobs.md`, `get-started-secrets-and-credentials.md`, `get-started-crypto.md`, `get-started-inbound-webhooks.md`; SDK usage guide và SDK API reference lên 0.8.0 (mục Background job, Secret và credential, Mã hoá và chữ ký, Inbound webhook, `InboundInvocationContext`, before-change từ chối thêm `jobs.enqueue`/`secrets.get`/HMAC bằng secret); Backend API Reference thêm mục Secret, Inbound access, Background job, Theo dõi toàn workspace, Gọi inbound webhook và `triggerManifest` của version.
- `SKILL.md`: thêm mục "Chọn capability backend" (route, trigger before/after-change, background job, credential, secret, crypto, inbound webhook, push message, state/locks: khi nào dùng và giới hạn); bảng tài liệu theo nhánh thêm bốn quick start mới và repo mẫu [cogover-sdk-samples](https://github.com/cogover/cogover-sdk-samples) (mỗi file một route theo nhóm API, trigger/job mẫu, catalog `GET /`); bước 1 chốt contract job/secret/inbound; bước 3 đổi thành chọn record trigger, background job hoặc Process (backend có lịch qua `schedule` của job); bước 5 policy `allowInternalSystem` cho run theo lịch/quản trị viên và lời gọi inbound; bước 6 giới hạn Development Session với secret/job/inbound; bước 6A mới tạo secret/credential (`cogover-dev secrets set`) và inbound access (`cogover-dev inbound create`, key chỉ trả một lần); bước 7 điều kiện SDK 0.8.0/CLI 0.13.1 và export `jobs`; bước 8 quy tắc code job/secret/crypto/inbound và giới hạn máy chủ local; bước 9 validate job manifest, lịch khi activate, kiểm thử job (`cogover-dev jobs`), secret và webhook thật; bước 10 bàn giao bảng job, metadata secret/inbound access không kèm giá trị.
- `cli-session-and-delivery.md`: lệnh `secrets`, `inbound`, `jobs`, `auth logout` (CLI 0.13.1) dùng Workspace API key với quyền SuperAdmin, giá trị qua prompt ẩn/stdin/file, inbound key hiển thị một lần. `batch-writes-and-checkpoints.md`: tiếp tục việc dài bằng background job tự enqueue với cursor thay vì quay lại Process.

## 4.7.0 - 2026-09-21

- Cập nhật `cogover-custom-module` 1.6.0: bổ sung push message của `@cogover/sdk` 0.7.0 (`push.refreshRecords` làm mới record đang mở, `push.toast`, `push.message` ngầm; người nhận `"viewers"` hoặc personnel ID, `exclude: ["actor"]`; best-effort, không thu hồi, một capability call mỗi lời gọi, bị từ chối trong trigger before-change và Development Session chỉ đọc, `PUSH_DISABLED`). SDK usage guide và SDK API reference lên 0.7.0 (mục Push message, `push` trong context script/route/trigger); Record trigger quick start theo bản tài liệu mới nhất (response mẫu `objects/list`, ghi chú số thứ tự version, bỏ mục xử lý sự cố `trigger-runner.test.ts`).
- `SKILL.md`: bảng chọn loại module, bảng tài liệu theo nhánh và điều kiện phiên bản SDK nêu push message; bước 8 thêm quy tắc dùng push (after-change gọi `refreshRecords` sau khi sửa record, giới hạn người nhận khi thử trên local, không suy đoán API lắng nghe phía client); bước 9 xác minh push trên trình duyệt; bước 10 bàn giao nơi gọi/loại message/người nhận.

## 4.6.0 - 2026-09-21

- Cập nhật `cogover-custom-module` 1.5.0: bổ sung record trigger của Custom Backend Module (`@cogover/sdk` 0.6.0, Dev CLI 0.10.0): thêm `get-started-record-trigger.md` (khai báo `defineTrigger` và export `triggers`, chạy trigger local qua `/__cogover/triggers/<key>`, publish/activate, kiểm thử bằng thay đổi bản ghi thật với `r: 70` `BEFORE_CHANGE_TRIGGER_REJECTED`, `meta`/`messages`, `$record`, `503` `BEFORE_CHANGE_TRIGGER_FAILED`, `TRIGGER_MANIFEST_INVALID`); cập nhật SDK usage guide và SDK API reference lên 0.6.0 (mục Record trigger, trigger filter, quy tắc before-change chỉ đọc/fail-closed, after-change best-effort/idempotent/`RetryableError`, `records.getMany`, mã lỗi `RETRYABLE`); Backend quick start thêm `trigger-runner.ts`, `npm test` và lệnh chạy thử trigger local.
- `SKILL.md`: bước 3 đổi thành chọn record trigger (quy tắc áp cho mọi nguồn ghi, trước/sau khi lưu) hay Process (luồng có người tham gia, chờ/hẹn giờ, thông báo, AI Agent, lịch); bước 1 chốt contract từng trigger; bước 2 cho phép trigger before-change gán field chỉ backend ghi qua `writableFields`; bước 5 danh tính handler và `allowInternalSystem`; bước 6–8 điều kiện SDK/CLI, quy tắc code trigger, chạy trigger local; bước 9 validate manifest, phạm vi ảnh hưởng khi activate, kiểm thử bằng bản ghi thật và rollback; bước 10 bàn giao bảng trigger.

## 4.5.6 - 2026-09-16

- Cập nhật `object-info` 1.0.4: mục "Cờ tạo và sửa thủ công" trong `api-object-fields.md`: `creatable` (checkbox Cho phép tạo thủ công) chặn request public tạo record có gửi field, `manual_modify_allow` (checkbox Cho phép sửa thủ công) chặn request public cập nhật chạm field, đều `r: 47`; hai cờ độc lập và không tác động ghi nội bộ (`data.asSystem()`, Process); field chỉ backend ghi đặt `creatable: 0` và `manual_modify_allow: false`; `editable` được đồng bộ theo `manual_modify_allow`; `objects/list` không trả `creatable`. Mặc định khi tạo field gửi thêm `creatable: 1`. Kiểm chứng trên Workspace ngày 2026-09-16.
- Cập nhật `cogover-custom-module` 1.4.4: bước ghi schema tạo field chỉ backend ghi với `creatable: 0` và `manual_modify_allow: false`, không thay bằng security rule `exclude`.

## 4.5.5 - 2026-09-16

- Cập nhật `cogover-custom-module` 1.4.3: production trả đúng HTTP status handler đã chọn (`400`, `404`, `409`, `422`...) như local, body lỗi trong transport envelope có `r` bằng HTTP status và `code`; `cli-session-and-delivery.md` (mục xử lý lỗi) và `batch-writes-and-checkpoints.md` bỏ mô tả cũ về việc production trả HTTP 400 cho mọi lỗi handler hoặc 200 cho custom status. Status khác 200 chỉ đi qua production khi body là một JSON object. Kiểm chứng trên Workspace ngày 2026-09-16.

## 4.5.4 - 2026-09-16

- Cập nhật `object-record` 1.0.4: cấu trúc giá trị field `long_text` phụ thuộc số định dạng bật trong `metaData.text_types` (`1` plain text, `2` rich text HTML, `3` markdown), không phụ thuộc field có WYSIWYG hay không: bật đúng 1 định dạng (kể cả metadata kiểu cũ `rich_text: "Yes"`) thì ghi/đọc chuỗi thuần; bật từ 2 định dạng thì ghi object `{"text_type", "value"}` và đọc về chuỗi JSON phải parse; bỏ trống field từ 2 định dạng gửi `{"text_type":1,"value":null}` và khi đọc coi rỗng cả bốn trường hợp. API không validate cấu trúc nên phải đọc lại giá trị sau khi ghi; không ghi vào field bóng `_hidden_<slug>`. Sửa mục A, bảng kiểu trường, mục tạo kèm ảnh, bảng lỗi và `wysiwyg-long-text-images.md` theo quy tắc này. Kiểm chứng trên Workspace ngày 2026-09-16.
- Cập nhật `object-info` 1.0.3: mô tả `text_type`/`text_types` của `long_text` đủ ba định dạng, ý nghĩa số phần tử `text_types` với giá trị record và metadata kiểu cũ thiếu `text_types`.

## 4.5.3 - 2026-09-16

- Cập nhật `user-permission` 1.1.4: mô tả lại Object Security Rules thành hai cổng độc lập theo họ rule: rule `type: 1` giữ cổng tạo record, rule `type: 2` giữ cổng xem/sửa/xoá; mỗi cổng chỉ chuyển sang mặc định từ chối khi họ rule của nó có rule active, cổng còn lại không đổi (chặn tạo bắt buộc có rule type 1 active; rule View một mình đã khoá sửa/xoá). `filter` của rule type 1 được đánh giá trên dữ liệu gửi lên khi tạo (`conditions: []` là mọi dữ liệu; có điều kiện thì chỉ record thoả điều kiện mới được tạo). Sửa mục mô hình đánh giá quyền, bảng bốn rule, rule giữ chỗ, cảnh báo an toàn khi bật/tắt rule, reference API và ma trận kiểm thử. Kiểm chứng trên Workspace ngày 2026-09-16.

## 4.5.2 - 2026-09-16

- Cập nhật `cogover-custom-module` 1.4.2: mọi request `/api/v1/ts-projects/...` (service `3` production, `4` quản lý, `6` preview) phải gửi `x-req-type: 6` cùng `x-req-service`; thiếu `x-req-type: 6` thì service `4` bị Authorization Server xử lý như logout (`deletedTokens`, thu hồi phiên), service `3` trả `r: 5000`, service `6` trả `r: 5001`. Bổ sung header vào mọi ví dụ HTTP/cURL của hai API reference, quick start backend và `cli-session-and-delivery.md`. Kiểm chứng trên Workspace ngày 2026-09-16. Bước 2A ghi rõ rule Create `type: 1` vẫn gửi `filter` rỗng.
- Cập nhật `user-permission` 1.1.3: mọi payload tạo security rule phải có `filter`, kể cả rule Create `type: 1` và rule giữ chỗ Create (server tạo Filter record kèm rule; thiếu thì `r: 600` bọc 422 `logicType required`). Sửa bảng chọn loại rule, bảng bốn rule, bảng slot giữ chỗ và payload mẫu giữ chỗ Create sang `filter: {"logicType":"AND","logic":"","conditions":[]}`; thêm mã lỗi `600`. Kiểm chứng trên hai Workspace ngày 2026-09-16 (rule giữ chỗ active chặn tạo record trực tiếp `r: 36`).

## 4.5.1 - 2026-09-15

- Cập nhật `cogover-custom-module` 1.4.1: đổi tên `api-reference.md` thành `cogover-sdk-api-reference.md` để phân biệt với hai API reference HTTP; thêm `cogover-sdk-usage-guide.md` (hướng dẫn sử dụng `@cogover/sdk` 0.5.0: bắt đầu nhanh, filter/sort, fetch, state, lock, chọn danh tính, TypeScript config, router) và yêu cầu sub-agent backend đọc trước khi code.

## 4.5.0 - 2026-09-15

- Cập nhật `cogover-custom-module` 1.4.0: Custom Frontend Module có ba dạng single page app, custom component (nhúng layout Object qua item Federation component, thao tác form bằng `formBuilder.execScript`) và Federation Page (trang trong ứng dụng tại `/{APP_SLUG}/c{N}/{PATH}`, gắn được vào menu); thêm `get-started-custom-module.md` với bảng chọn nhanh và câu hỏi xác định dạng.
- Thêm bước 1A: agent trình bày lựa chọn loại module/dạng frontend kèm lý do, phương án thay thế và tác động, chờ người dùng xác nhận rõ ràng trước khi tạo Project, clone template hoặc code; đổi dạng giữa chừng phải xác nhận lại.
- Thêm `get-started-custom-component.md` và `get-started-federation-page.md` (snapshot tài liệu sản phẩm ngày 2026-09-15). Với hai dạng này, sub-agent frontend bắt buộc clone `custom-frontend-module-template` và đọc các skill trong `.agents/skills` của template trước khi code; bước 4, 7–10 và `full-stack-integration.md` bổ sung khởi tạo, kiểm thử local, cấu hình layout/menu, gọi backend qua HTTP client của template và bàn giao theo từng dạng.
- Cập nhật `object-layout` 1.1.0: bổ sung component `federation_component` (item Federation component nhúng custom component của Custom Frontend Module, trường `federationUrl` dạng `{slugSlot}/Components/<Tên>`) vào schema, danh mục component đặc biệt, prefix slug và quy trình "Đưa Federation component vào layout"; schema quan sát từ Layouts V2 `view` trên layout Xem/sửa và đã kiểm chứng `PUT` giữ nguyên component. `cogover-custom-module` bước 9 và quick start custom component trỏ sang quy trình này.

## 4.4.1 - 2026-09-14

- Cập nhật `process-creator` 1.3.1: bổ sung định dạng link một lượt chạy `https://{WORKSPACE_DOMAIN}/process/process-instances/{INSTANCE_ID}?processId={PROCESS_ID}&processInfoId={PROCESS_INFO_ID}` (mục 4.3, `api-process-runtime.md`); báo cáo kiểm thử và `runtime-validation.md` yêu cầu kèm link từng lượt chạy bên cạnh link process và instance ID.

## 4.4.0 - 2026-09-13

- Cập nhật `process-creator` 1.3.0: kích hoạt, xuất bản, bỏ xuất bản, vô hiệu hoá và quản lý version (danh sách, lưu thành version mới, đổi version hiện hành, rollback) hoàn toàn qua Web App API; thêm `api-process-lifecycle.md`.
- Thêm `api-process-runtime.md`: tạo lượt chạy Manual/Normal/Sequence, đọc lượt chạy đang ở node nào và đã qua node nào, đọc và submit form User Task, rollback bước, tạm dừng/tiếp tục/huỷ/xoá lượt chạy, đọc giá trị resource, ma trận chuyển trạng thái và mã lỗi.
- Mục 4.4 ưu tiên tạo version mới thay cho xoá/tạo lại process đã kích hoạt; mục 4.6 chuyển toàn bộ vòng kích hoạt và kiểm thử sang API, bỏ các bước thao tác trên Chrome.
- `runtime-validation.md` thêm bảng kịch bản kiểm thử qua API (đường đi kỳ vọng, nhánh gateway, validate form, rollback, tạm dừng/huỷ, quyền, version, bỏ xuất bản).
- Hợp đồng và mã lỗi đã được chạy thử trên Workspace ngày 2026-09-13 với Manual Flow và Normal Flow; `api-process-builder.md` ghi nhận response có thể được bọc trong envelope `body`.

## 4.3.1 - 2026-09-13

- Cập nhật `agent-builder` 1.1.1: System Prompt chỉ mô tả nghiệp vụ, không nhắc `activate_skill`, CORE/EXTENDED, slug Skill hay tên công cụ hệ thống vì nền tảng tự chèn các hướng dẫn này lúc chạy; mẫu System Prompt bỏ dòng "kích hoạt kỹ năng mở rộng".
- Ma trận test bổ sung kiểm tra Agent không gọi `activate_skill` cho Skill CORE đã nạp sẵn.

## 4.3.0 - 2026-09-11

- Cập nhật `agent-builder` 1.1.0: thực hiện workflow qua API/HTTP/WebSocket; bỏ các nhánh tự chuyển sang trình duyệt.
- Hướng dẫn test nghiệp vụ và duyệt Tool qua API, ghi rõ các contract còn thiếu để người dùng bổ sung; phân biệt giới hạn probe với thiếu API.
- Probe báo thiếu contract tương quan lượt hoặc cần quyết định duyệt, không còn hướng dẫn dùng Chrome.

## 4.2.0 - 2026-09-11

- Thêm `agent-builder` 1.0.0: hướng dẫn cấu hình Agent, model/reasoning, danh tính thực thi, System Prompt, Skill CORE/EXTENDED, Tool, phân quyền và Data/RAG.
- Bổ sung contract Web App API, workflow chuyển đổi/duyệt/index tài liệu và kiểm thử chat qua Chrome/WebSocket. Có probe kết nối với self-test offline; phân biệt kiểm tra cấu hình, transport và nghiệp vụ.
- Cập nhật danh mục song ngữ thành 23 skill.

## 4.1.0 - 2026-09-11

Đợt rà soát toàn bộ 22 skill để gọn hơn, ít token hơn và không trùng lặp; mọi hướng dẫn đặc thù Cogover được giữ nguyên ý.

- Mỗi skill nâng PATCH. Tổng dung lượng `SKILL.md` giảm 44% (663 KB → 375 KB), tổng prose giảm 24%, description trong frontmatter giảm 30% và đều dưới 370 ký tự.
- `cogover-api-auth` là nguồn chung mới cho quản lý credential, chuẩn hoá domain và quy ước request/response/lỗi (`r: 0`, 401/403, tạo lại phiên Web App, đọc lại sau khi ghi); các skill khác chỉ còn một dòng link và ngoại lệ riêng.
- Gộp nội dung trùng chéo skill bằng link: tham chiếu Cogover Scripting dùng bản trong `object-info`; danh mục điều kiện lọc dùng bản trong `object-record` (thêm mục "Dùng trong Process"); `process-creator` xoá hai bản sao.
- Tách nội dung tra cứu dài sang `references/`: `object-layout` (5 file), `process-creator` (5 file), `user-permission` (2), `cogover-overview`, `object-info`, `layout-scripting` (đổi thư mục `reference/` thành `references/`).
- `create-cogover-objects`: workbook mẫu `Objects_for_CRM.xlsx` chuẩn hoá theo spec (đủ 15 dòng thuộc tính đúng thứ tự, Object info ở dòng 18-21, Selective field từ dòng 24) và 33 trường tiền đổi từ `Currency` sang `Decimal`.
- Sửa đúng: giá trị `short_text` trong `object-filter`; cờ `--apply` cho mutation trong `dashboard-builder`; validator `state-transitions` của `build-cogover-app` khớp contract 11 cột; lệnh gọi skill lỗi thời; thuật ngữ nội bộ và ID trông như thật trong tài liệu public.
