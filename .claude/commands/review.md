---
description: Review code trong branch hiện tại trước khi merge
---
Review các thay đổi sau:

!`git diff --name-only main...HEAD 2>/dev/null || git diff --name-only HEAD~1`

Chi tiết diff:
!`git diff main...HEAD 2>/dev/null || git diff HEAD~1`

Kiểm tra theo thứ tự:
1. Type hints đầy đủ chưa
2. Docstrings có không
3. Logic errors hoặc edge cases bị bỏ sót
4. Test coverage cho code mới
5. Security issues (hardcoded secrets, SQL injection, v.v.)
6. Performance concerns

Trả về danh sách issues theo severity: CRITICAL / WARNING / SUGGESTION
