#!/usr/bin/env python3

import curses
import psutil
import time

def make_bar(percent, width=20):
    filled = int((percent / 100) * width)
    return "█" * filled + "░" * (width - filled)
def get_processes():
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes

def get_system_metrics():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    return cpu, memory, disk

def main(stdscr):

    curses.curs_set(0)
    stdscr.timeout(800)
    stdscr.keypad(True)

    selected = 0
    scroll_offset = 0
    sort_mode = "cpu"

    while True:

        stdscr.clear()

        height, width = stdscr.getmaxyx()

        processes = get_processes()
        cpu_usage, memory_usage, disk_usage = get_system_metrics()
        cpu_bar = make_bar(cpu_usage)
        mem_bar = make_bar(memory_usage)
        disk_bar = make_bar(disk_usage)
        if sort_mode == "cpu":
            processes.sort(key=lambda p: p['cpu_percent'], reverse=True)

        elif sort_mode == "memory":
            processes.sort(key=lambda p: p['memory_percent'], reverse=True)

        elif sort_mode == "pid":
            processes.sort(key=lambda p: p['pid'])

        elif sort_mode == "name":
            processes.sort(key=lambda p: (p['name'] or "").lower())

        stdscr.addstr(0, 0, "SYSMON (Phase 8)  -  q to quit")
        stdscr.addstr(1, 0, f"CPU  {cpu_bar} {cpu_usage:5.1f}%")
        stdscr.addstr(2, 0, f"RAM  {mem_bar} {memory_usage:5.1f}%")
        stdscr.addstr(3, 0, f"DISK {disk_bar} {disk_usage:5.1f}%")
        stdscr.addstr(5, 0, "NAME                 PID     CPU%    MEM%")
        stdscr.addstr(6, 0, "-" * 45)

        max_rows = height - 8

        visible_processes = processes[scroll_offset:scroll_offset + max_rows]

        for i, p in enumerate(visible_processes):

            name = (p['name'] or "N/A")[:20]
            pid = p['pid']
            cpu = p['cpu_percent']
            mem = p['memory_percent']

            line = f"{name:<20} {pid:<7} {cpu:>5.1f}% {mem:>6.1f}%"
            line = line[:width - 1]

            if scroll_offset + i == selected:
                stdscr.addstr(i + 7, 0, line, curses.A_REVERSE)
            else:
                stdscr.addstr(i + 7, 0, line)


        stdscr.addstr(height - 1, 0,
              "↑↓ Move  c:CPU  m:MEM  p:PID  n:NAME  k:Kill  q:Quit")
        stdscr.refresh()

        key = stdscr.getch()

        if key == ord('q'):
            break

        elif key == curses.KEY_UP:

            if selected > 0:
                selected -= 1

            if selected < scroll_offset:
                scroll_offset -= 1

        elif key == curses.KEY_DOWN:

            if selected < len(processes) - 1:
                selected += 1

            if selected >= scroll_offset + max_rows:
                scroll_offset += 1

        elif key == ord('c'):
            sort_mode = "cpu"

        elif key == ord('m'):
            sort_mode = "memory"

        elif key == ord('p'):
            sort_mode = "pid"

        elif key == ord('n'):
            sort_mode = "name"
        elif key == ord('k'):

            if len(processes) > 0:
                pid = processes[selected]['pid']

                try:
                    psutil.Process(pid).terminate()
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass

      


if __name__ == "__main__":
    curses.wrapper(main)