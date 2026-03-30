# Testing Rules

- Mỗi file `src/foo.py` phải có file test tương ứng `tests/test_foo.py`
- Theo AAA pattern: Arrange → Act → Assert
- Dùng pytest fixtures thay vì setUp/tearDown
- Mock external dependencies, không mock internal logic
- Test name phải mô tả hành vi: `test_should_return_error_when_input_empty`
