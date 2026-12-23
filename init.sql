CREATE DATABASE IF NOT EXISTS library DEFAULT CHARSET utf8mb4;
USE library;

-- 用户表
CREATE TABLE IF NOT EXISTS _user (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    _password VARCHAR(50) NOT NULL
);

-- 图书表
CREATE TABLE IF NOT EXISTS book (
    bid INT AUTO_INCREMENT PRIMARY KEY,
    bookname VARCHAR(100) NOT NULL,
    author VARCHAR(50),
    price DECIMAL(10,2),
    stock INT DEFAULT 0
);

-- 借阅记录表
CREATE TABLE IF NOT EXISTS borrow (
    id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT NOT NULL,
    bookname VARCHAR(100),
    borrow_date DATE NOT NULL,
    return_date DATE DEFAULT NULL,
    FOREIGN KEY (book_id) REFERENCES book(bid)
);

INSERT INTO _user (username, _password) VALUES ('admin', '123456');