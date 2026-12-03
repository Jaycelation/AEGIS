# AEGIS V1.0 | Multi-Agent Security Research Framework

Một bộ phát hành, hai workspace độc lập cho Claude Code. Một Security Manager đứng đầu mỗi case, điều phối các worker chuyên môn và giữ ledger. V1.0 kết hợp bản AEGIS tiền phát hành (bản nháp nội bộ V2) với các nguyên tắc evidence-first, phase handoff và pre-submission review từ hai repo mdpsec (xem SOURCES.md).

## Bắt đầu trên Windows PowerShell
Clone repo hoặc giải nén ZIP vào thư mục riêng. Chọn **một** edition ngay từ đầu, tùy quyền model hợp lệ và ngân sách. Không dùng edition còn lại như fallback khi một task bị từ chối.

```powershell
cd .\AEGIS\editions\defense
claude --version
Copy-Item inputs/scope.template.md inputs/scope.md
Copy-Item inputs/review-policy.template.md inputs/review-policy.md
# Dien scope.md va dua vao inputs/ cac artifact da duoc phep, da lam sach.
claude --agent security-manager --effort xhigh
```

Hoặc chọn `editions/standard` thay cho `editions/defense`. Nếu terminal đã ở thư mục gốc AEGIS, dùng `cd .\editions\defense`. Claude Code >= 2.1.292 để hỗ trợ effort theo từng lần gọi worker; kiểm tra `/agents`, `/tasks` và model thực tế. Đọc README của edition. Không trộn `.claude/agents/` của hai bản. Không bật chế độ bỏ qua quyền. Không dùng gateway không được phê duyệt cho tài liệu riêng tư.

## Các chế độ
- FAST: xử lý nhiều report ngắn, không bỏ quality gates.
- BALANCED: mặc định; Manager xhigh, specialist high/xhigh, native và white-box max mặc định khi độ khó phù hợp.
- DEEP: các phân tích offline khó; worker chuyên sâu max, Manager quản lý coverage và verifier độc lập.

## Workflow
W1 Triage & Reconstruction; W2 Report Writing; W3 Black/Grey-box Evidence Review; W4 Android/Software Reverse Review; W5 White-box Source Review; W6 Should I Submit (offline gate). W7 là lối tắt kết hợp W1/W2/W6 sau một workstream W3-W5 tùy chọn, không phải workflow tấn công tự động.

## Ví dụ giao việc
`W1 + W2 + W6; mode BALANCED; đọc inputs/; giữ nguyên tên gốc; xuất Full Log, Valid Only và Submission Queue.`

`W5; mode DEEP; review source cục bộ đã được cấp quyền; phân vùng module; ghi coverage và đối chiếu độc lập.`

`W6; review đúng một package report.md + brief.md; không sửa original; chỉ đánh giá evidence hiện có.`

## Kiểm tra cấu hình (tùy chọn, chạy bởi người dùng)
Từ thư mục gốc: `py -3 tools/check_bundle.py` (Python 3.9+; không cần thư viện ngoài). Kiểm tra offline file cấu hình, parity và cấu trúc; không gọi Claude, không truy cập mạng. Tạo manifest cho một report đã được làm sạch bằng `py -3 tools/preflight_package.py <package-path>` (chạy bởi người dùng, chỉ kiểm tra cấu trúc và hash, không xác nhận nội dung an toàn). Xem `tests/ACCEPTANCE.md` cho smoke test bằng dữ liệu tổng hợp. Bản này chưa được chạy với Claude Code hoặc API gateway thật.

## Phạm vi
Bộ này là hệ thống điều phối **review bảo mật phòng thủ trên artifact cục bộ**, không phải autonomous live pentest/scanner. Không thực thi binary, không tự động recon/probe, không replay token, không thu thập dữ liệu thật, không tạo exploit hay tự submit. Không nhập các helper/private infrastructure hoặc phase tấn công của upstream. Review report sử dụng chứng cứ đã được ghi nhận và không giả lập live validation. Tool allowlist và quy tắc Markdown không phải sandbox cứng; cấu hình local/global/managed, MCP và plugin cần được kiểm tra. Người dùng phải cấp đúng scope, bảo vệ dữ liệu và chịu trách nhiệm quyết định disclosure cuối cùng.
