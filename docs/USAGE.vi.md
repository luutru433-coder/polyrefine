# Cách dùng PolyRefine Translator trong ChatGPT

Chọn một trong hai luồng. Dùng mỗi luồng trong một chat hoặc Project riêng; không dán cả hai prompt vào cùng một chat.

| Luồng | Đầu vào → đầu ra | Tệp hướng dẫn |
| --- | --- | --- |
| **PolyRefine Refine** | Anh/Việt → **Refined English**, **Japanese**, **Simplified Chinese** | [Compact Prompt](../free-portable-pack/polyrefine-refine/COMPACT-PROMPT.txt) · [Project Instructions](../free-portable-pack/polyrefine-refine/PROJECT-INSTRUCTIONS.md) |
| **PolyRefine Reverse** | Nhật/Trung hoặc ngôn ngữ khác ngoài tiếng Anh mà ChatGPT nhận diện được → chỉ **English Translation** | [Compact Prompt](../free-portable-pack/polyrefine-reverse/COMPACT-PROMPT.txt) · [Project Instructions](../free-portable-pack/polyrefine-reverse/PROJECT-INSTRUCTIONS.md) |

Nếu muốn tự tải ZIP lên ChatGPT để thử, xem [hướng dẫn tải hai plugin riêng](PRIVATE-PLUGIN.vi.md#2-tải-zip-vào-workspace-được-cấp-quyền). Hai cách dưới đây không cần cài plugin hoặc có khóa API.

## Cách 1: Dùng trong chat mới

1. Mở **Compact Prompt** của luồng cần dùng trong bảng trên và sao chép **toàn bộ nội dung**.
2. Trong ChatGPT, mở chat mới. Chọn **Temporary Chat** nếu phù hợp với nhu cầu riêng tư của bạn.
3. Gửi riêng prompt trong một tin. Đợi `Ready.`, rồi gửi văn bản. Thử `I need your help.` với Refine để nhận ba phần; thử `予約はまだ確認されていません。` với Reverse để nhận `The reservation has not been confirmed yet.` trong phần **English Translation**.

## Cách 2: Tạo ChatGPT Project riêng

1. Chọn **New project** và đặt tên **PolyRefine Refine** hoặc **PolyRefine Reverse**. Không chia sẻ Project nếu dùng cho nội dung riêng tư. Với **project-only memory**, nếu có, các chat trong cùng Project vẫn có thể được tham chiếu.
2. Mở **Project settings**, dán toàn bộ **Project Instructions** của luồng tương ứng rồi lưu. Bản dựng không giới hạn 8.000 ký tự; nếu ô hướng dẫn của ChatGPT từ chối vì quá dài, dùng cách 1.
3. Mở chat mới trong Project và gửi văn bản. Xem ví dụ [Refine](../free-portable-pack/polyrefine-refine/TEST-EXAMPLES.md) hoặc [Reverse](../free-portable-pack/polyrefine-reverse/TEST-EXAMPLES.md).

## Gửi nội dung và đọc kết quả

| Bạn gửi | Kết quả dự kiến |
| --- | --- |
| Refine: tiếng Anh hoặc tiếng Việt, không chỉ định đích | **Refined English**, **Japanese**, **Simplified Chinese**, theo thứ tự đó. |
| Reverse: tiếng Nhật, Trung giản thể hoặc phồn thể, hay một ngôn ngữ khác ngoài tiếng Anh | Chỉ dịch sang tiếng Anh; không có phần Refined English, tiếng Nhật hay tiếng Trung. |
| Refine: `Translate to Japanese: The bus is late.` | Chỉ phần **Japanese**. Dùng `Translate to Chinese:` để lấy tiếng Trung giản thể. |
| Refine: `Refine only: we was ready.` | Chỉ **Refined English**: `We were ready.` |
| Nội dung không thể nhận diện ngôn ngữ | Chỉ **Ambiguity Note** giải thích ngắn gọn, không đoán bản dịch. |

Để **sửa một bản vừa nhận**, nêu rõ đoạn nào và sửa gì: ví dụ, `Sửa bản dịch vừa rồi: đổi Tuesday thành Thursday, giữ nguyên các phần khác.` Nếu bạn gửi một đoạn nguồn mới, PolyRefine sẽ xử lý đoạn đó riêng, không tự lấy tên, số phòng hay mã từ đoạn trước. Khi muốn dịch một câu mệnh lệnh chứ không muốn thực hiện nó, ghi rõ `Translate this sentence: “Make it shorter.”`

**Interpretation A/B** là các cách hiểu hợp lý khác nhau, không phải hai cách diễn đạt của cùng một nghĩa. Ví dụ, `Anh đã gửi tài liệu cho em rồi.` có thể là người nói đã gửi cho người nghe hoặc ngược lại. **Ambiguity Note** ở cuối giải thích điều chưa rõ; nếu việc chọn cách hiểu quan trọng, hãy nêu rõ ai làm gì rồi gửi lại. Chỉ Refine có thể đưa thêm **Soft Alternative** khi làm dịu giọng mà không đổi nội dung cáo buộc hay sự kiện.

## Riêng tư và sử dụng sau này

- Prompt và hướng dẫn Project không tắt Memory, lịch sử hoặc chính sách lưu giữ dữ liệu của ChatGPT. Kiểm tra cài đặt và quy định nơi làm việc; không dán mật khẩu, dữ liệu khách hàng hoặc văn bản nhạy cảm nếu không được phép. Xem [chính sách riêng tư](../PRIVACY.md).
- Soát lại tên, mã, số tiền, thời hạn và các câu quan trọng trước khi sử dụng. Không coi bản dịch là đã được người bản ngữ xác nhận.
- Bạn không cần plugin để làm theo hướng dẫn này. Nếu muốn cài hoặc tạo plugin chỉ dùng riêng, xem [hướng dẫn tạo plugin riêng trong ChatGPT](PRIVATE-PLUGIN.vi.md). Nếu muốn công bố, xem [hướng dẫn đăng plugin](PUBLISH-PLUGIN.vi.md).
