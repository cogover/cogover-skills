# Review và kiểm thử backend bằng sub-agent độc lập

Đọc khi Custom Backend Module có record trigger, background job, Custom Module Action `effect: "write"` hoặc route ghi dữ liệu. Contract nền tảng: [SDK API reference](cogover-sdk-api-reference.md), [Backend API Reference](custom-backend-module-api-reference.md); module ghi số liệu do backend khác duy trì: [Ghi số liệu do backend khác duy trì](batch-writes-and-checkpoints.md#ghi-số-liệu-do-backend-khác-duy-trì). Công cụ, lệnh và tên file bên dưới chỉ minh họa.

Unit test do sub-agent Backend tự viết theo cách hiểu của chính nó nên coverage cao vẫn có thể bỏ sót đường ghi, đua dữ liệu với backend khác hoặc thiếu cơ chế tự phục hồi; review đọc code và kiểm thử trên Workspace độc lập đã phát hiện lỗi như vậy trước khi chạy với dữ liệu thật.

## 1. Tính độc lập

- Agent chính giao một **sub-agent Review backend**, khác sub-agent Backend; agent chính không tự nhận vai này. Phần review code và phần kiểm thử trên Workspace có thể giao một hoặc hai sub-agent, đều khác sub-agent Backend. Không có công cụ sub-agent thì báo rõ yêu cầu review độc lập chưa đáp ứng.
- Gói giao việc: contract và tiêu chí nghiệm thu; thiết kế (bất biến, công thức, bảng trigger/job/route); kết quả khảo sát và spike nếu có; đường dẫn source và commit đã dựng version; version ID đang active; identity policy ở mức metadata; phạm vi dữ liệu test được ghi; lịch dùng chung dữ liệu với agent khác. Chỉ truyền cách truy cập credential an toàn.
- Sub-agent không sửa source ứng dụng, không commit, không publish/activate, không sửa identity policy; script kiểm thử chỉ ghi vào `e2e/` của repository backend (mục 3). Lỗi báo agent chính kèm bằng chứng; agent chính giao sub-agent Backend sửa rồi giao review/kiểm thử lại phần sửa.

## 2. Review code

- Review đúng commit đã dựng version (working tree sạch, ngoài thư mục `e2e/`). Chạy lại typecheck, `npm test` và lệnh coverage; ghi số test, coverage, và báo khi `npm test` không chạy test nghiệp vụ.
- Ghi phạm vi đã kiểm là đúng (công thức, idempotency key, thứ tự khoá, danh tính, field ghi), rồi bảng phát hiện: mức (Cao, Trung bình, Thấp, Thông tin), file:dòng, mô tả, kịch bản lỗi bằng số cụ thể, đề xuất sửa. Phát hiện phụ thuộc hành vi nền tảng chưa đo thì ghi `PLAUSIBLE` kèm cách đo.
- Điểm cần soát:
  - Mọi đường làm đổi giá trị được kiểm soát có trigger: record con làm đổi rollup/formula của record cha, xoá, chuyển trạng thái do Process hoặc backend của App chuẩn ghi (bước 1 mục 5 của skill).
  - Input đọc trước khi lấy khoá rồi dùng để ghi; trigger/job dựa vào rollup/formula vừa đổi; retry gặp bước ghi dở dang; after-change không chạy mà không có đối soát.
  - Before-change đọc tuần tự nhiều Object, không thoát sớm, có thể hết `timeoutMs` và chặn thao tác ghi (fail-closed).
  - Policy rộng hơn thao tác code thực sự làm; ngân sách lần thực thi với khối lượng lớn nhất dự kiến; test còn thiếu cho các ca trên.
  - Tổ chức file theo [Giữ module nạp nhanh](keep-module-fast-to-load.md): trigger/job/action định nghĩa ngoài `src/main.ts`, `src/main.ts` chỉ gom lại, route xử lý bằng hàm ở file riêng; `router.route()` chỉ khi project dùng SDK từ `0.18.0` và Workspace hỗ trợ. Project khai báo `entryPointParts: true` (hoặc dòng `Runs on:` cho thấy chạy bằng phần): rà mọi file theo [checklist](keep-module-fast-to-load.md#42-checklist-rà-soát) để tìm code chạy lúc nạp tác động ra ngoài mà Load profile **không** liệt kê (file trong `requiredModules` đã được đưa vào mọi phần, hành vi giữ nguyên); vi phạm không được phát hiện như vậy có thể làm điểm vào chạy thiếu cấu hình hay quy tắc do file khác đặt lúc nạp, ghi mức Cao khi chạm kiểm tra quyền hoặc dữ liệu ghi.
  - Tương thích [Runtime V2](runtime-v2-compatibility.md): không `Intl`, `toLocaleString`/`toLocaleDateString`/`toLocaleTimeString` hay `localeCompare` (định dạng, sắp xếp bằng hàm của `@cogover/sdk` từ `0.19.0` hoặc bản chép `format.ts`/`compare.ts` theo mục 3, 4); không `Date.now()`, `new Date()`, `Math.random()`, `console` ở top-level, không dựa vào biến top-level để giữ dữ liệu giữa các request; không đọc `error.stack` hay so `error.message` với thông điệp của engine; vòng lặp có giới hạn, văn bản rất lớn xử lý theo đoạn; unit test định dạng và sắp xếp so đúng chuỗi kết quả. Đối chiếu `loadProfile.warnings` của version đã review: mỗi `RUNTIME_V2_*` còn lại là một phát hiện (`RUNTIME_V2_INIT_FAILED` mức Cao), trừ chỗ đã ghi lý do chấp nhận theo mục 10 của reference.
- Review bảo mật do sub-agent Review bảo mật làm theo [Review bảo mật](security-review.md), đo hiệu năng do sub-agent Hiệu năng làm theo [Kiểm thử hiệu năng](performance-testing.md). Phát hiện bảo mật hoặc hiệu năng thấy trong lúc review vẫn ghi vào bảng phát hiện và báo agent chính.

## 3. Kiểm thử end-to-end trên Workspace

- Kiểm thử trên đúng version sẽ bàn giao: version khai báo `entryPointParts` khác version đã kiểm thì chạy lại ca chính (từ chối quyền, trigger before-change, job, action) trên version đó.
- Chạy sau khi version cần kiểm thử đã activate, trên dữ liệu test có marker, bằng script chạy lại được với log máy đọc được và file lưu ID record đã tạo. Script đặt ở `e2e/` của repository backend theo [Bố cục repository](cli-session-and-delivery.md#bố-cục-repository), chạy bằng lệnh riêng (ví dụ `npm run test:e2e`), không nằm trong `npm test` hay coverage; log chạy và file ID record là file cục bộ trong `.gitignore`. Agent chính xem lại script rồi commit. Dữ liệu test theo [Dữ liệu kiểm thử](../../object-record/SKILL.md#dữ-liệu-kiểm-thử) của `$object-record`; snapshot record tổng hợp bị ảnh hưởng trước, giữa và sau.
- Đi luồng như người dùng và hệ thống thật: đổi trạng thái giống thao tác trên giao diện, để Process và backend của App chuẩn chạy thật, submit User Task bằng phiên của người thực hiện. After-change và job: đọc lại sau vài giây, ghi run/job ID cùng giá trị đọc lại.
- Mỗi tiêu chí nghiệm thu có ca thường và ca biên (đúng bằng giới hạn, vượt một đơn vị). Thêm:
  - Chạy lặp: gọi lại cùng route hoặc enqueue lại cùng job, số liệu không đổi lần hai.
  - Đồng thời: nhiều lời gọi song song cùng lúc với trigger, delta chỉ áp một lần.
  - Mọi nguồn ghi (giao diện, API, Process, backend của App chuẩn) không sinh `BEFORE_CHANGE_TRIGGER_FAILED`; số run `FAILED` bằng 0.
  - Route chỉ dành cho Super Admin/role trả `403` với persona không có quyền.
  - Ca bị transition rule hoặc khoá field chặn ghi `BLOCKED`, kèm mã lỗi và cách kiểm chứng gián tiếp.
  - Số, tiền, ngày giờ hoặc danh sách sắp xếp mà module trả về hay ghi vào record: so đúng chuỗi kỳ vọng (dấu phân cách, `\u00a0` trước `₫`, `dd/MM/yyyy`, thứ tự chữ tiếng Việt), vì chạy local thông thường bằng Node.js không lộ khác biệt của [Runtime V2](runtime-v2-compatibility.md#11-kiểm-thử) và `cogover-dev run --runtime-v2` không tái hiện mọi khác biệt.
- Không sửa tay số liệu do module hoặc backend khác duy trì, không xoá record. Ca cần sửa tay để tiếp tục thì dừng và báo agent chính. Ca làm lệch số được đưa về bằng chính đường ghi nghiệp vụ (sửa lại record nguồn) và ghi lại.
- Dọn dẹp và báo phần dư theo bước 9 mục 12 của skill.

## 4. Báo cáo

Gồm: commit/version đã review và kiểm thử; đường dẫn script trong `e2e/` và lệnh chạy; kết quả lệnh; bảng phát hiện; bảng tiêu chí (bước, kỳ vọng, thực tế, run ID, `PASS`/`FAIL`/`BLOCKED`); snapshot record tổng hợp; dọn dẹp và phần dư không hoàn tác; giới hạn (ca chưa thử, đường ghi chưa thử trực tiếp). Sau mỗi version sửa lỗi, thêm mục retest với ca lỗi và ca hồi quy.
