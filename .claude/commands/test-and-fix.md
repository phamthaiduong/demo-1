---
description: Chạy full test suite và tự fix các lỗi tìm được
---
Thực hiện theo thứ tự:

1. Chạy lint: `ruff check .`
2. Chạy type check: `mypy src/`
3. Chạy tests: `python -m pytest -v`

Với mỗi lỗi tìm được:
- Phân tích root cause
- Fix trực tiếp nếu rõ ràng
- Hỏi lại nếu fix có thể ảnh hưởng đến behavior

Sau khi fix xong, chạy lại toàn bộ để confirm clean.
