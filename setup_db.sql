CREATE DATABASE IF NOT EXISTS telegram_uploader;
USE telegram_uploader;

CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE,
    group_id BIGINT,
    group_backup_id BIGINT
);

CREATE TABLE IF NOT EXISTS users (
