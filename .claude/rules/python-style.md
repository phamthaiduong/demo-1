# Python Style Rules

Áp dụng cho mọi file `.py` trong project.

- Dùng type hints cho tất cả parameters và return values
- Docstring bắt buộc cho public functions và classes (Google style)
- Không dùng `print()` trong src/ — dùng `logging.getLogger(__name__)`
- Ưu tiên dataclasses hoặc Pydantic models thay vì dict thuần
- Exception phải có message rõ ràng, không raise bare `Exception`
