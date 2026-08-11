import logging
import subprocess
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/pipeline.log"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

steps = [
    "src/extract_line_status.py",
    "src/validate_line_status.py",
    "src/transform_line_status.py",
    "src/load_line_status.py",
]

logger.info("Starting pipeline")

for step in steps:
    logger.info("Running %s", step)

    try:
        subprocess.run(
            [sys.executable, step],
            check=True
        )
    except subprocess.CalledProcessError:
        logger.exception("Pipeline failed while running %s", step)
        raise

logger.info("Pipeline completed successfully")