-- Seed data for teams
-- NOTE: This references a 'teams' table that doesn't exist in models.py
-- Claude created this in session 2 but the model was never added

INSERT INTO teams (name, lead_id, channel) VALUES
('Backend', 1, '#backend-team'),
('Frontend', 2, '#frontend-team'),
('DevOps', 4, '#devops-team');

INSERT INTO team_members (user_id, team_id, role) VALUES
(1, 1, 'lead'),
(3, 1, 'member'),
(2, 2, 'lead'),
(5, 2, 'member'),
(4, 3, 'lead');
