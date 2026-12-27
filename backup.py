
import os
import time
import shutil
import logging
import argparse
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def cleanup_old_backups(backup_dir):
    """Delete backup ZIP files older than 7 days."""

    current_time = time.time()
    seven_days = 7 * 24 * 60 * 60

    for filename in os.listdir(backup_dir):

        if filename.startswith("backup_") and filename.endswith(".zip"):

            file_path = os.path.join(backup_dir, filename)

            if os.path.isfile(file_path):
                file_age = current_time - os.path.getmtime(file_path)

                if file_age > seven_days:
                    try:
                        os.remove(file_path)
                        logging.info(f"Deleted old backup: {filename}")

                    except OSError as error:
                        logging.error(
                            f"Could not delete {filename}: {error}"
                        )


def create_backup(source, backup_dir):
    """Create one backup per day."""

    try:
        source = os.path.abspath(source)
        backup_dir = os.path.abspath(backup_dir)

        # Safety checks
        if not os.path.isdir(source):
            logging.error(f"Source folder does not exist: {source}")
            print("Error: Source folder does not exist.")
            return

        if (backup_dir == source or
                os.path.commonpath([source, backup_dir]) == source):
            logging.error("Backup folder cannot be inside source folder.")
            print("Error: Backup folder must be outside source folder.")
            return

        os.makedirs(backup_dir, exist_ok=True)

        # Remove old backups
        cleanup_old_backups(backup_dir)

        # Today's backup name
        today = datetime.now().strftime("%Y-%m-%d")
        backup_name = f"backup_{today}"
        backup_path = os.path.join(backup_dir, backup_name + ".zip")

        # Skip duplicate backups
        if os.path.exists(backup_path):
            logging.info("Today's backup already exists. Skipping.")
            print("Today's backup already exists. Skipping.")
            return

        # Create backup
        shutil.make_archive(
            os.path.join(backup_dir, backup_name),
            "zip",
            root_dir=source
        )

        logging.info(f"Backup created successfully: {backup_path}")
        print(f"Backup created successfully: {backup_path}")

    except Exception as error:
        logging.exception(f"Backup failed: {error}")
        print(f"Backup failed: {error}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Automatic daily backup tool"
    )

    parser.add_argument(
        "--source",
        required=True,
        help="Folder to back up"
    )

    parser.add_argument(
        "--backup-dir",
        required=True,
        help="Folder to store backups"
    )

    args = parser.parse_args()

    create_backup(args.source, args.backup_dir)
