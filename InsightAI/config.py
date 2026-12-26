from pathlib import Path

APP_NAME = "InsightAI"
APP_SUBTITLE = "Intelligent Text Analytics & Context Understanding"
SENTIMENT_MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"
TOPIC_MODEL = "facebook/bart-large-mnli"
TOPICS = ["Technology", "Business", "Education", "Healthcare", "Entertainment"]
MAX_TEXT_CHARS = 4000
DB_PATH = Path(__file__).resolve().parent / "insightai.db"
LOG_DIR = "logs"
REPORT_DIR = "reports"
