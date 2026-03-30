# demo-1

Demo project Python minh hoạ Claude Code workflow chuẩn.

## Stack
- Python 3.11+
- pytest cho testing
- ruff cho linting + formatting
- mypy cho type checking

## Commands
- `python -m pytest` — chạy toàn bộ test suite
- `python -m pytest tests/test_main.py -v` — chạy test cụ thể
- `ruff check .` — lint
- `ruff format .` — format code
- `mypy src/` — type check

## Cấu trúc
- `src/` — source code chính
- `tests/` — test files (mirror cấu trúc src/)
- `docs/` — tài liệu bổ sung
- `.claude/` — cấu hình Claude Code

## Conventions
- Type hints bắt buộc cho mọi function
- Docstring theo Google style
- Test file đặt tên `test_<module>.py`
- Không dùng `print()` trong src/, dùng `logging` thay thế

## Quan trọng
- Không commit file `.env` hay credentials
- Chạy `ruff check .` và `mypy src/` trước khi commit
- Mỗi function phải có ít nhất 1 unit test tương ứng
