---
name: realtime-agent-assist
description: "Thiết lập, cấu hình, sử dụng và kiểm thử AI Assist (realtime agent assist) của Cogover Call Center: AI Agent nghe cuộc gọi giữa khách và tư vấn viên, hiện transcript hai phía, gợi ý câu trả lời có nguồn tài liệu, Hỏi AI trong cuộc gọi, tóm tắt sau cuộc gọi lưu vào phiếu, tự che OTP/số thẻ/CCCD. Gồm tạo AI Agent gợi ý (System Prompt, tài liệu, Tool chỉ đọc, model nhận dạng giọng nói và ngôn ngữ cuộc gọi), bật trên hotline/hàng đợi (ưu tiên hàng đợi > hotline), hướng dẫn tư vấn viên dùng cột Cuộc gọi và softphone thu nhỏ, gọi thử và xử lý sự cố. Phối hợp $agent-builder, $cogover-api-auth, $user-permission."
metadata:
  author: cogover
  version: "1.0.0"
---

# Realtime Agent Assist

- **Phiên bản:** `1.0.0`
- **Ngày phát hành:** `2026-12-02`

## Phạm vi

AI Assist là AI Agent "ngồi cạnh" tư vấn viên (TVV) trong cuộc gọi thoại của Cogover Call Center. Khi TVV nhấc máy một cuộc gọi thuộc hotline/hàng đợi đã bật AI Assist:

