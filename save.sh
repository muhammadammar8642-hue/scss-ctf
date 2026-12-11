#!/bin/bash
set -e
mkdir -p seed
sudo docker compose exec ctfd python export.py /tmp/backup.zip
sudo docker compose cp ctfd:/tmp/backup.zip seed/backup.zip
git add -f seed/backup.zip
git commit -m "Update CTF content"
git push
