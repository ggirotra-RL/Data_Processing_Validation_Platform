"""Central logging helper used by application modules."""

import logging


def get_logger(name: str) -> logging.Logger:
    """Configure the root logging format once and return a named logger."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
    )
    return logging.getLogger(name)
