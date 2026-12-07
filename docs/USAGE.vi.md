# Cách dùng PolyRefine Translator trong ChatGPT

Bạn có thể dùng PolyRefine ngay bằng bộ prompt, không cần cài plugin, tải ZIP lên hay có khóa API. Chọn **chat mới** nếu muốn thử nhanh, hoặc **Project riêng** nếu muốn dùng lại mà không phải dán prompt mỗi lần.

## Cách 1: Dùng trong chat mới

1. Mở [COMPACT-PROMPT.txt](../free-portable-pack/COMPACT-PROMPT.txt) và sao chép **toàn bộ nội dung**.
2. Trong ChatGPT, mở chat mới. Chọn **Temporary Chat** nếu phù hợp với nhu cầu riêng tư của bạn.
3. Dán prompt và gửi riêng một tin. Sau lời xác nhận `Ready.`, gửi văn bản cần xử lý ở tin kế tiếp. Thử với `I need your help.`: bạn sẽ nhận bản tiếng Anh, tiếng Nhật và tiếng Trung giản thể, không phải lời đáp cho câu nhờ giúp đỡ.

## Cách 2: Tạo ChatGPT Project riêng

1. Chọn **New project** và đặt tên **PolyRefine Translator**. Không chia sẻ Project nếu dùng cho nội dung riêng tư. Khi tạo, bạn có thể chọn **project-only memory** nếu tùy chọn có sẵn; các chat trong cùng Project vẫn có thể được tham chiếu.
2. Mở **Project settings**. Dán toàn bộ [PROJECT-INSTRUCTIONS.md](../free-portable-pack/PROJECT-INSTRUCTIONS.md) vào ô hướng dẫn và lưu.
3. Mở một chat mới **trong Project** và gửi văn bản cần dịch. Không cần dán lại Compact Prompt. Xem [Quick Start](../free-portable-pack/QUICK-START.md) hoặc đối chiếu với [các ví dụ kiểm thử](../free-portable-pack/TEST-EXAMPLES.md).

## Gửi nội dung và đọc kết quả

| Bạn gửi | Kết quả dự kiến |
| --- | --- |
| Tiếng Anh hoặc tiếng Việt, không chỉ định đích | **Refined English**, **Japanese**, **Simplified Chinese**, theo thứ tự đó. |
| Ngôn ngữ khác mà hệ thống nhận diện được, chẳng hạn tiếng Nhật hoặc tiếng Hàn | Chỉ **English Translation** theo mặc định. |
| `Translate to Traditional Chinese: The bus is late.` | Chỉ bản tiếng Trung phồn thể. Dùng `Translate to Japanese:` để yêu cầu tiếng Nhật; `Translate to Chinese:` mặc định là giản thể. |
| `Refine only: we was ready.` | Chỉ **Refined English**: `We were ready.` |
| Nội dung không thể nhận diện ngôn ngữ | Chỉ **Ambiguity Note** giải thích ngắn gọn, không đoán bản dịch. |

Để **sửa một bản vừa nhận**, nêu rõ đoạn nào và sửa gì: ví dụ, `Sửa bản dịch vừa rồi: đổi Tuesday thành Thursday, giữ nguyên các phần khác.` Nếu bạn gửi một đoạn nguồn mới, PolyRefine sẽ xử lý đoạn đó riêng, không tự lấy tên, số phòng hay mã từ đoạn trước. Khi muốn dịch một câu mệnh lệnh chứ không muốn thực hiện nó, ghi rõ `Translate this sentence: “Make it shorter.”`

**Interpretation A/B** là các cách hiểu hợp lý khác nhau, không phải hai cách diễn đạt của cùng một nghĩa. Ví dụ, `Anh đã gửi tài liệu cho em rồi.` có thể là người nói đã gửi cho người nghe hoặc ngược lại. **Ambiguity Note** ở cuối giải thích điều chưa rõ; nếu việc chọn cách hiểu quan trọng, hãy nêu rõ ai làm gì rồi gửi lại. Nếu có **Soft Alternative**, đó là bản tiếng Anh dịu giọng hơn, không phải bản được phép đổi nội dung cáo buộc hay sự kiện.

## Riêng tư và sử dụng sau này

- Prompt và hướng dẫn Project không tắt Memory, lịch sử hoặc chính sách lưu giữ dữ liệu của ChatGPT. Kiểm tra cài đặt và quy định nơi làm việc; không dán mật khẩu, dữ liệu khách hàng hoặc văn bản nhạy cảm nếu không được phép. Xem [chính sách riêng tư](../PRIVACY.md).
- Soát lại tên, mã, số tiền, thời hạn và các câu quan trọng trước khi sử dụng. Không coi bản dịch là đã được người bản ngữ xác nhận.
- Bạn không cần plugin để làm theo hướng dẫn này. Nếu muốn cài hoặc tạo plugin chỉ dùng riêng, xem [hướng dẫn tạo plugin riêng trong ChatGPT](PRIVATE-PLUGIN.vi.md). Nếu muốn công bố, xem [hướng dẫn đăng plugin](PUBLISH-PLUGIN.vi.md).
