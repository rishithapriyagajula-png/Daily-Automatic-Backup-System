# Daily Task Automation – Python

## Project Overview

A Python-based automation tool that creates daily ZIP backups of a selected folder, prevents duplicate backups, automatically removes old backups, and records all activities in a log file.

## Features

- Automated daily folder backups.
- ZIP file compression.
- Duplicate backup prevention.
- Automatic cleanup of backups older than 7 days.
- Activity logging for successful backups and skipped backups.
- Logging of deleted backups and errors.
- Error handling for missing source folders.
- Daily scheduling using Windows Task Scheduler.

## Technologies Used

- Python 3
- os
- shutil
- time
- argparse
- datetime
- logging
- Windows Task Scheduler

## Project Structure

```text
daily-task-automation/
│
├── backup.py
├── README.md
├── automation.log
├── test_files/
└── backups/
    └── backup_YYYY-MM-DD.zip
```

## How to Run

Open the project folder in the terminal and execute:

```bash
python backup.py --source test_files --backup-dir backups
```

## Automatic Scheduling

Windows Task Scheduler is configured to execute the Python script automatically every day.

**Task Name:** Daily Automatic Backup

**Frequency:** Every day at 9:00 AM.

## Automatic Cleanup

The program automatically checks the backup directory and deletes ZIP backup files older than 7 days.

Original source files are not deleted by the cleanup function.

## Logging

The program maintains an `automation.log` file recording:

- Successful backup creation.
- Skipped duplicate backups.
- Deleted old backups.
- Errors during backup operations.

## Error Handling

The program validates source folders, prevents duplicate daily backups, checks folder paths, and records errors.

## Future Improvements

- Email notifications.
- Cloud backup integration.
- Backup restoration functionality.
- Encrypted backups.
- Detailed backup reports.

## Author

Python Automation Project

## Project Overview
A Python-based automation tool that creates daily ZIP backups of a selected folder.

## Features
- Automated folder backup
- ZIP file compression
- Daily scheduling using Windows Task Scheduler
- Duplicate backup prevention
- Error handling
- Activity logging

## Technologies Used
- Python 3
- argparse
- pathlib
- zipfile
- logging
- tempfile
- Windows Task Scheduler

## How to Run

```bash
python backup.py --source "test_files" --backup-dir "backups"
```

## Scheduling
Windows Task Scheduler is used to execute the Python script automatically every day.

## Error Handling
The program validates source folders, prevents duplicate daily backups and logs errors.

## Author
Python Automation Project