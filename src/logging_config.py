import logging


def setup_logging(level: int = logging.INFO) -> None:
    """Set up logging once for the whole project."""
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        force=True,
    )
