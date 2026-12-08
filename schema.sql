
CREATE DATABASE IF NOT EXISTS cru_club_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cru_club_db;

-- ตารางเก็บรายชื่อชุมนุม
CREATE TABLE clubs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    club_name VARCHAR(150) NOT NULL,
    max_seats INT NOT NULL DEFAULT 30
);

-- ตารางเก็บข้อมูลการลงทะเบียนของนักเรียน
CREATE TABLE registrations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    birth_date DATE NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    grade_level VARCHAR(20) NOT NULL,
    club_id INT NOT NULL,
    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (club_id) REFERENCES clubs(id)
);

-- เพิ่มข้อมูลตัวอย่างชุมนุม
INSERT INTO clubs (club_name, max_seats) VALUES 
('ชุมนุมหุ่นยนต์และปัญญาประดิษฐ์ (CRU Robotics & AI)', 30),
('ชุมนุมดนตรีสากลและวงโยธวาทิต', 40),
('ชุมนุมถ่ายภาพและสื่อสร้างสรรค์', 25),
('ชุมนุมภาษาอังกฤษเพื่อการสื่อสาร (English Club)', 35),
('ชุมนุมบาสเกตบอล', 30);
