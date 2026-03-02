INSERT IGNORE INTO Users (name, surname, email, birthdate) VALUES
('Charlotte', 'Scott', 'charlotte@example.com', '1987-09-03'),
('Daniel', 'Green', 'daniel@example.com', '1997-01-16'),
('Emily', 'Adams', 'emily@example.com', '1991-06-28'),
('Finn', 'Baker', 'finn@example.com', '1983-12-07'),
('Grace', 'Nelson', 'grace2@example.com', '1990-08-19'),
('Henry', 'Carter', 'henry2@example.com', '1985-05-12'),
('Isla', 'Mitchell', 'isla@example.com', '1996-03-24'),
('Jack', 'Parker', 'jack2@example.com', '1988-10-05'),
('Katherine', 'Evans', 'katherine@example.com', '1994-07-31'),
('Leo', 'Edwards', 'leo@example.com', '1982-11-18'),
('Mila', 'Collins', 'mila@example.com', '1999-06-02'),
('Nathan', 'Stewart', 'nathan@example.com', '1981-09-10'),
('Oliver', 'Sanchez', 'oliver@example.com', '1993-04-25'),
('Penelope', 'Morris', 'penelope@example.com', '1987-12-14'),
('Quentin', 'Rogers', 'quentin@example.com', '1992-08-07'),
('Ruby', 'Reed', 'ruby@example.com', '1986-05-29'),
('Samuel', 'Cook', 'samuel@example.com', '1998-03-01'),
('Thea', 'Morgan', 'thea@example.com', '1991-10-17'),
('Ulysses', 'Bell', 'ulysses@example.com', '1980-07-03'),
('Violet', 'Murphy', 'violet@example.com', '1995-02-20'),
('Wyatt', 'Bailey', 'wyatt@example.com', '1984-11-06'),
('Xenia', 'Rivera', 'xenia@example.com', '1997-06-19'),
('Yuliana', 'Cooper', 'yuliana@example.com', '1990-09-12'),
('Zachary', 'Richardson', 'zachary@example.com', '1983-04-27'),
('Aaron', 'Perez', 'aaron@example.com', '1992-12-10'),
('Bethany', 'Howard', 'bethany@example.com', '1988-06-05'),
('Caleb', 'Ward', 'caleb@example.com', '1995-02-18'),
('Destiny', 'Torres', 'destiny@example.com', '1981-08-22'),
('Ethan', 'Peterson', 'ethan@example.com', '1997-04-09'),
('Faith', 'Gray', 'faith@example.com', '1990-10-15'),
('Gavin', 'Ramirez', 'gavin@example.com', '1984-07-29'),
('Hannah', 'James', 'hannah@example.com', '1993-03-03'),
('Isaac', 'Watson', 'isaac@example.com', '1987-11-26'),
('Jocelyn', 'Brooks', 'jocelyn@example.com', '1996-05-17');

INSERT IGNORE INTO Tournaments (name, date, location, game_id) VALUES
('Summer Cup 2024', '2024-07-15', 'Madrid', 1),
('Winter Classic 2025', '2025-01-20', 'Barcelona', 2),
('Spring Open 2024', '2024-04-10', 'Seville', 3),
('Autumn Championship 2024', '2024-10-25', 'Valencia', 1),
('Regional Tournament', '2024-06-05', 'Bilbao', 2);


-- First, get the total number of users in the Users table
SET @user_count = (SELECT COUNT(*) FROM Users);

-- Then, use this variable in the INSERT statements to generate random IDs
INSERT IGNORE INTO Matches (tournament_id, team1_ids, team2_ids, result) VALUES
(1, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Team 1 wins'),
(1, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Team 2 wins'),
(2, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Draw'),
(2, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Team 1 wins'),
(3, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Team 2 wins'),
(4, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Team 1 wins'),
(5, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Draw');

INSERT IGNORE INTO Matches (tournament_id, team1_ids, team2_ids, result) VALUES
(1, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1, FLOOR(RAND() * @user_count) + 1), 'Team 2 wins'),  -- Team 1 has 2 teams, Team 2 has 3
(1, JSON_ARRAY(FLOOR(RAND() * @user_count) + 1), JSON_ARRAY(FLOOR(RAND() * @user_count) + 1), 'Team 1 wins'); -- Single team per "team"