# SCSS CTF

The Capture the Flag platform of the Shifa Cyber Security Society. It runs on CTFd with our own retro space theme.

The repo may be private. If cloning fails, ask the owner to add you as a collaborator on GitHub.

## Setup on Linux (Kali, Ubuntu)

### 1. Install Docker and git

Kali:

```bash
sudo apt update
sudo apt install -y docker.io docker-compose git
sudo systemctl enable --now docker
```

Ubuntu:

```bash
sudo apt update
sudo apt install -y docker.io docker-compose-v2 git
sudo systemctl enable --now docker
```

Check that it works:

```bash
sudo docker compose version
```

### 2. Download and start

```bash
git clone https://github.com/muhammadammar8642-hue/scss-ctf.git
cd scss-ctf
sudo docker compose up --build -d
```

The first run downloads a lot and can take a while on slow internet. Let it finish.

### 3. Log in

Wait a minute, then open http://127.0.0.1:8000 and log in with your organizer account (ask the team). The theme and challenges load by themselves, so there is no setup page.

## Setup on Windows 10 / 11

### 1. Install the tools

Open PowerShell as Administrator:

```powershell
wsl --install
winget install --id Git.Git -e
winget install --id Docker.DockerDesktop -e
```

Restart the PC. Then open Docker Desktop and wait until it says the engine is running. Virtualization must be enabled in the BIOS. If you're inside a virtual machine, turn on nested virtualization for it.

### 2. Download and start

Open a normal PowerShell window:

```powershell
git clone https://github.com/muhammadammar8642-hue/scss-ctf.git
cd scss-ctf
docker compose up --build -d
```

No `sudo` on Windows.

### 3. Log in

Wait a minute, then open http://127.0.0.1:8000 and log in with your organizer account (ask the team). The theme and challenges load by themselves, so there is no setup page.

## Everyday commands

Run these in the project folder. Linux users add `sudo` before `docker`.

```bash
docker compose up -d          # start
docker compose down           # stop, data is kept
docker compose logs -f ctfd   # watch the logs
git pull                      # get the latest changes
```

After a `git pull`, run `docker compose up --build -d`, then `apply_theme.py` again if the theme changed.

## Changing the theme

Files are in `custom-theme/`:

- `theme-header.html`: the CSS
- `theme-footer.html`: the moving stars (press M outside a text box to toggle them)
- `home-page.html`: the front page

Edit, run `apply_theme.py`, check it in the browser, then commit and push. The script overwrites the header, footer and home page in the admin panel.

## Challenges and users

These come from `seed/backup.zip` on the first start. After changing them, run `bash save.sh`. Only one person should edit at a time, because saving replaces the whole file.

To load a newer version into a copy you already have (this wipes that copy's data):

```bash
docker compose exec ctfd python import.py seed/backup.zip
docker compose restart ctfd
```

Linux users add `sudo`. The file holds flags and passwords, so keep this repo private.

## If something goes wrong

- **Port 80 already in use:** start without nginx using `docker compose up --build -d ctfd`, and keep using port 8000.
- **Page doesn't load:** wait a minute, then check `docker compose logs ctfd`.
- **Cannot connect to the Docker daemon:** start Docker Desktop (Windows) or run `sudo systemctl start docker` (Linux).

## Before going live

Change the default database passwords in `docker-compose.yml` before first start on a public server, and use HTTPS.

## Credits

Built on [CTFd](https://github.com/CTFd/CTFd) under the Apache 2.0 license. See `LICENSE`.
