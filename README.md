# Duplicate File Finder

A lightweight, fast, and open-source Python script to find and clean up duplicate files on your system. 

## The Gap
Most duplicate file finders are heavy GUI applications full of ads, or they require expensive paid licenses. This project fills that gap by providing a CLI tool that is fast, secure, and completely free for developers and power users.

## Features
- Scans any directory recursively.
- Uses MD5 hashing to ensure files are identical.
- Dry-run mode by default (safe).
- Optional `--delete` flag to remove duplicates automatically.

## Usage
```bash
python duplicate_finder.py /path/to/your/folder