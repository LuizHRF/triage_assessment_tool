CREATE TABLE prompts (
    id SERIAL,
    name VARCHAR(60),
    prompt_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
)