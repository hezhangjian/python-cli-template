import logging


def main(argv=None) -> int:
    log_format = "%(asctime)s %(levelname)s %(message)s"
    logging.basicConfig(level=logging.INFO, format=log_format)
    return 0
