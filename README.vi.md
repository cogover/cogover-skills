# Cogover Skills

[English](README.md) | **Tiếng Việt**

Bộ 26 Agent Skills giúp trợ lý AI khảo sát và cấu hình Cogover Workspace, thiết kế dữ liệu, xây quy trình, AI Agent, Callbot, Customer Portal và phát triển Custom Module. Mỗi skill gồm `SKILL.md` cùng tài liệu API, scripts hoặc dữ liệu mẫu cần thiết.

Release hiện tại: xem [VERSION.md](VERSION.md) và [CHANGELOG.md](CHANGELOG.md). Mỗi skill có version riêng trong frontmatter và dưới tiêu đề.

## Chọn skill

| Nhu cầu | Skill |
|---|---|
| Hiểu nền tảng và chọn khả năng phù hợp | [cogover-overview](skills/cogover-overview/SKILL.md) |
| Điều phối dự án App từ yêu cầu đến triển khai | [build-cogover-app](skills/build-cogover-app/SKILL.md) |
| Xác thực API và quản lý credential | [cogover-api-auth](skills/cogover-api-auth/SKILL.md) |
| Xây AI Agent, Skill, Tool, tra cứu kiến thức và kiểm thử hội thoại | [agent-builder](skills/agent-builder/SKILL.md) |
| Xây và kiểm thử Callbot (voice AI) gọi vào/gọi ra | [callbot-builder](skills/callbot-builder/SKILL.md) |
| Thiết lập và dùng AI Assist gợi ý realtime cho tư vấn viên tổng đài | [realtime-agent-assist](skills/realtime-agent-assist/SKILL.md) |
| Xây frontend/backend tùy chỉnh | [cogover-custom-module](skills/cogover-custom-module/SKILL.md) |
| Thiết kế schema bằng Excel | [create-cogover-objects](skills/create-cogover-objects/SKILL.md) |
| Tra cứu và quản lý Object/field/formula | [object-info](skills/object-info/SKILL.md) |
| Đọc/ghi record, file và ảnh rich text | [object-record](skills/object-record/SKILL.md) |
| Gửi Mẫu email tới Liên hệ/Lead | [record-email](skills/record-email/SKILL.md) |
| Bố cục giao diện Object | [object-layout](skills/object-layout/SKILL.md) |
| Script cho logic giao diện | [layout-scripting](skills/layout-scripting/SKILL.md) |
| Button và chuỗi hành động | [object-button](skills/object-button/SKILL.md) |
| Bộ lọc và cột danh sách | [object-filter](skills/object-filter/SKILL.md) |
| Biểu mẫu thu thập dữ liệu bên ngoài | [object-form](skills/object-form/SKILL.md) |
| Cổng khách hàng: khách xem chứng từ, theo dõi yêu cầu hỗ trợ, đặt hàng | [cogover-customer-portal](skills/cogover-customer-portal/SKILL.md) |
| Quy tắc chuyển trạng thái | [object-transition-rule](skills/object-transition-rule/SKILL.md) |
| Path Component hướng dẫn theo giai đoạn | [object-path-component](skills/object-path-component/SKILL.md) |
| Cấu hình lịch sử thay đổi field | [object-history-tracking](skills/object-history-tracking/SKILL.md) |
| Thành viên, cơ cấu nhân sự, role và quyền dữ liệu | [user-permission](skills/user-permission/SKILL.md) |
| Process/BPMN và kiểm thử quy trình | [process-creator](skills/process-creator/SKILL.md) |
| Mẫu Word/Excel/HTML và export | [document-template](skills/document-template/SKILL.md) |
| Report Type và báo cáo | [report-builder](skills/report-builder/SKILL.md) |
| Dashboard và biểu đồ | [dashboard-builder](skills/dashboard-builder/SKILL.md) |
| App và menu | [app-menu-manager](skills/app-menu-manager/SKILL.md) |
| Icon Button và App Menu | [cogover-icon](skills/cogover-icon/SKILL.md) |

## Cài đặt và cập nhật

Cách khuyến nghị là cài bộ skill dưới dạng plugin `cogover`; repository này đồng thời là marketplace cho Claude và Codex. Plugin chứa đủ 26 skill trong thư mục `skills/` và cập nhật theo [VERSION.md](VERSION.md).

| Môi trường | Cài đặt | Cập nhật |
|---|---|---|
| Claude (app) | **Settings → Plugins → + Add → Add marketplace**, nhập `cogover/cogover-skills`, giữ **Sync automatically** bật, bấm **Sync**, rồi cài plugin **cogover** | Tự động khi **Sync automatically** bật |
| Claude Code | `/plugin marketplace add cogover/cogover-skills` rồi `/plugin install cogover@cogover` | `/plugin` → **Marketplaces** → `cogover` → **Enable auto-update**; hoặc `/plugin marketplace update cogover` |
| Codex | `codex plugin marketplace add cogover/cogover-skills` rồi `codex plugin add cogover@cogover` | `codex plugin marketplace upgrade cogover` |

Trên Claude Code, marketplace bên thứ ba **mặc định tắt auto-update**; bật một lần để nhận bản mới. Skill trong plugin có tiền tố `cogover:`, ví dụ `/cogover:object-info` trên Claude Code.

### Cài thủ công

Tải hoặc clone repository này. Mỗi thư mục con của `skills/` chứa `SKILL.md` là một skill; giữ nguyên toàn bộ `references`, `scripts`, `assets` và `agents` đi kèm. Nên cài cả bộ vì các skill tham chiếu chéo và dựa vào cùng contract xác thực.

