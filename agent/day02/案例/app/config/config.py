from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    # 使用阿里云DashScope API
    API_KEY = os.getenv("DASHSCOPE_API_KEY")
    BASE_URL = os.getenv("DASHSCOPE_BASE_URL")
    MODEL_NAME = "qwen-turbo"
    MAX_TOKENS = 2000
    TEMPERATURE = 0.7

    secret_key: str = "your-default-secret-key-here"  # 开发环境默认值
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30