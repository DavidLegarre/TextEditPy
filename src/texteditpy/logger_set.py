import sys

from loguru import logger

# Modern, clean color format string for stderr/Console output
# Format: [Time] [Level] [Location:Line] - Message
CONSOLE_FORMAT = (
    "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
    "<level>{level: <8}</level> | "
    "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
    "<level>{message}</level>"
)


def setup_logger(
    log_level: str = "INFO",
) -> None:
    """Configures global Loguru logging setup.

    Args:
        log_level: Minimum logging level ('DEBUG', 'INFO', 'WARNING', 'ERROR').
        log_dir: Folder path to store log files. If None, file logging is disabled.
        rotation: File rotation threshold (e.g., '10 MB', '1 day').
        retention: How long to keep log files before auto-deleting them.
    """
    # 1. Remove standard default loguru handler
    logger.remove()

    # 2. Add custom colored console sink (stderr)
    logger.add(
        sys.stderr,
        level=log_level,
        format=CONSOLE_FORMAT,
        colorize=True,
        backtrace=True,
        diagnose=True,  # Shows variable values in stack traces during debug
    )


__all__ = ["setup_logger", "logger"]
