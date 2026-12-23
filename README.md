# student_library
基于 Python + MySQL 的图书管理系统

## 技术栈
- Python 3
- MySQL / PyMySQL
- SQL 参数化查询、外键关联

## 功能
- 用户登录校验
- 图书增删查（含价格、库存）
- 图书借阅与归还（自动扣减/恢复库存）
- 借阅记录查询

## 运行方法
1. 在 MySQL 执行 `init.sql` 建库建表
2. 安装依赖：`pip install pymysql`
3. 运行：`python student_library.py`
4. 默认登录账号：`admin` / `123456`