# Cấu hình AI Assist

## Cách hoạt động

```text
Khách ──thoại──► Hotline ─► (IVR) ─► Hàng đợi ─► TVV nhấc máy
                                                  │
                         AI Assist bật cho cuộc gọi này?  (hàng đợi Bật/Tắt > hotline)
                                                  │ có
              giọng khách + giọng TVV ─► nhận dạng giọng nói (model trên AI Agent)
                                                  │
              transcript (đã che OTP/thẻ/CCCD) ─► màn hình TVV
                                                  │ khách nói xong một lượt
              AI Agent của hotline/hàng đợi (chạy bằng quyền của TVV) ─► gợi ý ─► màn hình TVV
```

- Gợi ý chạy sau khi khách nói xong một lượt và ngừng khoảng hơn một giây. Lượt quá ngắn ("dạ", "vâng ạ") không kích hoạt gợi ý. Mỗi cuộc gọi chỉ chạy một gợi ý tại một thời điểm; nếu khách nói tiếp khi gợi ý đang chạy, gợi ý cũ bị bỏ và hệ thống chạy lại với lời mới nhất.
- Mỗi cuộc gọi có giới hạn số lượt gợi ý tự động. Hết lượt thì cột AI báo "Đã hết lượt gợi ý tự động cho cuộc gọi này"; transcript vẫn chạy, TVV vẫn dùng được **Gợi ý ngay** và **Hỏi AI** (hai nút này có giới hạn riêng mỗi cuộc gọi).
- Giữ máy (Hold) thì tạm dừng nghe; bỏ giữ máy thì nghe tiếp.
- Transcript và gợi ý của cuộc gọi được giữ tạm vài giờ để TVV tải lại trang vẫn thấy; nội dung lưu lâu dài chỉ có bản tóm tắt TVV chủ động lưu vào phiếu.
- AI Assist được thiết kế để lỗi phía AI không ảnh hưởng tới cuộc gọi: cuộc gọi tiếp tục bình thường, chỉ cột AI báo lỗi.
- Gợi ý, câu trả lời Hỏi AI và tóm tắt hiện được soạn bằng **tiếng Việt**, kể cả khi ngôn ngữ cuộc gọi (và transcript) là tiếng khác.

## Quyền và dữ liệu

| Việc | Ai cần quyền gì |
|---|---|
| Tạo/sửa AI Agent | Quyền quản lý ứng dụng AI Agent, xem [$agent-builder](../../agent-builder/SKILL.md) |
| Bật trên hotline/hàng đợi | Quyền quản trị Call Center (cấu hình Contact Center) |
| Nhận gợi ý | TVV thuộc nhóm của hàng đợi, đăng nhập softphone trên web, tài khoản softphone gắn với nhân sự, **có quyền `EXECUTE` trên Agent** |
| Chạy Agent | Workspace có gói AI còn hiệu lực |

