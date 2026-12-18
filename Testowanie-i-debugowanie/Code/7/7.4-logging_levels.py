import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("measurements")

values = []
logger.debug("Dane: %r", values)
if not values:
    logger.warning("Brak pomiarów")
logger.info("Koniec przeglądu")