- giọng khách và TVV được chuyển thành văn bản theo thời gian thực, tách hai phía;
- sau mỗi lượt khách nói xong, AI Agent đề xuất ý định của khách, câu trả lời mẫu có nguồn tài liệu và bước tiếp theo;
- TVV hỏi AI thêm trong cuộc gọi, và nhận bản tóm tắt sau cuộc gọi để lưu vào phiếu;
- OTP, số thẻ (giữ 4 số cuối) và số CCCD/CMND được che trước khi hiển thị, lưu hay gửi cho AI (theo quy tắc nhận diện, không tuyệt đối; xem [dữ liệu nhạy cảm](references/agent-usage.md#dữ-liệu-nhạy-cảm)).

Skill này không thay thế [$agent-builder](../agent-builder/SKILL.md): dùng skill đó cho chi tiết API tạo/sửa Agent, Skill, Tool, Data/RAG. Không dùng cho Callbot (bot tự nói chuyện với khách), xem [$callbot-builder](../callbot-builder/SKILL.md).

## Nguyên tắc

- **AI Agent:** tạo và sửa bằng API theo [$agent-builder](../agent-builder/SKILL.md), xác thực theo [$cogover-api-auth](../cogover-api-auth/SKILL.md). Không đoán endpoint ngoài contract đã có.
- **Hotline/hàng đợi:** chưa có API công khai trong bộ skill này. Hướng dẫn người dùng thao tác trên màn cấu hình Call Center (Contact Center, Kênh thoại) (xem [cấu hình](references/setup.md#bật-trên-hotline-và-hàng-đợi)); nếu người dùng cung cấp contract API của Call Center thì dùng contract đó. Không tự mở trình duyệt để bấm thay khi người dùng không yêu cầu.
- **Dữ liệu cuộc gọi là dữ liệu cá nhân:** không in transcript, số điện thoại hay nội dung cuộc gọi thật ra log, báo cáo hoặc ticket công khai. Ví dụ trong tài liệu dùng dữ liệu giả.
- **Gọi thử là cuộc gọi thật** (có tính phí, có thể ghi âm, có thể tạo phiếu tự động): chỉ gọi khi người dùng đồng ý, và báo lại những bản ghi phát sinh.
- **Không đổi cấu hình dùng chung mà không nói:** khi phải sửa tạm hotline/hàng đợi để thử, ghi lại giá trị cũ, báo người dùng và trả lại sau khi thử.

## A. Kiểm tra điều kiện

1. **Project đã được bật AI Assist.** Tính năng cần được Stringee/Cogover bật cho project thoại của Workspace. Nếu đã cấu hình đúng mà cột AI không xuất hiện ở bất kỳ cuộc gọi nào, đề nghị người dùng liên hệ bộ phận hỗ trợ để bật cho project (nêu tên Workspace, không gửi credential).
2. **Call Center chạy được:** có hotline, hàng đợi, nhóm TVV, TVV đăng nhập softphone trên web và ở trạng thái sẵn sàng.
3. **Gói AI:** Workspace có gói AI còn hiệu lực; thiếu gói thì cột AI báo "AI Agent gợi ý chưa sẵn sàng".
4. **TVV gắn với nhân sự:** tài khoản softphone của mỗi TVV gắn với một nhân sự của Workspace (gợi ý chạy bằng quyền nhân sự đó).
5. **Quyền:** người cấu hình cần quyền quản trị Call Center và quyền tạo/sửa AI Agent; **TVV bắt buộc có quyền `EXECUTE` trên Agent gợi ý**. Xem [quyền](references/setup.md#quyền-và-dữ-liệu).

## B. Tạo AI Agent gợi ý

Làm theo [cấu hình AI Agent](references/setup.md#tạo-ai-agent-gợi-ý) và [mẫu System Prompt](references/agent-prompt.md). Tóm tắt:

1. Tạo Agent mới. Muốn dùng lại Agent CSKH có sẵn thì **nhân bản** (`14`) rồi chỉnh bản sao, không sửa model/reasoning/`maxTurns`/`runAsPersonnelId` của Agent đang phục vụ khách. Đặt `description` ngắn, ví dụ "Gợi ý trực tiếp cho TVV thẻ tín dụng": mô tả này hiện trong ô chọn agent ở hotline/hàng đợi.
2. **Model:** ưu tiên model nhanh, làm theo hướng dẫn tốt; reasoning tắt hoặc mức thấp nhất model cho phép. Gợi ý đến muộn hơn câu trả lời của TVV thì vô ích.
3. **System Prompt:** nghiệp vụ, quy trình, giọng điệu, những điều cấm hứa; yêu cầu trích tên tài liệu làm nguồn. **Không** tự định nghĩa định dạng đầu ra: hệ thống tự gửi yêu cầu định dạng gợi ý/tóm tắt kèm từng lượt chạy.
4. **Tài liệu:** quy trình, biểu phí, câu hỏi thường gặp, qua Data/RAG hoặc Skill của Agent. Tài liệu ngắn (vài trang) có thể đặt thẳng trong System Prompt để gợi ý nhanh hơn.
5. **Tool:** chỉ Tool đọc dữ liệu. Trong AI Assist, mọi thao tác cần duyệt đều bị từ chối và Agent chạy bằng quyền của chính TVV đang nghe máy.
6. **Giọng nói (AI Assist):** chọn model nhận dạng giọng nói (`sttModelId`) và ngôn ngữ cuộc gọi (`sttLanguage`), hoặc để mặc định. Xem [model nhận dạng giọng nói](references/setup.md#model-nhận-dạng-giọng-nói-và-ngôn-ngữ).
7. **Cấp quyền `VIEW`, `EXECUTE` cho vai trò/nhóm TVV** (thiếu quyền thì TVV không nhận gợi ý cả cuộc gọi).
8. **Bật Agent** (đổi trạng thái `true`). Agent đang tắt không chạy gợi ý; ô chọn trên hotline/hàng đợi cảnh báo khi agent đã chọn bị tắt hoặc bị xoá.
9. Kiểm tra nhanh bằng chat với Agent ([kiểm thử chat của $agent-builder](../agent-builder/references/chat-testing.md)): dán một đoạn hội thoại mẫu, hỏi "nên trả lời khách thế nào", xem câu trả lời có đúng quy trình và có nguồn.

## C. Bật trên hotline và hàng đợi

Xem [bảng ưu tiên](references/setup.md#bật-trên-hotline-và-hàng-đợi). Bật AI Assist có hiệu lực ngay với mọi cuộc gọi của hotline/hàng đợi đó và tốn thêm chi phí (nhận dạng giọng nói theo phút, credit AI cho mỗi gợi ý): bật trước trên một hàng đợi thử, và hỏi người dùng trước khi bật cho hotline/hàng đợi đang phục vụ khách. Tóm tắt:

- **Hotline:** bật "AI gợi ý cho tư vấn viên" (en: *AI assist for agents*) và chọn "AI Agent gợi ý".
- **Hàng đợi:** có 3 lựa chọn: **Theo cấu hình hotline** (mặc định, en: *Follow hotline settings*), **Bật** (chọn agent riêng của hàng đợi), **Tắt**.
- Hàng đợi **Bật/Tắt ghi đè** hotline. "Theo cấu hình hotline" thì dùng cấu hình và agent của hotline mà cuộc gọi đi vào.
- Chuyển khỏi "Bật" (hoặc tắt trên hotline) sẽ xoá agent đã chọn; bật lại phải chọn lại agent. Ghi lại agent trước khi đổi.
- Cuộc gọi chuyển sang hàng đợi khác giữa chừng thì gợi ý chuyển sang agent của hàng đợi mới (hàng đợi mới tắt thì dừng gợi ý, transcript vẫn chạy); model nhận dạng giọng nói giữ nguyên trong cả cuộc gọi.
- Gợi ý, câu trả lời Hỏi AI và tóm tắt hiện được soạn bằng **tiếng Việt**, kể cả khi ngôn ngữ cuộc gọi khác.

## D. Hướng dẫn tư vấn viên

Xem [hướng dẫn sử dụng](references/agent-usage.md): cột **Cuộc gọi** bên phải, softphone thu nhỏ với các nút Mute/Hold/Transfer/Keypad/Hang up, thẻ gợi ý và lịch sử gợi ý, **Hỏi AI**, chế độ tập trung ⤢, che dữ liệu nhạy cảm, **tóm tắt sau cuộc gọi** và lưu vào phiếu. Khi cuộc gọi không bật AI Assist, softphone giữ nguyên dạng đầy đủ như trước và không có cột AI.

## E. Kiểm thử và xử lý sự cố

Làm theo [kiểm thử](references/testing.md): gọi thử một cuộc có kịch bản (hỏi quy trình, đọc OTP giả, đọc số thẻ giả), đối chiếu transcript, gợi ý, che số, Hỏi AI, tóm tắt; thử thêm một hàng đợi tắt AI Assist để chắc chắn softphone bình thường. Bảng triệu chứng → nguyên nhân ở [xử lý sự cố](references/testing.md#xử-lý-sự-cố).

## Bàn giao

Báo người dùng:

- Agent đã tạo/sửa: tên, `id`, model, reasoning, tài liệu/Tool đã gắn, model nhận dạng giọng nói và ngôn ngữ, trạng thái bật.
- Hotline/hàng đợi đã bật (hoặc hướng dẫn đã gửi để người dùng tự bật), kèm agent của từng nơi và quy tắc ưu tiên.
- Kết quả gọi thử: đã/chưa gọi, mục nào đạt, mục nào chưa kiểm chứng; các bản ghi phát sinh (cuộc gọi, phiếu, NOTE).
- Cấu hình nào đã sửa tạm và đã trả lại.
- Việc còn lại, ví dụ project chưa được bật AI Assist, TVV chưa thuộc nhóm của hàng đợi.
