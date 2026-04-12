# SysMon

SysMon is a lightweight terminal-based system monitoring tool written in Python.  
It displays real-time system metrics and running processes in an interactive interface.

## Features

- CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- Interactive process list
- Process sorting (CPU, Memory, PID, Name)
- Scrollable process viewer
- Kill running processes
- Simple terminal UI using curses

## Installation

Clone the repository:

```bash
git clone https://github.com/zix664/sysmonitor.git
cd sysmonitor

sudo pacman -S python-pipx ----in (Arch based system)

sudo apt install pipx --------in (Deb based system)

pipx ensurepath

#for instalation
pipx install .

#for use 
sysmon