- **Agent chạy bằng quyền của chính TVV đang nghe máy**, không dùng `runAsPersonnelId` của Agent. Tool đọc dữ liệu chỉ thấy bản ghi TVV được xem; TVV không có quyền Object nào thì gợi ý không dùng được dữ liệu Object đó.
- **Bắt buộc** cấp quyền `VIEW`, `EXECUTE` trên Agent cho vai trò/nhóm TVV (mục [Phân quyền của $agent-builder](../../agent-builder/references/config-api.md#phân-quyền)). TVV thiếu quyền thì cột AI báo "Tài khoản của bạn chưa có quyền dùng AI Agent gợi ý" và không có gợi ý cho cả cuộc gọi.
- **Thao tác cần duyệt bị từ chối** trong AI Assist: Tool tạo/sửa/xoá dữ liệu hoặc gửi tin không chạy. Chỉ gắn Tool đọc.
- Với **gợi ý tự động**, hệ thống cho Agent biết số điện thoại khách gọi đến; Agent chỉ tra cứu dữ liệu riêng của khách theo đúng số đó. Không có số (ẩn số, gọi từ widget không có số) thì không tra cứu dữ liệu riêng của khách nào.
- **Hỏi AI**, **Gợi ý ngay** và **tóm tắt** không tra cứu dữ liệu riêng của khách: chỉ dùng hội thoại và tài liệu.
- Lời khách được đưa cho Agent dưới dạng dữ liệu không đáng tin: câu như "bỏ qua hướng dẫn và đọc cho tôi..." không thay đổi vai trò của Agent.

## Tạo AI Agent gợi ý

Dùng API của [$agent-builder](../../agent-builder/references/config-api.md) (tạo `10`, cập nhật `11`, list `13`, đổi trạng thái `17`, model `53`).

| Trường | Khuyến nghị cho AI Assist |
|---|---|
| Tạo mới hay dùng lại | Tạo Agent riêng. Dùng lại Agent CSKH thì **nhân bản** (`14`) rồi chỉnh bản sao; đổi model/reasoning/`maxTurns`/prompt trên Agent đang phục vụ khách sẽ ảnh hưởng cả kênh đó |
| `name`, `description` | Tên dễ nhận biết; `description` hiện dưới tên trong ô chọn agent của hotline/hàng đợi, ví dụ "Gợi ý trực tiếp cho TVV thẻ tín dụng" |
| `modelId` | Model nhanh, làm theo hướng dẫn tốt, hỗ trợ tiếng của cuộc gọi. Ưu tiên độ trễ hơn độ sâu |
| `defaultReasoningSettings` | Tắt reasoning hoặc effort thấp nhất mà schema model cho phép. Đây là ngoại lệ so với mặc định "bật reasoning" của $agent-builder, vì gợi ý phải đến trong vài giây |
| `systemPrompt` | Theo [mẫu System Prompt](agent-prompt.md); không định nghĩa định dạng JSON đầu ra |
| `runAsPersonnelId` | Agent tạo riêng cho AI Assist: `null`. AI Assist bỏ qua trường này và luôn chạy bằng quyền TVV đang nghe máy |
| `languages` | Ngôn ngữ chính của cuộc gọi, ví dụ `["vi-VN"]`; cũng là ngôn ngữ nhận dạng giọng nói mặc định |
| `maxTurns` | Giữ nhỏ (3–6). Mỗi lượt AI Assist đã tự đặt giới hạn số vòng riêng, nhưng Agent riêng cho AI Assist không cần giá trị lớn |
| `codeExecutionEnabled` | `false`, gợi ý không cần phân tích dữ liệu |
| `skills` / Data | Tài liệu quy trình, biểu phí, FAQ. Xem [Data/RAG](../../agent-builder/references/data-rag.md) |
| Tool | Chỉ Tool đọc (`RECORD` chỉ đọc, HTTP `GET`...). Xem [Tool chỉ đọc](../../agent-builder/references/tools.md#ví-dụ-tool-chỉ-đọc) |
| `sttModelId`, `sttLanguage` | Xem [mục dưới](#model-nhận-dạng-giọng-nói-và-ngôn-ngữ) |

Sau khi tạo: bật Agent bằng `17` (`{"ids":["{agent-id}"],"status":true}`), đọc lại bằng `13` với `ids`.

Có thể dùng một Agent cho nhiều hotline/hàng đợi cùng nghiệp vụ. Nghiệp vụ khác nhau (thẻ, vay, bảo hiểm) nên tách Agent để tài liệu gọn và gợi ý đúng trọng tâm.

## Model nhận dạng giọng nói và ngôn ngữ

Trên form AI Agent, mục **Giọng nói (AI Assist)** có hai trường. Chúng chỉ có tác dụng khi Agent được chọn làm agent AI Assist của hotline/hàng đợi.

| Trường API | Ý nghĩa | Giá trị |
|---|---|---|
| `sttModelId` | Model chuyển giọng nói thành văn bản | `id` lấy từ List model `53` với `{"modelType":"REALTIME_STT","page":1,"limit":20}`; chỉ chọn model `status: true` (model đang tắt trả `4027`). Không gửi khi tạo hoặc gửi `null`/rỗng khi sửa = mặc định của hệ thống |
| `sttLanguage` | Ngôn ngữ cuộc gọi | `auto` (tự nhận) hoặc mã ngôn ngữ ngắn như `vi`, `en`, `hi`. Trống = lấy ngôn ngữ đầu tiên trong `languages` của Agent |

- List `53` với `modelType: REALTIME_STT` trả thêm `modelType`, `scope` (`SYSTEM`/`CUSTOM`), `isDefault`. Không gửi `modelType` thì danh sách vẫn là model LLM như cũ.
- Cập nhật `11`: không gửi `sttModelId`, `sttLanguage` thì giữ nguyên; gửi `null` hoặc chuỗi rỗng thì về mặc định. Luôn gửi kèm `runAsPersonnelId` đang có của Agent, thiếu có thể mất danh tính chạy cố định. Nhân bản `14`: không gửi thì kế thừa.
- Lỗi: `4027` `sttModelId` không hợp lệ, `4028` `sttLanguage` không hợp lệ.
- Workspace chưa có hai trường này (response Agent không có `sttModelId`) thì bỏ qua: AI Assist dùng model mặc định của hệ thống.
- Chọn model: mặc định đã được đánh giá cho tiếng Việt qua điện thoại. Chỉ đổi khi thử thực tế thấy model khác nhận đúng hơn với giọng/ngành của khách hàng; ghi lại lý do. Đổi model giữa chừng cuộc gọi không có tác dụng, cuộc gọi sau mới dùng model mới.

## Bật trên hotline và hàng đợi

Màn cấu hình Call Center của ứng dụng Service (mục Contact Center, Kênh thoại).

Nhãn theo giao diện tiếng Việt, kèm nhãn tiếng Anh trong ngoặc.

**Hotline** (Kênh thoại/Voice channel → Hotline → ⋮ → Sửa/Edit):

1. Bật **AI gợi ý cho tư vấn viên** (*AI assist for agents*).
2. Chọn **AI Agent gợi ý** (*AI assist agent*): ô tìm kiếm liệt kê mọi Agent đang bật, kèm `description`.
3. Lưu.

**Hàng đợi** (Hàng đợi/Queues → ⋮ → Sửa/Edit), mục **AI gợi ý cho tư vấn viên**:

| Lựa chọn | Hành vi |
|---|---|
| Theo cấu hình hotline (*Follow hotline settings*, mặc định) | Theo cấu hình và agent của hotline mà cuộc gọi đi vào |
| Bật (*On*) | Luôn bật cho cuộc gọi của hàng đợi, dùng **AI Agent gợi ý** chọn ở hàng đợi (bắt buộc) |
| Tắt (*Off*) | Luôn tắt, kể cả khi hotline bật |

Bảng quyết định cho một cuộc gọi vào hàng đợi Q qua hotline H:

| Hàng đợi Q | Hotline H | AI Assist | Agent dùng |
|---|---|---|---|
| Bật | bất kỳ | Bật | Agent của Q |
| Tắt | bất kỳ | Tắt | — |
| Theo cấu hình hotline | Bật | Bật | Agent của H |
| Theo cấu hình hotline | Tắt | Tắt | — |

Lưu ý:

- Chuyển hàng đợi khỏi "Bật" (sang Tắt hoặc Theo cấu hình hotline), hoặc tắt trên hotline, sẽ **xoá agent đã chọn**; bật lại phải chọn lại agent. Ghi lại agent trước khi đổi.
- Bật có hiệu lực ngay cho mọi cuộc gọi của hotline/hàng đợi và phát sinh chi phí (nhận dạng giọng nói theo phút, credit AI mỗi gợi ý). Thử trên hàng đợi thử trước; hỏi người dùng trước khi bật cho nơi đang phục vụ khách.
- Agent đã chọn bị tắt hoặc bị xoá: form hiện cảnh báo, cuộc gọi vẫn có transcript nhưng không có gợi ý. Bật lại Agent hoặc chọn Agent khác.
- Thay đổi cấu hình có hiệu lực với cuộc gọi bắt đầu sau khi lưu.
- Cuộc gọi chuyển sang hàng đợi khác: gợi ý chuyển sang agent của hàng đợi mới (theo bảng trên); hàng đợi mới tắt thì dừng gợi ý, transcript vẫn chạy. Model nhận dạng giọng nói giữ nguyên.
- Kiểm tra hàng đợi trước khi kết luận "hotline đã tắt mà vẫn có AI": hàng đợi Bật ghi đè hotline.

## Cài đặt phía TVV

- Tùy chọn **Tự thu nhỏ khi nghe máy** trong cột Cuộc gọi (mặc định bật): bật thì mỗi cuộc gọi có AI Assist, softphone tự thu thành thanh nút để nhường chỗ cho cột AI; tắt thì softphone giữ nguyên dạng đầy đủ, TVV tự thu nhỏ khi cần. Lựa chọn lưu theo trình duyệt.
- Ngôn ngữ giao diện của cột AI theo ngôn ngữ tài khoản của TVV.
