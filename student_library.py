import pymysql
from datetime import date

class DB:
    def __init__(self):
        self.conn = None
        try:
            self.conn = pymysql.connect(
                host="localhost",
                port=3306,
                user="root",
                password="123456",
                database="library",
                charset="utf8mb4"
            )
            self.cursor = self.conn.cursor()
        except Exception as e:
            print("数据库连接失败：", e)

    def close(self):
        if self.conn:
            self.cursor.close()
            self.conn.close()

class LibrarySystem:
    def __init__(self):
        self.db = DB()

    def login(self):
        """用户登录"""
        print("===== 登录 =====")
        username = input("账号：")
        pwd = input("密码：")
        sql = "SELECT * FROM _user WHERE username=%s AND _password=%s"
        self.db.cursor.execute(sql, (username, pwd))
        res = self.db.cursor.fetchone()
        if res:
            print("✅ 登录成功！")
            return True
        else:
            print("❌ 账号或密码错误")
            return False

    def add_book(self):
        """新增图书"""
        print("===== 添加图书 =====")
        name = input("书名：")
        author = input("作者：")
        price = float(input("价格："))
        stock = int(input("库存："))
        sql = "INSERT INTO book(bookname,author,price,stock) VALUES(%s,%s,%s,%s)"
        self.db.cursor.execute(sql, (name, author, price, stock))
        self.db.conn.commit()
        print("✅ 添加成功")

    def show_book(self):
        """查询所有图书"""
        print("===== 图书列表 =====")
        self.db.cursor.execute("SELECT * FROM book")
        rows = self.db.cursor.fetchall()
        print("编号\t书名\t作者\t价格\t库存")
        for r in rows:
            print(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{r[4]}")

    def borrow_book(self):
        """借阅图书"""
        bid = int(input("输入图书编号："))
        # 先查库存
        self.db.cursor.execute("SELECT bookname,stock FROM book WHERE bid=%s", (bid,))
        b = self.db.cursor.fetchone()
        if not b:
            print("❌ 不存在这本书")
            return
        bname, stock = b
        if stock <= 0:
            print("❌ 库存不足，无法借阅")
            return
        # 新增借阅记录
        today = date.today()
        self.db.cursor.execute(
            "INSERT INTO borrow(book_id,bookname,borrow_date) VALUES(%s,%s,%s)",
            (bid, bname, today)
        )
        # 库存 -1
        self.db.cursor.execute("UPDATE book SET stock = stock -1 WHERE bid=%s", (bid,))
        self.db.conn.commit()
        print(f"✅ 借阅成功：{bname}")

    def return_book(self):
        """归还图书"""
        print("===== 归还图书 =====")
        self.db.cursor.execute("SELECT * FROM borrow WHERE return_date IS NULL")
        records = self.db.cursor.fetchall()
        if not records:
            print("没有待归还记录")
            return
        for rec in records:
            print(f"借阅记录id:{rec[0]} | 书名:{rec[2]} | 借阅日期:{rec[3]}")
        rid = int(input("输入借阅记录ID："))
        today = date.today()
        # 标记归还日期
        self.db.cursor.execute("UPDATE borrow SET return_date=%s WHERE id=%s", (today, rid))
        # 库存 +1
        self.db.cursor.execute("SELECT book_id FROM borrow WHERE id=%s", (rid,))
        bid = self.db.cursor.fetchone()[0]
        self.db.cursor.execute("UPDATE book SET stock = stock +1 WHERE bid=%s", (bid,))
        self.db.conn.commit()
        print("✅ 归还完成")

    def show_borrow(self):
        """查看借阅记录"""
        print("===== 借阅记录 =====")
        self.db.cursor.execute("SELECT * FROM borrow")
        rows = self.db.cursor.fetchall()
        print("记录ID\t图书ID\t书名\t借阅日\t归还日")
        for r in rows:
            print(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{r[4]}")

    def run(self):
        if not self.login():
            return
        while True:
            print("\n===== 图书馆管理系统 =====")
            print("1. 添加图书")
            print("2. 查看全部图书")
            print("3. 借阅图书")
            print("4. 归还图书")
            print("5. 查看借阅记录")
            print("0. 退出")
            op = input("请选择功能：")
            if op == "1":
                self.add_book()
            elif op == "2":
                self.show_book()
            elif op == "3":
                self.borrow_book()
            elif op == "4":
                self.return_book()
            elif op == "5":
                self.show_borrow()
            elif op == "0":
                print("退出系统")
                self.db.close()
                break
            else:
                print("输入无效")

if __name__ == "__main__":
    app = LibrarySystem()
    app.run()
