CREATE TABLE Matches (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tournament_id INT NOT NULL,  -- Foreign key to Tournaments table
    team1_ids JSON,  -- JSON array of team IDs for team 1
    team2_ids JSON,  -- JSON array of team IDs for team 2
    result VARCHAR(255),
    FOREIGN KEY (tournament_id) REFERENCES Tournaments(id)
);