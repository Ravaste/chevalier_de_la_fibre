-- Table des équipes : C'est le coeur du jeu
CREATE TABLE IF NOT EXISTS team (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(50) UNIQUE NOT NULL,      -- Nom de l'équipe
    start_time DATETIME DEFAULT CURRENT_TIMESTAMP, -- Heure de début
    end_time DATETIME,                     -- Heure de fin (remplie à la fin)
    current_step INTEGER DEFAULT 1,        -- Étape actuelle (1 à 5)
    is_finished BOOLEAN DEFAULT 0          -- 1 si l'escape game est fini
);

-- Table des indices (Optionnelle : pour que le GM puisse suivre les indices envoyés)
CREATE TABLE IF NOT EXISTS clue_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    team_id INTEGER,
    clue_name TEXT,
    sent_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (team_id) REFERENCES team(id)
);

-- Insertion d'une équipe de test pour le Scoreboard
INSERT INTO team (name, current_step, is_finished) 
VALUES ('Equipe Alpha', 1, 0);