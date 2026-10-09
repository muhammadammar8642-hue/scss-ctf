# SCSS CTF

This is the CTF platform for the Shifa Cyber Security Society. It's CTFd 3.8.7 running in Docker, with a pixel-space theme on top.

The repo is private because it will hold challenge files and flags. Only people on the team should have access, so check with the maintainer before inviting anyone new.

## What's in the repo

The CTFd source and docker-compose.yml, plus a custom-theme folder with the header, footer and home page files for the retro look. If custom-theme isn't there yet, create it and drop those three files inside.

## Running it locally

You need Docker with Compose. Then:

```bash
git clone https://github.com/muhammadammar8642-hue/scss-ctf.git
cd scss-ctf
docker compose up -d
```

Open http://127.0.0.1:8000. The first start shows a setup wizard, so make your admin account there. `docker compose down` stops it. Your data sits in the .data folder, which Git ignores, so everyone ends up with their own users and scores.

## Putting the theme on a fresh CTFd

CTFd keeps theme settings in its database, which means the theme doesn't come along with the code. After a new install you paste it in by hand. Go to Admin, Config, Theme, put the header file in Theme Header and the footer file in Theme Footer, and click Update. Then open Pages, edit the index page in HTML mode and paste the home page file. Hard refresh with Ctrl+Shift+R. The fonts load from Google Fonts, so the machine needs internet, otherwise you get a plain fallback.

## How we work

Nobody pushes to main. Make a branch, push it, open a pull request, and let someone else read it before it gets merged. Pull when you sit down so you start from the latest code. Commit messages should say what changed, like "add two web challenges".

```bash
git pull
git checkout -b my-change
git add .
git commit -m "what I changed"
git push -u origin my-change
gh pr create --fill
```

## What stays out of Git

Passwords of any kind, including the Gmail app password used for CTFd email. The SECRET_KEY and the .env file. The .data folder, database dumps and export zips, since they hold player emails and password hashes. Real flags in commit messages or pull request titles, which are easy to leak in a screenshot.

Run `git status` before every commit and read the list. If something secret does get committed, tell the maintainer straight away. Deleting the file in a later commit doesn't remove it from the history, so the secret has to be changed as well.

## Things that catch people out

Challenges, users, scores and theme settings all live in the database. A challenge you add in the admin panel on your laptop won't show up on anyone else's copy. To share challenges through Git, use ctfcli and commit the challenge folders it creates.

Email for password reset and verification is set under Admin, Config, Email Notifications, and those details stay in the admin panel. For backups, use Admin, Config, Import & Export, and keep the zip somewhere private outside this repo.

## Maintainer

Muhammad Ammar, @muhammadammar8642-hue
