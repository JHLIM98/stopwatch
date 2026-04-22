import curses
import ctypes
import os

lib_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../backend/build/libstopwatch.so"))
lib = ctypes.CDLL(lib_path)

lib.sw_start.restype = None
lib.sw_stop.restype = None
lib.sw_reset.restype = None
lib.sw_get_elapsed_ms.restype = ctypes.c_longlong


def format_time(ms):
    minutes = ms // 60000
    seconds = (ms % 60000) // 1000
    centiseconds = (ms % 1000) // 10
    return f"{minutes:02d}:{seconds:02d}.{centiseconds:02d}"


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(10)

    running = False

    while True:
        ms = lib.sw_get_elapsed_ms()
        time_str = format_time(ms)

        stdscr.erase()
        h, w = stdscr.getmaxyx()

        stdscr.addstr(h // 2 - 1, (w - len(time_str)) // 2, time_str, curses.A_BOLD)

        status = "RUNNING" if running else "STOPPED"
        stdscr.addstr(h // 2 + 1, (w - 30) // 2, f"[s] start/stop  [r] reset  [q] quit")
        stdscr.addstr(h // 2 + 2, (w - len(status)) // 2, status)

        stdscr.refresh()

        key = stdscr.getch()
        if key == ord('s'):
            if running:
                lib.sw_stop()
            else:
                lib.sw_start()
            running = not running
        elif key == ord('r'):
            lib.sw_reset()
            running = False
        elif key == ord('q'):
            break


if __name__ == "__main__":
    curses.wrapper(main)
