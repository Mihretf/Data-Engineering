CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;


CREATE TABLE books(
    book_id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255),
    author VARCHAR(255),
    genre VARCHAR(100),
    total_copies INT
);


CREATE TABLE users(
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255),
    email VARCHAR (255)
);


CREATE TABLE borrow_records(
    record_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT, 
    book_id INT, 
    borrow_date DATE, 
    return_date DATE, 
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (book_id) REFERENCES books(book_id)
);

INSERT INTO books (title, author, genre, total_copies) VALUES
('Atomic Habits', 'James Clear', 'Self-help', 5),
('The Hobbit', 'J.R.R. Tolkien', 'Fantasy', 3),
('Python Crash Course', 'Eric Matthes', 'Programming', 4);

-- Insert sample users
INSERT INTO users (name, email) VALUES
('Mihret Fekadu', 'mihret@example.com'),
('John Doe', 'john@example.com');

-- Insert borrow records
INSERT INTO borrow_records (user_id, book_id, borrow_date, return_date) VALUES
(1, 2, '2025-08-01', NULL), -- Book still borrowed
(2, 1, '2025-07-20', '2025-07-28'); -- Book returned