import logging

LOG_FORMAT = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"

logger = logging.getLogger("ai_english_platform")


def resolve_log_level(log_level: str) -> int:
    return getattr(logging, log_level.upper(), logging.INFO)


def configure_logging(log_level: str = "INFO") -> None:
    resolved_log_level = resolve_log_level(log_level)
    logging.basicConfig(level=resolved_log_level, format=LOG_FORMAT)
    logging.getLogger().setLevel(resolved_log_level)
    logger.setLevel(resolved_log_level)
