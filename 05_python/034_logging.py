# py: configure logging with multiple levels, custom format, and write logs to both console and file

import logging


def main():
    # Configure logging: level, format, handlers
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        handlers=[
            logging.StreamHandler(),             # console
            logging.FileHandler("example_034.log")  # file
        ]
    )

    logger = logging.getLogger("my_app")

    logger.debug("This is a debug message (useful for devs).")
    logger.info("This is an info message.")
    logger.warning("This is a warning.")
    logger.error("This is an error.")
    logger.critical("This is a critical error!")

    # Logging exceptions
    try:
        1 / 0
    except ZeroDivisionError:
        logger.exception("Exception occurred")


if __name__ == "__main__":
    main()

