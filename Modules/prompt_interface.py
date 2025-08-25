import psycopg2
import pandas as pd

class PromptInterface:
    def __init__(self, db_config):
        self.conn = psycopg2.connect(**db_config)
        self.cur = self.conn.cursor()

    def create_prompt(self, name, prompt_text):
        self.cur.execute(
            "INSERT INTO prompts (name, prompt_text) VALUES (%s, %s) RETURNING id;",
            (name, prompt_text)
        )
        prompt_id = self.cur.fetchone()[0]
        self.conn.commit()
        return prompt_id

    def read_prompt(self, prompt_id):
        self.cur.execute(
            "SELECT id, name, prompt_text, created_at FROM prompts WHERE id = %s;",
            (prompt_id,)
        )
        return self.cur.fetchone()

    def read_one_df(self, prompt_id):
        self.cur.execute(
            "SELECT id, name, prompt_text, created_at FROM prompts WHERE id = %s;",
            (prompt_id,)
        )
        row = self.cur.fetchone()
        columns = [desc[0] for desc in self.cur.description]
        return pd.DataFrame([row], columns=columns) if row else pd.DataFrame(columns=columns)

    def read_all(self):
        self.cur.execute(
            "SELECT id, name, prompt_text, created_at::date FROM prompts ORDER BY id;"
        )
        return self.cur.fetchall()
    
    def read_all_df(self):
        self.cur.execute(
            "SELECT id, name, prompt_text, created_at FROM prompts ORDER BY created_at DESC;"
        )
        rows = self.cur.fetchall()
        columns = [desc[0] for desc in self.cur.description]
        return pd.DataFrame(rows, columns=columns)

    def update_prompt(self, prompt_id, new_name, new_text):
        self.cur.execute(
            "UPDATE prompts SET name = %s, prompt_text = %s WHERE id = %s;",
            (new_name, new_text, prompt_id)
        )
        self.conn.commit()

    def delete_prompt(self, prompt_id):
        self.cur.execute(
            "DELETE FROM prompts WHERE id = %s;",
            (prompt_id,)
        )
        self.conn.commit()

    def close(self):
        self.cur.close()
        self.conn.close()

# Example usage:
# db_config = {
#     'dbname': 'your_db',
#     'user': 'your_user',
#     'password': 'your_password',
#     'host': 'localhost',
#     'port': 5432
# }
# interface = PromptInterface(db_config)
# prompt_id = interface.create_prompt("Prompt Name", "Example prompt")
# print(interface.read_prompt(prompt_id))
# print(interface.read_all())
# interface.update_prompt(prompt_id, "New Name", "Updated prompt")
# interface.delete_prompt(prompt_id)
# interface.close()