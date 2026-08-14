CREATE TABLE tasks_board (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);
CREATE TABLE tasks_column (
    id INTEGER PRIMARY KEY,
    board_id INTEGER NOT NULL REFERENCES tasks_board(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    position INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE tasks_task (
    id INTEGER PRIMARY KEY,
    column_id INTEGER NOT NULL REFERENCES tasks_column(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    priority VARCHAR(10) NOT NULL,
    created_at DATETIME NOT NULL
);

SELECT c.id, c.name, COUNT(t.id) AS task_count
FROM tasks_column c
LEFT JOIN tasks_task t ON t.column_id = c.id
WHERE c.board_id = 1
GROUP BY c.id, c.name
ORDER BY c.position, c.id;

SELECT id, title, description, priority, created_at, column_id
FROM tasks_task
WHERE priority = 'High'
ORDER BY created_at DESC;
