import curses
from .sysmon import main


def run():
    curses.wrapper(main)

