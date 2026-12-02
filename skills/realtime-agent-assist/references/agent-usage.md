# Hướng dẫn tư vấn viên dùng AI Assist

Tài liệu này dùng để hướng dẫn hoặc soạn tài liệu đào tạo cho TVV. Tên nút theo giao diện tiếng Việt; tài khoản để ngôn ngữ English thì nhãn hiện tiếng Anh tương ứng (ví dụ "Cuộc gọi" là "Call", "Ghi vào phiếu" là "Save to ticket").

## Khi nào có AI

Cột AI chỉ xuất hiện khi cuộc gọi thuộc hotline/hàng đợi đã bật AI Assist và TVV đã nhấc máy. Cuộc gọi khác giữ nguyên softphone dạng đầy đủ như trước, không có cột AI. TVV không cần bật gì thêm.

## Bố cục trong cuộc gọi

```text
┌──────────────────────────────────────────────┬───────────────────────────┐
│ Phiếu / màn hình làm việc của TVV            │ Cuộc gọi (cột bên phải)   │
│ (tự co lại, không bị che)                    │ ┌───────────────────────┐ │
│                                              │ │ Thanh cuộc gọi        │ │
│                                              │ │ Mute Hold Chuyển      │ │
│                                              │ │ Bàn phím  Kết thúc    │ │
│                                              │ ├───────────────────────┤ │
│                                              │ │ Trạng thái: Đang nghe │ │
│                                              │ │ Gợi ý mới nhất        │ │
│                                              │ │ Gợi ý trước (n)       │ │
│                                              │ │ Hội thoại Khách/TVV   │ │
│                                              │ │ Hỏi AI …              │ │
│                                              │ └───────────────────────┘ │
└──────────────────────────────────────────────┴───────────────────────────┘
```

- **Cột Cuộc gọi** nằm bên phải, rộng 320–400px tùy màn hình; nội dung trang tự co lại. Nút **Thu gọn** thu cột thành dải hẹp, **Mở cột Cuộc gọi** để mở lại.
- **Softphone thu nhỏ:** khi bật "Tự thu nhỏ khi nghe máy" (mặc định), softphone ẩn và **thanh cuộc gọi** ở đầu cột thay thế với các nút **Tắt mic/Bật mic**, **Giữ máy/Tiếp tục**, **Chuyển**, **Bàn phím**, **Kết thúc**. **Mở softphone đầy đủ** khi cần thao tác khác. Có thể chủ động **Thu nhỏ softphone** bất cứ lúc nào.
- **Màn tập trung ⤢ (Mở màn Cuộc gọi):** mở màn 3 cột (khách & phiếu, hội thoại, gợi ý) cho cuộc gọi phức tạp; **Về phiếu** để quay lại.
- Tải lại trang (F5) giữa cuộc gọi: cột AI khôi phục hội thoại và gợi ý đã có, giữ trạng thái thu nhỏ của cuộc gọi đó.

## Trạng thái

| Trạng thái | Ý nghĩa |
|---|---|
| Đang nghe | AI đang nghe, chờ khách nói xong để gợi ý |
| Đang phân tích | Đang soạn gợi ý cho lượt khách vừa nói |
| Đang tạm dừng | Cuộc gọi đang giữ máy |
| AI lỗi, cuộc gọi vẫn bình thường | Phần AI gặp lỗi; cuộc gọi không bị ảnh hưởng, TVV tiếp tục như không có AI |
| AI đã dừng | Cuộc gọi kết thúc hoặc AI ngừng |

## Gợi ý

Mỗi thẻ gợi ý có:

- **ý định** của khách và tóm tắt ngắn;
- **câu trả lời mẫu**, mỗi câu có **Nguồn** (tên tài liệu) và nút **Sao chép**;
- **Bước tiếp theo** nên làm.

Cách dùng:

- Gợi ý là **bản nháp để TVV cân nhắc**, không đọc nguyên văn khi chưa chắc. Không có nguồn hoặc nguồn không liên quan thì kiểm tra lại tài liệu.
- Có gợi ý mới khi đang đọc gợi ý cũ: hiện **Có gợi ý mới** → **Xem**. Gợi ý cũ chuyển xuống **Gợi ý trước (n)**.
- **Ghim gợi ý** để giữ một gợi ý ở trên cùng; **Bỏ ghim** để trả lại.
- **Gợi ý ngay** để yêu cầu gợi ý mà không chờ khách nói tiếp.
- **Hữu ích / Chưa đúng** để phản hồi chất lượng; quản trị dùng phản hồi này để sửa tài liệu và System Prompt.
- Hết lượt gợi ý tự động thì AI báo "Đã hết lượt gợi ý tự động cho cuộc gọi này"; hội thoại vẫn chạy, TVV vẫn dùng **Gợi ý ngay** và **Hỏi AI** (có giới hạn riêng).
- Khách chỉ nói rất ngắn ("dạ", "vâng ạ") thì không có gợi ý mới.

