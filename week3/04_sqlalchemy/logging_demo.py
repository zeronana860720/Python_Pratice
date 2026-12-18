import logging

# logging.basicConfig(level=logging.INFO)
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(filename)s :%(lineno)d | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
# 基本設定 ,設定INFO會顯示INFO等級以上的訊息
# 自訂log格式

logger = logging.getLogger(__name__)
# logger:一個以目前模組名稱命名的 Logger
# __name__ 特殊變數 被其他模組匯入時，通常是該模組的名稱

logger.debug("Debug message")
logger.info("Game created")
logger.warning("Game not found")
logger.error("Database connection failed")
logger.critical("System is unavailable")

logger.debug("Debug message")
logger.info("Game created")
logger.warning("Game not found")
logger.error("Database connection failed")
logger.critical("System is unavailable")
