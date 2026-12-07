# Tạo plugin PolyRefine riêng trong ChatGPT

Bạn không cần đưa PolyRefine lên danh mục công khai. Nếu tài khoản có **Plugin Creator**, bạn có thể tạo một plugin chỉ chứa skill ngay trong ChatGPT và không chia sẻ nó. Nếu bạn có quyền tải plugin cho workspace, có thể dùng ZIP đóng gói sẵn. Nếu không có các tùy chọn đó, dùng Project riêng để giữ cùng bộ quy tắc dịch.

Các bước dưới đây dựa trên tài liệu OpenAI kiểm tra ngày **07/12/2026**. Tên nút giữ nguyên theo tài liệu tiếng Anh; việc nút có hiện hay không phụ thuộc vào tài khoản, workspace, khu vực và quyền. Chưa thử cài PolyRefine theo các cách này trên tài khoản của bạn.

## 1. Tạo plugin cá nhân bằng Plugin Creator

OpenAI [công bố việc tạo plugin cho mọi gói](https://openai.com/index/devday-2026-recap/) (“Available to all plans”), nhưng [hướng dẫn Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) nói khả năng cài và dùng từng plugin phụ thuộc gói, workspace, vai trò, khu vực và tính năng đi kèm. Với **Free, Go, Plus, Pro hoặc Business**, hãy kiểm tra xem tài khoản của bạn có cài được **Plugin Creator** không; việc thấy danh mục không đảm bảo thấy nút tạo hay tải ZIP.

1. Mở [ChatGPT → Plugins](https://chatgpt.com/plugins), tìm **Plugin Creator** và cài nếu có tùy chọn. Theo OpenAI: “start a chat with @plugin-creator and describe what you want to build.” Bạn cũng có thể bắt đầu từ **Plugins → Add (+)** nếu nút đó mở Plugin Creator.
2. Trong chat, đính kèm [PROJECT-INSTRUCTIONS.md](../free-portable-pack/PROJECT-INSTRUCTIONS.md) hoặc [COMPACT-PROMPT.txt](../free-portable-pack/COMPACT-PROMPT.txt) và gửi yêu cầu sau:

   > @plugin-creator Tạo plugin cá nhân tên PolyRefine Translator, chỉ chứa một skill dịch và tinh chỉnh văn bản. Dùng toàn bộ quy tắc trong tệp đính kèm làm hướng dẫn cho skill; giữ nguyên quy tắc định tuyến, ngữ nghĩa, đại từ, cách xử lý yêu cầu sửa và nhãn đầu ra, không tóm lược. Lời “Ready.” chỉ dùng khi người dùng gửi riêng toàn bộ prompt để thiết lập, không dùng thay cho bản dịch khi skill được gọi. Không thêm app, MCP, API hay tác vụ tự động. Không chia sẻ hoặc gửi đăng công khai.

3. Kiểm tra hướng dẫn được tạo và đối chiếu với tệp gốc. OpenAI ghi “Local plugins install automatically and may not display an install card.” Nếu giao diện yêu cầu cài, làm theo lời nhắc. Kiểm tra **Plugins → Personal**; không chia sẻ liên kết, không mời người khác và không dùng luồng công bố.
4. Mở chat mới, gọi plugin bằng `@` hoặc **Sources → Use plugins** nếu có. Thử `I need your help with order B-007.`: cần ba phần đúng thứ tự, giữ nguyên `B-007`. Thử thêm các [ví dụ kiểm thử](../free-portable-pack/TEST-EXAMPLES.md). Plugin được tạo từ prompt có thể không giống từng byte với ZIP của kho.
5. **Cập nhật:** gửi tệp quy tắc của bản mới và nhắc `@plugin-creator` cùng tên plugin hiện có để sửa. Hoặc mở plugin → **••• → Edit**, thay nội dung, rồi **Save and publish** theo tài liệu; kiểm tra phạm vi truy cập vẫn riêng trước khi lưu và thử lại trong chat mới. Đây là thao tác lưu trong trình sửa, không phải gửi lên danh mục công khai của Platform.

## 2. Tải ZIP vào workspace được cấp quyền

[Hướng dẫn tải ZIP của OpenAI](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) nói “You need upload permission or access as an eligible workspace owner or administrator.” Đây là đường quản trị workspace trên **ChatGPT web**, không phải nút tải tệp trong một chat. Với **Business hoặc Enterprise**, kiểm tra quyền **Upload plugins** và **Use plugins** của workspace; quyền tải mặc định tắt trên Enterprise. Không có ma trận chính thức xác nhận tải ZIP riêng cho từng gói cá nhân Free, Go, Plus và Pro.

1. Lấy [dist/polyrefine-1.2.6.zip](../dist/polyrefine-1.2.6.zip). Dùng ZIP này, không dùng **Download ZIP** của toàn kho. Nếu tự sửa rules, tăng `VERSION` và chạy `python build.py` từ gốc kho để tạo ZIP phiên bản mới.
2. Trên ChatGPT web, mở **Admin console**, chọn đúng workspace → **Plugins → Add → Upload plugin**, rồi chọn ZIP. Nếu không có nút tải hoặc bị từ chối, hỏi quản trị viên; không chuyển sang cổng gửi duyệt công khai để thay thế.
3. Trước khi cài, kiểm tra đối tượng được cấp quyền và chính sách cài đặt của workspace. Không chọn **Installed** cho toàn workspace nếu chỉ cần dùng riêng. Nếu quản trị viên muốn phân phối nội bộ một plugin cục bộ, tài liệu [Package your plugin](https://developers.openai.com/plugins/build/plugins#share-a-local-plugin-with-your-workspace) chỉ rõ **Plugins → Personal → ••• → Publish**, rồi chọn các vai trò được phép. OpenAI nói việc này “doesn't publish it to the universal public Plugins Directory”; nội bộ workspace không đồng nghĩa chỉ mình bạn thấy.
4. **Cập nhật:** mở trang chi tiết của plugin đã tải → **Upload new version** nếu có và bạn có quyền sửa. Tải ZIP phiên bản mới, kiểm tra lại quyền truy cập và chạy thử trong chat mới. Nếu plugin do một nguồn quản lý (ví dụ marketplace GitHub), cập nhật tại nguồn thay vì tải đè thủ công.

### Cài từ thư mục cục bộ trên ChatGPT Desktop

Nếu dùng Desktop có hỗ trợ local marketplace, giải nén ZIP để lấy thư mục [public-plugin/](../public-plugin/) chứa `plugin.json` và `skills/`. [Tài liệu cài cục bộ](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually) hướng dẫn dùng marketplace cá nhân tại `~/.agents/plugins/marketplace.json`. Có thể yêu cầu `@plugin-creator` thêm thư mục đó vào marketplace cá nhân; nếu khai báo thủ công, theo mẫu OpenAI và trỏ `source.path` vào bản sao của thư mục đặt tại `~/.codex/plugins/polyrefine/` (ví dụ `./.codex/plugins/polyrefine` theo [mẫu đường dẫn](https://developers.openai.com/plugins/build/plugins#marketplace-metadata)). Không ghi đè các mục marketplace đang có. Khởi động lại ChatGPT Desktop, tìm plugin từ nguồn cục bộ trong **Plugins**, cài nếu cần và thử trong chat mới. Khi cập nhật, thay nội dung ở đúng thư mục mà marketplace trỏ tới, rồi khởi động lại. Không giả định bản cục bộ tự đồng bộ lên web, điện thoại hoặc mọi gói.

## 3. Cài skill riêng, không cần cả plugin

[Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) ghi standalone skills dành cho người dùng đủ điều kiện thuộc **Business, Enterprise, Healthcare và Edu**, tùy cấu hình. Tài liệu không liệt kê Free, Go, Plus hoặc Pro cho luồng này.

1. Mở **Plugins → Skills → Add**. Chọn **Create with editor** hoặc **Create with chat**, dùng [PROJECT-INSTRUCTIONS.md](../free-portable-pack/PROJECT-INSTRUCTIONS.md) làm nội dung quy tắc và làm theo lời nhắc cài.
2. Nếu được phép **Upload from your computer**, dùng skill trong [public-plugin/skills/polyrefine/](../public-plugin/skills/polyrefine/), giữ `SKILL.md` cùng thư mục `references/` vì tệp chính tham chiếu các tệp đó. Không dùng cả ZIP plugin ở cửa tải skill và không chỉ tải riêng `SKILL.md` rồi bỏ các tệp tham chiếu. Tài liệu Help không xác nhận dạng gói mà trình tải skill chấp nhận; nếu không thể nhập cả bộ, dùng trình editor/chat ở bước 1. Chờ hệ thống quét xong trước khi dùng bản tải lên.
3. Giữ quyền truy cập cho riêng bạn, không chia sẻ hoặc đăng vào thư viện workspace. Kiểm tra **Installed**. Khi có quy tắc mới, yêu cầu ChatGPT sửa skill hiện tại bằng tệp mới rồi kiểm tra bản đã cài; tài liệu không nêu nút tải bản mới riêng cho standalone skill.

## Nếu không có nút tạo hoặc cài

- **Project riêng (khuyến nghị):** mở **New project → Project settings → Instructions**, dán toàn bộ [PROJECT-INSTRUCTIONS.md](../free-portable-pack/PROJECT-INSTRUCTIONS.md), lưu rồi mở chat trong Project. Không chia sẻ Project. Khi cập nhật, thay toàn bộ hướng dẫn bằng tệp mới. [OpenAI hướng dẫn Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) cho tài khoản đã đăng nhập, tùy gói và workspace; có thể dùng trên Free, Go, Plus, Pro và Business nếu tính năng hiện.
- **Chat thường hoặc Temporary Chat:** gửi riêng [COMPACT-PROMPT.txt](../free-portable-pack/COMPACT-PROMPT.txt), đợi `Ready.` rồi gửi văn bản cần dịch. Với bản mới, dùng tệp mới trong chat mới. Xem [hướng dẫn sử dụng](USAGE.vi.md).
- **Custom GPT:** [OpenAI đang ngừng custom GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt); không thể tạo GPT mới trên tài khoản cá nhân Free, Go, Plus hoặc Pro. Nếu workspace vẫn cho tạo hoặc bạn có GPT còn được phép sửa, mở [GPTs](https://chatgpt.com/gpts), dán [PROJECT-INSTRUCTIONS.md](../free-portable-pack/PROJECT-INSTRUCTIONS.md) vào **Instructions**, thử trong **Preview** và chọn **Create** hoặc **Update**. Giữ [**Invite-only**](https://help.openai.com/en/articles/8798878-sharing-and-publishing-gpts) và không thêm người nhận. Nếu đã có GPT của mình và thấy **My GPTs → Migrate to plugin**, [FAQ chuyển đổi](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) nói bản chuyển đổi bắt đầu ở chế độ riêng; kiểm tra và dùng luồng cập nhật plugin sau khi chuyển đổi.

## Xác minh và quyền riêng tư

- Tài liệu không liệt kê xác minh danh tính nhà phát triển OpenAI Platform là bước tạo plugin bằng Plugin Creator, cài cục bộ, cài skill hay tải ZIP trong workspace được cấp quyền. **Developer mode** không phải bước cài được nêu cho plugin chỉ có skill này; [luồng kết nối MCP tùy chỉnh](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) phục vụ kết nối máy chủ, còn PolyRefine không cần MCP.
- [Bản nháp trên OpenAI Platform](https://developers.openai.com/plugins/deploy/submission) là luồng gửi duyệt công khai, yêu cầu chọn “verified **Developer identity**” khi tạo draft. Chưa tìm thấy tài liệu xác nhận nút **Test in ChatGPT** có thể cài riêng bản nháp skills-only. [Quy trình kiểm thử chính thức](https://developers.openai.com/plugins/deploy/connect-chatgpt#test-the-complete-plugin) hướng dẫn cài từ nguồn cục bộ. Nếu sau này muốn công bố, dùng [hướng dẫn riêng](PUBLISH-PLUGIN.vi.md).
- “Riêng” nói về phạm vi chia sẻ, không có nghĩa là nội dung không được xử lý hoặc lưu theo chính sách của ChatGPT. Kiểm tra dữ liệu và quyền trước khi đưa nội dung nhạy cảm vào bản dịch.