Với Codex, có thể yêu cầu `$skill-installer` cài các thư mục skill từ URL repository đã public. Hoặc sao chép các thư mục vào vị trí skill được môi trường cấu hình; Codex hỗ trợ `.agents/skills` theo repository và thư mục skill người dùng. Nếu chưa thấy thay đổi, khởi động lại Codex. Xem [hướng dẫn chính thức](https://learn.chatgpt.com/docs/build-skills).

Với agent khác hỗ trợ `SKILL.md`, làm theo cơ chế cài skill của agent đó; cú pháp gọi và công cụ đi kèm có thể khác. Bộ này không tự cài browser, thư viện spreadsheet hay runtime sub-agent.

Khi cập nhật, so sánh version, sao lưu tùy chỉnh riêng rồi thay **toàn bộ từng thư mục skill cùng tên** để không giữ tài nguyên đã bị bỏ. Không trộn hai version cùng tên hoặc ghi đè các skill không thuộc bộ này. Khi gỡ, chỉ xóa các thư mục Cogover đã cài trong bảng trên, không xóa kho skill chung.

## Điều kiện sử dụng

| Khả năng | Khi cần |
|---|---|
| Đọc skill/reference và gọi HTTP | Tất cả thao tác API |
| Workspace HTTPS và credential đúng quyền | Khảo sát hoặc thay đổi Workspace |
| Shell và Python 3.10+ | Scripts API/validator đi kèm, chỉ dùng thư viện chuẩn |
| Đọc/ghi XLSX và kiểm tra nội dung/định dạng | Thiết kế Object, report artifact, document template |
| Trình duyệt có session Workspace, theo dõi download | Kiểm thử document export; kiểm thử frontend |
| Sub-agent và artifact có phạm vi | Các bước điều phối bắt buộc của App/Custom Module |
| Node.js, Cogover Dev CLI và dependencies của starter | Custom Module; đọc tài liệu tương ứng trước khi cài |

Ưu tiên skill spreadsheet/browser của môi trường. Nếu không có skill spreadsheet, dùng công cụ XLSX tương đương và chạy validator. Nếu thiếu browser hoặc sub-agent cần thiết, agent phải báo đúng phần chưa xác minh/thực hiện; không giả lập một kết quả kiểm thử thành công.

## Workspace và xác thực

Nguồn chuẩn: [cogover-api-auth](skills/cogover-api-auth/SKILL.md). Cấu hình origin ví dụ là `https://tennant.cogover.com`. `COGOVER_BASE_URL` và `COGOVER_API_KEY` là tên biến chung; một số ví dụ hỗ trợ tên tương thích được giải thích trong skill auth. Cấp key qua secret store hoặc scoped environment của tiến trình, không dán vào repository hoặc prompt.

| Nhóm API | Xác thực | Phạm vi |
|---|---|---|
| Public API `/bapi/v{N}` | API Key Bearer | Contract và quyền của endpoint được mô tả trong skill |
| Web App API `/api/v{N}` | Phiên Web App gồm cookie và CSRF/XSRF | Dùng khi skill có contract cho chức năng đó; không gửi API Key trực tiếp |

API Key phải có đúng quyền thao tác; không mặc định mọi công việc đều cần Super Admin. Agent đọc trạng thái, xác định phạm vi và tuân thủ cổng duyệt của skill trước thao tác có tác động. HTTP thành công chưa chứng minh thay đổi nghiệp vụ đúng; cần đọc lại và kiểm thử phù hợp.

Version của bộ skill không phải version Cogover server. Khả năng Web App API có thể phụ thuộc phiên bản Workspace. Chỉ dùng endpoint được tài liệu hỗ trợ; khi response không khớp, báo phần contract thiếu thay vì dò source riêng hoặc suy đoán endpoint.

## Bắt đầu

```text
Dùng $cogover-overview giải thích cách quản lý yêu cầu mua hàng trên Cogover.
```

```text
Dùng $object-info liệt kê các field của Object order trên Workspace tôi đã cấu hình.
Chỉ đọc thông tin và nêu những field cần cho báo cáo theo tháng.
```

```text
Dùng $build-cogover-app phân tích yêu cầu quản lý bảo hành, khảo sát Workspace
tôi đã cấu hình và chuẩn bị thiết kế để tôi duyệt trước khi triển khai.
```

## Dữ liệu mẫu và kiểm tra

Các ID và domain ví dụ là dữ liệu tổng hợp, không dùng trực tiếp để gọi Workspace. Resolve lại ID/slug/tài nguyên theo metadata đích. Snapshot response không mặc nhiên là request hợp lệ. Đọc [quy ước mẫu Process](skills/process-creator/samples/README.md) và validator tương ứng.

Từ root repository:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/check_public_release.py
python3 -m unittest discover -s tests
```

Trước public một repo đã có commit, thêm `--history` để kiểm tra nội dung các phiên bản đã lưu trong Git. Bộ kiểm tra này không thay thế kiểm thử API/nghiệp vụ trực tiếp. Xem [CONTRIBUTING.md](CONTRIBUTING.md) và [SECURITY.md](SECURITY.md).

## Giấy phép

Nội dung do dự án cung cấp dùng [MIT](LICENSE), ngoại trừ asset bên thứ ba ghi rõ tại [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Hai SVG hoàn thành giữ license và attribution Font Awesome Free/CC BY 4.0.
