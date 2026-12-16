# Setup

The Arad traffic lab runs on macOS, on Linux, and on Windows 11 through WSL.

## What you need

- About 3 GB of free disk space.
- Python 3.10 or newer (tested with 3.14).
- A Claude account with access to Claude Code.
- The project folder, including `baseline/` and `scenarios/baseline/`.

## 1. Windows only: install WSL

Open PowerShell as administrator and run:

```powershell
wsl --install
```

Restart the computer, open **Ubuntu** from the Start menu, and create a user when asked. Every later command runs in the Ubuntu terminal. `sumo-gui` and `netedit` open as normal windows on Windows 11.

Copy the project folder into your Ubuntu home folder, for example `~/arad-metro`. A project folder under `/mnt/c/` runs slower.

## 2. Install Python

macOS, with [Homebrew](https://brew.sh):

```bash
brew install python@3.14
```

On a Mac with Apple Silicon, use the Homebrew in `/opt/homebrew`. A Python from an Intel Homebrew in `/usr/local` cannot install SUMO 1.29.0.

`sumo-gui` and `netedit` need XQuartz on macOS. Run this in the Terminal app, since it asks for your password, then log out and back in:

```bash
brew install --cask xquartz
```

Ubuntu (Linux and WSL):

```bash
sudo apt update && sudo apt install -y python3 python3-venv
```

## 3. Unpack the project folder

Unzip the project folder you received, for example to `~/arad-metro`. Unzipping keeps the file dates; the lab uses them to tell whether the baseline needs rebuilding.

```bash
cd ~/arad-metro
```

## 4. Create the Python environment

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

This installs SUMO 1.29.0 and the map libraries into `.venv/`, about 900 MB.

## 5. Check the installation

```bash
.venv/bin/sumo --version
```

```bash
.venv/bin/python tools/locate.py street "Revoluției"
```

The first command prints `Eclipse SUMO sumo 1.29.0`. The second prints the edges of Bulevardul Revoluției.

## 6. Install Claude Code

macOS, Linux and WSL:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Open a new terminal, then:

```bash
claude --version
```

## 7. Start working

```bash
cd ~/arad-metro
```

```bash
claude
```

Sign in when asked, then type `/new-scenario` and describe the change you want to try. `CLAUDE.md` lists the full workflow.

## Instructor: prepare the student copy

`.claude/settings.json` lets Claude run the lab's scripts and edit `scenarios/` without asking. `.claude/settings.student.json` adds rules that keep Claude out of `baseline/`, `scenarios/baseline/`, `tools/`, `data/`, `LBS2026/`, `.claude/` and `.venv/`.

In the copy you hand out, before zipping it:

```bash
cp .claude/settings.student.json .claude/settings.json
```

Leave out `.venv/`: every computer creates its own in step 4.

## Instructor: rebuild the baseline

Rebuilding is needed only for new OpenStreetMap data or new traffic volumes. It invalidates every student run.

Install osmium on macOS:

```bash
brew install osmium-tool
```

or on Ubuntu:

```bash
sudo apt install -y osmium-tool
```

Download `romania-latest.osm.pbf` from [Geofabrik](https://download.geofabrik.de/europe/romania.html) into `LBS2026/`. Remove `baseline/` and `scenarios/baseline/`, then run `/build-baseline` and `/build-demand` in Claude Code.
