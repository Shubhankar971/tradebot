import logging


def setup_logger():
    logger = logging.getLogger("binance_app")
    logger.setLevel(logging.INFO)

    fh = logging.FileHandler("app.log")
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    fh.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(fh)

    return logger