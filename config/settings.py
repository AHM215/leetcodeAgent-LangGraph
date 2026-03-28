from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # API Keys
    leetcode_session: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfYXV0aF91c2VyX2lkIjoiNjM3MzE4NyIsIl9hdXRoX3VzZXJfYmFja2VuZCI6ImFsbGF1dGguYWNjb3VudC5hdXRoX2JhY2tlbmRzLkF1dGhlbnRpY2F0aW9uQmFja2VuZCIsIl9hdXRoX3VzZXJfaGFzaCI6IjA4Y2M1Y2M3ZDk2Njg5YjdlM2Q2NGVkYmMxN2QwNTRhNWVjOWJjYzQzYmJhZmFhMDhjZDQ3NWY5NzlmNmJhNzgiLCJzZXNzaW9uX3V1aWQiOiJkOTE0YThlYyIsImlkIjo2MzczMTg3LCJlbWFpbCI6ImFobWVkLmhhZ3JhczIxNUBnbWFpbC5jb20iLCJ1c2VybmFtZSI6IkFITTIxNSIsInVzZXJfc2x1ZyI6IkFITTIxNSIsImF2YXRhciI6Imh0dHBzOi8vYXNzZXRzLmxlZXRjb2RlLmNvbS91c2Vycy9hdmF0YXJzL2F2YXRhcl8xNjg3NTYxMTcxLnBuZyIsInJlZnJlc2hlZF9hdCI6MTc3NDQyMDAwOCwiaXAiOiI0NS4yNDIuMjAzLjEwIiwiaWRlbnRpdHkiOiJkMThlNzMxMzdkMjFhNWY5YzkwZWVmNDUzMDJiOGZmMSIsImRldmljZV93aXRoX2lwIjpbIjVhMzMxYWI4OWVhZmVmOGI4NjFlZWY1ZmI4NWJiZjQ3IiwiNDUuMjQyLjIwMy4xMCJdfQ.TEVDzhOgJm0-vMfjP9p4aEwZC7xUjY2lGTk5ECvlORI"
    csrftoken: str = "huq0q7qY11n5FumyY6oLF9sfALTJD4at"
    
    # Solver settings
    max_attempts: int = 3
    default_language: str = "cpp"
    output_dir: str = "leetcode_solutions"
    
    # LLM settings
    model_name: str = "ollama/qwen3:4b"
    temperature: float = 0.1
    
    # Checkpoint settings
    use_checkpoints: bool = True
    checkpoint_db: str = "./checkpoints/leetcode.db"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()