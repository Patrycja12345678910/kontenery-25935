CREATE TABLE IF NOT EXISTS posts (
                                     id SERIAL PRIMARY KEY,
                                     title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

INSERT INTO posts (title, content) VALUES
                                       ('Witaj w Blog Docker!', 'To jest pierwszy post stworzony automatycznie przy inicjalizacji bazy danych.'),
                                       ('Docker Compose', 'Docker Compose pozwala uruchamiać aplikacje wielokontenerowe jedną komendą.');