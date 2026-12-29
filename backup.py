"""Reliable daily ZIP backup automation."""

import argparse
import json
import logging
import os
import shutil
import time
import zipfile
from datetime import datetime
from pathlib import Path


def load_config(config_path):
    """Load settings from an external JSON configuration file."""
    path = Path(config_path).expanduser().resolve()
    with path.open("r", encoding="utf-8") as config_file:
        config = json.load(config_file)

    retention_days = int(config.get("retention_days", 7))
    if retention_days < 1:
        raise ValueError("retention_days must be at least 1")

    log_file = Path(config.get("log_file", "automation.log")).expanduser()
    if not log_file.is_absolute():
        log_file = path.parent / log_file

    return {
        "retention_days": retention_days,
        "log_file": str(log_file),
        "log_level": str(config.get("log_level", "INFO")).upper(),
    }


def configure_logging(config):
    """Configure file and console logging."""
    log_path = Path(config["log_file"])
    log_path.parent.mkdir(parents=True, exist_ok=True)
    level = getattr(logging, config["log_level"], logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_path, encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


def is_valid_zip(path):
    """Return True only when the ZIP archive can be read without errors."""
    try:
        with zipfile.ZipFile(path, "r") as archive:
            return archive.testzip() is None
    except (OSError, zipfile.BadZipFile):
        return False


def cleanup_old_backups(backup_dir, retention_days):
    """Delete completed backup archives older than the configured retention."""
    cutoff = time.time() - retention_days * 24 * 60 * 60
    for item in Path(backup_dir).iterdir():
        if item.is_file() and item.name.startswith("backup_") and item.suffix == ".zip":
            try:
                if item.stat().st_mtime < cutoff:
                    item.unlink()
                    logging.info("Deleted old backup: %s", item.name)
            except OSError:
                logging.exception("Could not delete old backup: %s", item)


def create_backup(source, backup_dir, retention_days):
    """Create one verified backup per day using an atomic final rename."""
    source_path = Path(source).expanduser().resolve()
    backup_path_dir = Path(backup_dir).expanduser().resolve()

    if not source_path.is_dir():
        raise NotADirectoryError(f"Source folder does not exist: {source_path}")

    try:
        if os.path.commonpath([str(source_path), str(backup_path_dir)]) == str(source_path):
            raise ValueError("Backup folder must be outside the source folder.")
    except ValueError as error:
        if "different drives" not in str(error).lower():
            raise

    backup_path_dir.mkdir(parents=True, exist_ok=True)
    cleanup_old_backups(backup_path_dir, retention_days)

    today = datetime.now().strftime("%Y-%m-%d")
    backup_name = f"backup_{today}"
    final_archive = backup_path_dir / f"{backup_name}.zip"
    temporary_base = backup_path_dir / f".{backup_name}.incomplete"
    temporary_archive = Path(str(temporary_base) + ".zip")

    if final_archive.exists():
        if is_valid_zip(final_archive):
            logging.info("Today's backup already exists and is valid. Skipping.")
            return
        logging.warning("Today's backup is corrupted; replacing it: %s", final_archive)
        final_archive.unlink()

    # Remove a leftover temporary archive from an earlier interrupted run.
    if temporary_archive.exists():
        temporary_archive.unlink()
        logging.warning("Removed incomplete archive from a previous run.")

    try:
        shutil.make_archive(
            str(temporary_base),
            "zip",
            root_dir=str(source_path),
        )
        if not is_valid_zip(temporary_archive):
            raise zipfile.BadZipFile("Newly created archive failed integrity check.")

        # Atomic rename: the final filename appears only after validation succeeds.
        os.replace(temporary_archive, final_archive)
        logging.info("Backup created and verified successfully: %s", final_archive)
    except Exception:
        logging.exception("Backup creation failed.")
        try:
            if temporary_archive.exists():
                temporary_archive.unlink()
                logging.warning("Removed incomplete temporary archive.")
        except OSError:
            logging.exception("Could not remove temporary archive: %s", temporary_archive)
        raise


def main():
    parser = argparse.ArgumentParser(description="Reliable daily folder backup tool")
    parser.add_argument("--source", required=True, help="Folder to back up")
    parser.add_argument("--backup-dir", required=True, help="Folder to store backups")
    parser.add_argument(
        "--config",
        default=str(Path(__file__).with_name("config.json")),
        help="Path to JSON configuration file (default: config.json beside this script)",
    )
    args = parser.parse_args()

    try:
        config = load_config(args.config)
        configure_logging(config)
        logging.info("Backup job started.")
        create_backup(args.source, args.backup_dir, config["retention_days"])
        logging.info("Backup job finished.")
    except Exception:
        logging.exception("Backup job failed. See README recovery instructions.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
