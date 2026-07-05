import logging
import os

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("AutomationFramework")

logger.setLevel(logging.INFO)

if not logger.handlers:

    formatter = logging.Formatter("%(asctime)s | %(levelname)-8s | %(message)s",datefmt="%d/%m/%Y %H:%M:%S")

    file_handler = logging.FileHandler("logs/automation.log",encoding="utf-8")

    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)