# Tạo plugin PolyRefine riêng trong ChatGPT

Bạn không cần đưa PolyRefine lên danh mục công khai. Nếu tài khoản có **Plugin Creator**, bạn có thể tạo một plugin chỉ chứa skill ngay trong ChatGPT và không chia sẻ nó. Nếu bạn có quyền tải plugin cho workspace, có thể dùng ZIP đóng gói sẵn. Nếu không có các tùy chọn đó, dùng Project riêng để giữ cùng bộ quy tắc dịch.

| Plugin | Đầu vào → đầu ra | Tải ZIP | Project Instructions |
| --- | --- | --- | --- |
| **PolyRefine Refine** | Anh/Việt → Anh đã chỉnh, Nhật, Trung giản thể | [Refine 1.3.0](../dist/polyrefine-refine-1.3.0.zip) | [Refine](../free-portable-pack/polyrefine-refine/PROJECT-INSTRUCTIONS.md) |
| **PolyRefine Reverse** | Nhật/Trung hoặc ngôn ngữ khác ngoài tiếng Anh → chỉ tiếng Anh | [Reverse 1.3.0](../dist/polyrefine-reverse-1.3.0.zip) | [Reverse](../free-portable-pack/polyrefine-reverse/PROJECT-INSTRUCTIONS.md) |

Hai ZIP được kiểm tra ngoại tuyến, chưa chạy thử trong ChatGPT. Tải hoặc tạo từng plugin riêng; không gộp hai ZIP hay hai bộ hướng dẫn.

Các bước dưới đây dựa trên tài liệu OpenAI kiểm tra ngày **07/12/2026**. Tên nút giữ nguyên theo tài liệu tiếng Anh; việc nút có hiện hay không phụ thuộc vào tài khoản, workspace, khu vực và quyền. Chưa thử cài PolyRefine theo các cách này trên tài khoản của bạn.

## 1. Tạo plugin cá nhân bằng Plugin Creator

