# Daily Automatic Backup System – Python

## Project Overview

A Python-based automation tool that creates daily ZIP backups of a selected folder, prevents duplicate backups, deletes old backups after 7 days, and records activities in a log file.

## Features

- Automatic daily folder backups.
- ZIP file compression.
- Duplicate backup prevention.
- Automatic deletion of backups older than 7 days.
- Logging of successful backups.
- Logging of skipped backups.
- Logging of deleted backups and errors.
- Source folder validation.
- Automatic execution using Windows Task Scheduler.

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
├── .gitignore
│
├── test_files/
│   └── sample.txt
│
├── backups/          (created automatically)
└── automation.log    (generated automatically)
```

## How to Run

Open the project folder in the terminal.

Execute:

```bash
python backup.py --source test_files --backup-dir backups
```

## Automatic Scheduling

Windows Task Scheduler runs the Python script automatically every day.

**Task Name:** Daily Automatic Backup

**Frequency:** Daily at 9:00 AM.

## Automatic Cleanup

The program checks the backup directory and deletes matching ZIP backup files older than 7 days based on their modification time.

Original source files are not deleted by the cleanup function.

## Logging

The program maintains an `automation.log` file recording:

- Successful backup creation.
- Skipped duplicate backups.
- Deleted old backups.
- Backup errors.

## Error Handling

The application validates source folders, checks backup directory paths, prevents duplicate backups, and records errors.

## Future Improvements

- Email notifications.
- Cloud backup integration.
- Backup restoration functionality.
- Encrypted backups.
- Detailed backup reports.

## Author

Python Automation Project