## Hỏi AI

Ô **Hỏi AI về quy trình, biểu phí, sản phẩm…** ở cuối cột, kèm câu hỏi nhanh: "Quy trình xử lý tình huống này?", "Biểu phí liên quan?", "Khách cần chuẩn bị giấy tờ gì?". AI trả lời bằng tiếng Việt, dựa trên tài liệu của Agent và hội thoại, có nguồn; không tra cứu dữ liệu riêng của khách. Mỗi cuộc gọi có giới hạn số câu hỏi (dùng chung với Gợi ý ngay).

Thông báo thường gặp:

| Thông báo | Ý nghĩa / cách xử lý |
|---|---|
| Hàng đợi chưa cấu hình AI Agent gợi ý | Báo quản trị chọn agent cho hotline/hàng đợi |
| Chưa có lời thoại để AI phân tích | Chờ khách hoặc TVV nói rồi hỏi lại |
| Đã hết lượt hỏi AI cho cuộc gọi này | Tra tài liệu thủ công |
| AI trả lời quá lâu / Không gọi được AI | Thử lại; lặp lại nhiều lần thì báo quản trị |
| Bạn không có quyền dùng trợ lý cho cuộc gọi này | Cuộc gọi không phải của TVV đang đăng nhập, hoặc phiên đã hết hạn: tải lại trang |

## Dữ liệu nhạy cảm

- Khách đọc **OTP**: hội thoại hiện chip **OTP đã ẩn** và cảnh báo đỏ **Khách vừa đọc mã OTP**. TVV không đọc lại, không ghi mã vào phiếu, nhắc khách không chia sẻ OTP; **Ẩn** để tắt cảnh báo.
- **Số thẻ** hiện **Thẻ ••••1234** (giữ 4 số cuối), **CCCD/CMND** hiện **CCCD ••••5678**.
- Che diễn ra trước khi nội dung tới màn hình, AI hay bộ nhớ tạm, theo quy tắc nhận diện:
  - **OTP/PIN/CVV** (dãy 4–8 số) chỉ được nhận khi có từ khoá gần đó ("OTP", "mã xác thực", "mã PIN", "CVV", "mã trong tin nhắn"...) trong cùng câu hoặc câu hỏi ngay trước. Một dãy 6 số đứng riêng không có ngữ cảnh thì **không** bị che.
  - **Số thẻ** (13 số trở lên) được che kể cả khi đọc tách nhóm hoặc tách qua hai câu.
  - **CCCD** 12 số được che; **CMND** 9 số chỉ khi có từ "CMND", "chứng minh", "căn cước"... gần đó.
  - Số đọc bằng chữ chỉ nhận được với tiếng Việt.
  - Số điện thoại, số tiền, ngày tháng, mã phiếu không bị che.
- Che tự động không tuyệt đối và không thay thế quy trình bảo mật: không hỏi khách đọc OTP qua điện thoại nếu quy trình không cho phép, không chép số nhạy cảm vào phiếu.

## Sau cuộc gọi

Khi cuộc gọi kết thúc, cột chuyển sang **Sau cuộc gọi**:

1. **Tóm tắt cuộc gọi** (soạn bằng tiếng Việt) (nhãn "AI soạn · chờ duyệt"): **Lý do liên hệ**, **Đã xử lý**, **Đã hẹn khách**, **Lưu ý**, và **Mã kết quả gợi ý**.
2. TVV đọc lại, **Sửa tóm tắt** nếu cần, chọn **Kết quả**.
3. **Ghi vào phiếu**: tạo NOTE "Tóm tắt cuộc gọi (AI)" trên phiếu gắn với cuộc gọi. Không ghi được thì dùng **Sao chép tóm tắt** và dán thủ công. **Bỏ qua** nếu không cần lưu.
4. Cuộc gọi chưa có phiếu thì tạo/mở phiếu trước khi ghi. Màn tập trung ⤢ có mục **Khách hàng & phiếu** cho biết số khách và phiếu của cuộc gọi (**Chưa có phiếu cho cuộc gọi này** khi chưa gắn phiếu).
5. **Tóm tắt này có đúng không?** để phản hồi chất lượng tóm tắt.
6. Đồng hồ **Thời gian sau cuộc gọi** (nếu hàng đợi bật after call work) nhắc thời gian còn lại.

Tóm tắt không tự lưu: chỉ khi TVV bấm **Ghi vào phiếu** thì nội dung mới vào phiếu.

## Mẹo cho TVV

- Nói rõ, không nói chồng lên khách: nhận dạng giọng nói chính xác hơn và gợi ý đúng hơn.
- Gợi ý xuất hiện sau khi khách nói xong vài giây; câu hỏi dài, nhiều ý thì gợi ý lâu hơn.
- Khi khách hỏi điều tài liệu không có, AI sẽ nói chưa có thông tin: tra hệ thống hoặc chuyển bộ phận, không đoán.