OpenAI [công bố việc tạo plugin cho mọi gói](https://openai.com/index/devday-2026-recap/) (“Available to all plans”), nhưng [hướng dẫn Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) nói khả năng cài và dùng từng plugin phụ thuộc gói, workspace, vai trò, khu vực và tính năng đi kèm. Với **Free, Go, Plus, Pro hoặc Business**, hãy kiểm tra xem tài khoản của bạn có cài được **Plugin Creator** không; việc thấy danh mục không đảm bảo thấy nút tạo hay tải ZIP.

1. Mở [ChatGPT → Plugins](https://chatgpt.com/plugins), tìm **Plugin Creator** và cài nếu có tùy chọn. Theo OpenAI: “start a chat with @plugin-creator and describe what you want to build.” Bạn cũng có thể bắt đầu từ **Plugins → Add (+)** nếu nút đó mở Plugin Creator.
2. Trong chat, đính kèm **Project Instructions** của một plugin từ bảng trên. Thay `[Tên plugin]` bằng **PolyRefine Refine** hoặc **PolyRefine Reverse** theo tệp đính kèm, rồi gửi:

   > @plugin-creator Tạo plugin cá nhân tên [Tên plugin], chỉ chứa một skill theo tệp đính kèm. Dùng toàn bộ quy tắc làm hướng dẫn cho skill; giữ nguyên phạm vi ngôn ngữ, ngữ nghĩa, đại từ, cách xử lý yêu cầu sửa và nhãn đầu ra. Không tóm lược hoặc gộp với plugin còn lại. Lời “Ready.” chỉ dùng khi gửi riêng toàn bộ prompt để thiết lập. Không thêm app, MCP, API hay tác vụ tự động. Không chia sẻ hoặc gửi đăng công khai.

3. Kiểm tra hướng dẫn được tạo và đối chiếu với tệp gốc. OpenAI ghi “Local plugins install automatically and may not display an install card.” Nếu giao diện yêu cầu cài, làm theo lời nhắc. Kiểm tra **Plugins → Personal**; không chia sẻ liên kết, không mời người khác và không dùng luồng công bố.
4. Mở chat mới và chỉ gọi plugin đang thử bằng `@` hoặc **Sources → Use plugins** nếu có. Với Refine, gửi `I need your help with order B-007.`: cần ba phần, giữ nguyên `B-007`. Với Reverse, gửi `客人尚未支付费用。`: chỉ cần **English Translation**. Plugin tạo từ prompt có thể khác ZIP trong kho.
5. **Cập nhật:** gửi tệp quy tắc của bản mới và nhắc `@plugin-creator` cùng tên plugin hiện có để sửa. Hoặc mở plugin → **••• → Edit**, thay nội dung, rồi **Save and publish** theo tài liệu; kiểm tra phạm vi truy cập vẫn riêng trước khi lưu và thử lại trong chat mới. Đây là thao tác lưu trong trình sửa, không phải gửi lên danh mục công khai của Platform.

## 2. Tải ZIP vào workspace được cấp quyền

[Hướng dẫn tải ZIP của OpenAI](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) nói “You need upload permission or access as an eligible workspace owner or administrator.” Đây là đường quản trị workspace trên **ChatGPT web**, không phải nút tải tệp trong một chat. Với **Business hoặc Enterprise**, kiểm tra quyền **Upload plugins** và **Use plugins** của workspace; quyền tải mặc định tắt trên Enterprise. Không có ma trận chính thức xác nhận tải ZIP riêng cho từng gói cá nhân Free, Go, Plus và Pro.

1. Tải từng ZIP từ bảng trên; giữ nguyên tệp nén. Không dùng **Download ZIP** của toàn kho. Nếu tự sửa quy tắc, tăng `VERSION` rồi chạy `python build.py` ở gốc kho để dựng phiên bản mới.
2. Trên ChatGPT web, mở **Admin console**, chọn đúng workspace → **Plugins → Add → Upload plugin**, rồi chọn một ZIP. Lặp lại với ZIP còn lại nếu muốn cài cả hai. Nếu không có nút hoặc bị từ chối, hỏi quản trị viên hoặc dùng prompt; không dùng cổng gửi duyệt công khai để thay thế.
3. Trước khi cài, kiểm tra đối tượng được cấp quyền và chính sách cài đặt của workspace. Không chọn **Installed** cho toàn workspace nếu chỉ cần dùng riêng. Nếu quản trị viên muốn phân phối nội bộ một plugin cục bộ, tài liệu [Package your plugin](https://developers.openai.com/plugins/build/plugins#share-a-local-plugin-with-your-workspace) chỉ rõ **Plugins → Personal → ••• → Publish**, rồi chọn các vai trò được phép. OpenAI nói việc này “doesn't publish it to the universal public Plugins Directory”; nội bộ workspace không đồng nghĩa chỉ mình bạn thấy.
4. **Cập nhật:** mở trang chi tiết của plugin đã tải → **Upload new version** nếu có và bạn có quyền sửa. Tải ZIP phiên bản mới, kiểm tra lại quyền truy cập và chạy thử trong chat mới. Nếu plugin do một nguồn quản lý (ví dụ marketplace GitHub), cập nhật tại nguồn thay vì tải đè thủ công.

### Cài từ thư mục cục bộ trên ChatGPT Desktop

Nếu dùng Desktop hỗ trợ local marketplace, giải nén **mỗi ZIP vào một thư mục riêng** để hai thư mục gốc cùng tên `public-plugin/` không ghi đè nhau. Mỗi thư mục gốc chứa `plugin.json` và `skills/`. Theo [tài liệu cài cục bộ](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually), dùng marketplace cá nhân tại `~/.agents/plugins/marketplace.json`. Nhờ `@plugin-creator` thêm từng thư mục hoặc khai báo `source.path` theo [mẫu OpenAI](https://developers.openai.com/plugins/build/plugins#marketplace-metadata), ví dụ dùng hai thư mục riêng `~/.codex/plugins/polyrefine-refine/` và `~/.codex/plugins/polyrefine-reverse/`. Không ghi đè mục marketplace khác. Khởi động lại ChatGPT Desktop và thử từng plugin trong chat mới. Khi cập nhật, chỉ thay nội dung ở đúng thư mục của plugin cần cập nhật. Không giả định bản cục bộ tự đồng bộ lên web, điện thoại hoặc mọi gói.

## 3. Cài skill riêng, không cần cả plugin

[Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) ghi standalone skills dành cho người dùng đủ điều kiện thuộc **Business, Enterprise, Healthcare và Edu**, tùy cấu hình. Tài liệu không liệt kê Free, Go, Plus hoặc Pro cho luồng này.

1. Mở **Plugins → Skills → Add**. Chọn **Create with editor** hoặc **Create with chat**, dùng **Project Instructions** của một luồng trong bảng trên rồi làm theo lời nhắc cài.
2. Nếu được phép **Upload from your computer**, dùng skill [Refine](../public-plugin/polyrefine-refine/skills/polyrefine-refine/) hoặc [Reverse](../public-plugin/polyrefine-reverse/skills/polyrefine-reverse/). Giữ `SKILL.md` cùng `references/`; không tải cả ZIP plugin vào cửa tải skill. Tài liệu Help không xác nhận dạng gói mà trình tải skill chấp nhận; nếu không nhập được cả bộ, dùng editor/chat ở bước 1. Chờ quét xong trước khi dùng.
3. Giữ quyền truy cập cho riêng bạn, không chia sẻ hoặc đăng vào thư viện workspace. Kiểm tra **Installed**. Khi có quy tắc mới, yêu cầu ChatGPT sửa skill hiện tại bằng tệp mới rồi kiểm tra bản đã cài; tài liệu không nêu nút tải bản mới riêng cho standalone skill.

## Nếu không có nút tạo hoặc cài

- **Project riêng:** mở **New project → Project settings → Instructions**, dán **Project Instructions** tương ứng rồi lưu. Không chia sẻ Project. Khi cập nhật, thay toàn bộ hướng dẫn bằng tệp mới. Xem [tài liệu Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt). Nếu ChatGPT không nhận vì giới hạn độ dài, dùng cách dưới.
- **Chat thường hoặc Temporary Chat:** gửi riêng [prompt Refine](../free-portable-pack/polyrefine-refine/COMPACT-PROMPT.txt) hoặc [prompt Reverse](../free-portable-pack/polyrefine-reverse/COMPACT-PROMPT.txt), đợi `Ready.` rồi gửi văn bản. Xem [hướng dẫn sử dụng](USAGE.vi.md).
- **Custom GPT:** [OpenAI đang ngừng custom GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt). Nếu workspace cho tạo hoặc sửa GPT, dùng **Project Instructions** của một luồng trong **Instructions**, kiểm tra trong **Preview** và giữ [**Invite-only**](https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts). Nếu thấy **My GPTs → Migrate to plugin**, xem [FAQ chuyển đổi](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq).

## Xác minh và quyền riêng tư

- Tài liệu không liệt kê xác minh danh tính nhà phát triển OpenAI Platform là bước tạo plugin bằng Plugin Creator, cài cục bộ, cài skill hay tải ZIP trong workspace được cấp quyền. **Developer mode** không phải bước cài được nêu cho plugin chỉ có skill này; [luồng kết nối MCP tùy chỉnh](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) phục vụ kết nối máy chủ, còn PolyRefine không cần MCP.
- [Bản nháp trên OpenAI Platform](https://developers.openai.com/plugins/deploy/submission) là luồng gửi duyệt công khai, yêu cầu chọn “verified **Developer identity**” khi tạo draft. Chưa tìm thấy tài liệu xác nhận nút **Test in ChatGPT** có thể cài riêng bản nháp skills-only. [Quy trình kiểm thử chính thức](https://developers.openai.com/plugins/deploy/connect-chatgpt#test-the-complete-plugin) hướng dẫn cài từ nguồn cục bộ. Nếu sau này muốn công bố, dùng [hướng dẫn riêng](PUBLISH-PLUGIN.vi.md).
- “Riêng” nói về phạm vi chia sẻ, không có nghĩa là nội dung không được xử lý hoặc lưu theo chính sách của ChatGPT. Kiểm tra dữ liệu và quyền trước khi đưa nội dung nhạy cảm vào bản dịch.
