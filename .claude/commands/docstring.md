---
description: Thêm docstrings còn thiếu cho toàn bộ project
---
Scan toàn bộ files trong src/:
!`find src/ -name "*.py" | head -20`

Với mỗi public function/class chưa có docstring:
- Thêm Google-style docstring
- Bao gồm: Args, Returns, Raises (nếu có)
- Ngắn gọn, mô tả behavior không phải implementation
