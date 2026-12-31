-- jobsite.sql - one small database for one job. Six lists that know about each other
CREATE TABLE companies   (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, trade TEXT, foreman TEXT, insured_until TEXT);
CREATE TABLE areas       (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE tasks       (id INTEGER PRIMARY KEY, name TEXT NOT NULL, company INTEGER REFERENCES companies, area INTEGER REFERENCES areas,
                          start TEXT, finish TEXT, people INTEGER, done INTEGER DEFAULT 0);
CREATE TABLE rfis        (id INTEGER PRIMARY KEY, question TEXT NOT NULL, holds_up INTEGER REFERENCES tasks, needed_by TEXT, answered TEXT);
CREATE TABLE deliveries  (id INTEGER PRIMARY KEY, what TEXT NOT NULL, company INTEGER REFERENCES companies, day TEXT, hour TEXT, gate TEXT);
CREATE TABLE inspections (id INTEGER PRIMARY KEY, what TEXT NOT NULL, area INTEGER REFERENCES areas, day TEXT, passed INTEGER);

-- A view is a question you save, so nobody has to ask it twice
CREATE VIEW blocked AS
SELECT t.name AS task, a.name AS area, c.foreman, r.id AS rfi, r.question, t.start
FROM tasks t JOIN areas a ON a.id = t.area JOIN companies c ON c.id = t.company JOIN rfis r ON r.holds_up = t.id
WHERE r.answered IS NULL AND t.done = 0;
