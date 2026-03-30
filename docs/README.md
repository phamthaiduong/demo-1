# demo-1

Demo project minh hoạ Claude Code workflow chuẩn với Python.

## Cài đặt

```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest ruff mypy
```

## Chạy

```bash
# Tests
python -m pytest -v

# Lint
ruff check .

# Type check
mypy src/
```

## Claude Code

```bash
# Mở Claude Code trong project này
claude

# Các custom commands có sẵn:
/project:review        # Review code trước khi merge
/project:test-and-fix  # Chạy test và tự fix lỗi
/project:docstring     # Thêm docstrings còn thiếu
```
