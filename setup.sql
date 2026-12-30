CREATE DATABASE IF NOT EXISTS bca_sem4_lab;
USE bca_sem4_lab;

CREATE TABLE IF NOT EXISTS students (
    roll_no INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    marks INT NOT NULL
) ENGINE=InnoDB;

INSERT IGNORE INTO students (roll_no, name, marks) VALUES
    (101, 'Asha', 84),
    (102, 'Dev', 76),
    (103, 'Mira', 91);
