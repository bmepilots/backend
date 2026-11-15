ALTER TABLE study_attempts ADD COLUMN midterm_id VARCHAR(20) NOT NULL DEFAULT '1';
CREATE INDEX idx_study_midterm_history ON study_attempts(user_id, subject_id, midterm_id, created_at);
