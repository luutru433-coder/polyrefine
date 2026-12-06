# Tự đăng PolyRefine Translator lên ChatGPT Directory

Hướng dẫn này dành cho lúc bạn muốn công bố plugin. PolyRefine là plugin **chỉ có skill** (skills-only), không có máy chủ MCP. Việc tải ZIP chỉ tạo bản nháp và chạy kiểm tra; đó không phải là gửi duyệt hay công bố.

## 1. Chuẩn bị quyền và xác minh danh tính

1. Đăng nhập [OpenAI Platform](https://platform.openai.com/). Chọn đúng **Organization** và **Project** sẽ sở hữu plugin. Bạn cần là **chủ sở hữu tổ chức** hoặc được cấp quyền **Apps Management Write** trong tổ chức đó.
2. Mở [Settings → Organization → General](https://platform.openai.com/settings/organization/general). Trong **Verifications**, chọn **Individual → Start** nếu đăng với tư cách cá nhân. Làm theo hướng dẫn xác minh của OpenAI; nếu đăng dưới tên doanh nghiệp, dùng **Business**. Quay lại đúng tổ chức và kiểm tra kết quả trước khi tải ZIP.
3. Khi tạo bản nháp, chọn **Developer identity** đã xác minh. Tên nhà phát triển hiển thị trên Directory lấy từ danh tính này, không lấy từ ZIP.

Tham khảo [xác minh tổ chức](https://help.openai.com/en/articles/10910291-api-organization-verification) và [quy trình gửi plugin chính thức](https://developers.openai.com/plugins/deploy/submission).

## 2. Lấy hoặc dựng đúng gói ZIP

- Lấy tệp `dist/polyrefine-<version>.zip` từ phiên bản đã kiểm thử. Ví dụ, ZIP có sẵn trên `main` là [polyrefine-1.2.3.zip](../dist/polyrefine-1.2.3.zip). Không dùng nút **Download ZIP** của GitHub để tải cả kho mã. Có tệp ZIP không có nghĩa phiên bản đó đã đủ điều kiện gửi duyệt.
- Nếu thay đổi nội dung plugin, cập nhật `VERSION` với một phiên bản SemVer mới cho mỗi bản ZIP sửa đổi rồi dựng lại từ thư mục gốc của kho mã. Sửa quy tắc ở `core/` và thông tin niêm yết ở `templates/plugin.json`, không sửa trực tiếp các tệp sinh tự động trong `public-plugin/`.

```sh
python build.py
python build.py --check
python -m unittest discover -s tests
```

Mở ZIP để xác nhận chỉ có **một thư mục gốc `public-plugin/`**, chứa `plugin.json` và `skills/polyrefine/SKILL.md` cùng các tệp tham chiếu. Không chép hướng dẫn này, gói prompt dùng riêng hay mã nguồn của cả kho vào ZIP.

## 3. Tải ZIP và kiểm tra thông tin niêm yết

1. Mở [Platform → Plugins](https://platform.openai.com/plugins), chọn **Upload new or existing plugin**, rồi chọn **Developer identity** đã xác minh.
2. Chọn **Upload plugin** rồi tải tệp ZIP vừa kiểm tra. Chọn luồng **skills-only** nếu giao diện hỏi; không chọn **With MCP**. Sau khi xác thực gói, cổng sẽ mở bản nháp.
3. Trong **Metadata & Skills**, đối chiếu các trường được nhập từ ZIP với bảng dưới đây. Chi tiết gói ở đây chỉ đọc: nếu giá trị được nhập sai, sửa nguồn và tải ZIP phiên bản mới. Các giá trị mẫu lấy từ [`public-plugin/plugin.json`](../public-plugin/plugin.json); khi phát hành bản mới, đối chiếu với manifest của bản đó.

| Trường | Giá trị để đối chiếu hoặc sao chép | Giới hạn |
| --- | --- | --- |
| Display name | `PolyRefine Translator` | Bắt buộc; một dòng, tối đa 30 ký tự. |
| Short description | `Meaning-first translation` | Bắt buộc; một dòng, tối đa 30 ký tự. |
| Long description | Sao chép nguyên đoạn bên dưới. | Bắt buộc; tối đa 4.000 ký tự; được xuống dòng. |
| Category | `Productivity` | Bắt buộc; chọn danh mục được hỗ trợ. |
| Developer name | Tự điền từ **Developer identity** đã xác minh. | Bắt buộc; một dòng, tối đa 80 ký tự. |
| Starter prompts | Sao chép từng dòng từ khối bên dưới vào một ô riêng. | Tối đa 3; mỗi mục một dòng, không rỗng, tối đa 128 ký tự; không trùng nhau sau chuẩn hóa hoặc chứa `@mention` máy chủ MCP. |
| Support URL | `https://github.com/luutru433-coder/polyrefine/issues` | URL công khai dùng HTTPS, tối đa 1.024 ký tự. |
| Privacy policy URL | `https://github.com/luutru433-coder/polyrefine/blob/main/PRIVACY.md` | URL công khai dùng HTTPS, tối đa 1.024 ký tự. |

**Long description**

```text
PolyRefine Translator runs a repeatable refinement and translation workflow rather than a one-off translation. Semantic Lock checks who did what, when, and with what certainty or obligation, and checks that identifiers survive unchanged. Materially ambiguous pronouns get separate, labeled interpretations instead of a guessed subject. Rewrite detection distinguishes new text from a requested edit and regenerates only the applicable languages from the revised source. A fixed output contract gives you copy-ready English, Japanese and Simplified Chinese for English and Vietnamese input, or English for reverse translation, unless you request another target.
```

**Starter prompts**

```text
Refine and translate: I need your help with order B-007.
Translate to English: 予約はまだ確認されていません。
Refine and translate: Anh đã gửi tài liệu cho em rồi.
```

Plugin phải phù hợp với người dùng phổ thông, bao gồm nhóm **13–17 tuổi**; không nhắm riêng đến trẻ dưới 13 tuổi. Không dùng chữ “Free” hay “Portable Pack” trong nội dung niêm yết hoặc nội dung plugin; không quảng cáo giá, gói thuê bao hay khả năng cài trên ChatGPT Free khi chưa xác minh. Kiểm tra cả hai URL ở trên mở được khi chưa đăng nhập.

## 4. Xử lý kết quả kiểm tra tự động

1. Mở **Metadata & Skills** và đợi kiểm tra metadata cũng như quét từng skill hoàn tất. Mở từng cảnh báo để xem tệp và nguyên nhân; tra mã trong [Plugin submission errors](https://developers.openai.com/plugins/deploy/submission-errors).
2. Với lỗi metadata, sửa nguồn manifest. Với lỗi skill, sửa quy tắc hoặc tệp liên quan ở nguồn. Với lỗi cấu trúc ZIP, dựng lại bằng `python build.py` thay vì đóng gói thủ công.
3. Nếu gói thay đổi, tăng `VERSION`, dựng và kiểm tra lại, rồi tải lên bản sửa. Chỉ tiếp tục khi các kiểm tra bắt buộc đều đạt và bạn đã xem các cảnh báo còn lại.

## 5. Chuẩn bị bằng chứng, rồi tự gửi duyệt

Theo [Plugin guidelines §1.1a](https://developers.openai.com/plugins/plugin-guidelines), một plugin cần đem lại chức năng hoặc quy trình có ích mà khả năng tích hợp sẵn không cung cấp. Nếu hồ sơ chỉ nói “dịch văn bản”, người duyệt có thể xem đó là việc ChatGPT đã làm được. Hãy minh họa **quy trình có thể lặp lại**: khóa vai trò, thời điểm, mức chắc chắn và mã định danh; tách từng cách hiểu khi đại từ mơ hồ; phân biệt yêu cầu sửa bản trước với nguồn mới; xuất đúng ngôn ngữ và nhãn cố định. Dùng ví dụ đầu vào/đầu ra cụ thể để chứng minh, không hứa kết quả luôn đúng. Qua kiểm tra tự động không bảo đảm được duyệt.

**Danh sách kiểm tra trước khi bấm gửi:**

- [ ] Đúng tổ chức, quyền gửi và danh tính đã xác minh; tên nhà phát triển đúng.
- [ ] Đúng ZIP skills-only, phiên bản mới nếu có sửa đổi; build, unit test và kiểm tra bắt buộc trên cổng đều đạt.
- [ ] Đã chạy **cả 60 ca, mỗi ca ba lần**, trên đúng phiên bản dự định gửi; dùng cuộc trò chuyện mới cho mỗi lần, giữ nguyên thứ tự các lượt trong một ca, lưu bằng chứng. Một ca chỉ đạt khi **ít nhất 2/3** lần đạt. Chỉ gửi bản phát hành khi đồng thời **vượt 54/60** và đạt đủ **12 ca trọng yếu (01–12)**. Bản 1.2.3 đạt 54/60 và trượt ca 05, nên chưa qua ngưỡng này. Xem thêm [tiêu chí nghiệm thu](../tests/ACCEPTANCE-CRITERIA.md).
- [ ] Người bản ngữ đã rà soát đầu ra tiếng Nhật và tiếng Trung; không thay bước này bằng kết quả unit test.
- [ ] Đã đối chiếu thông tin niêm yết, kiểm tra liên kết hỗ trợ/quyền riêng tư và chuẩn bị bằng chứng về giá trị theo §1.1a.
- [ ] Đã đọc [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) và [Usage Policies](https://openai.com/policies/usage-policies/); chỉ đánh dấu các xác nhận chính sách nếu thông tin đúng và bạn có thể cam kết tuân thủ.

Khi bạn quyết định gửi, hoàn thành các mục còn thiếu trong **Review details** nếu cổng yêu cầu, xác nhận chính sách và tự bấm **Submit for review**. OpenAI xét duyệt thủ công; nếu có yêu cầu chỉnh sửa, xử lý rồi gửi lại theo hướng dẫn trên cổng. Khi trạng thái được chấp thuận, mở lại trang plugin và chọn **Publish** khi sẵn sàng; được duyệt không đồng nghĩa đã công bố.

## 6. Kiểm thử sau khi công bố

1. Trên ChatGPT web desktop và ứng dụng di động, tìm **PolyRefine Translator** trong Directory, thử cài và chạy. Kiểm tra hiển thị, khả năng sao chép và hành vi dịch/chỉnh sửa.
2. Dùng **tài khoản ChatGPT Free thật** để thử tìm, cài và chạy riêng. Ghi ngày, thiết bị, gói tài khoản, khu vực hoặc giới hạn workspace nếu có. Nếu chưa thử hoặc không xuất hiện, ghi đúng tình trạng; đừng quảng cáo hỗ trợ Free.
3. Lưu kết quả và phản hồi vào [Issues](https://github.com/luutru433-coder/polyrefine/issues) nếu cần; không đăng bản dịch chứa dữ liệu riêng tư.
