#=================================================
#  NAME    : MUHAMMAD ANFUS ARVA AS SAJAD
#  NIM     : 260404100096
#  PROGRAM : INFORMATION SYSTEMS
#  COURSE  : ALGORITHMS AND PROGRAMMING FUNDAMENTALS
#  CLASS   : D
#=================================================
#  FINAL PROJECT : LAUNDRY MANAGEMENT SYSTEM
#
#  Topic markers in comments:
#  [M1] arithmetic & logic     [M2] if elif else
#  [M3] looping, break, continue, pass
#  [M4] nested loop            [M5] functions, local & global variables
#  [M6] list & tuple           [M7] dictionary, set, try except
#=================================================
#  TABLE OF CONTENTS (number on the right = line number; in VS Code press Ctrl+G then type it)
#
#  Program flow : Main dashboard -> A Customer / B Admin / C Advance Day / E Reviews / D Exit
#
#  SETTINGS AND DATA
#      Import libraries ................................................................ 183-190
#      ANSI color codes ................................................................ 195-205
#      Service data (name, price per kg, wash duration) ................................ 210-213
#      Day names, month names, money denominations ..................................... 216-221
#      Supersonic price, bed sheet fee, discount and membership period ................. 223-227
#      Admin password ...................................................................... 228
#      Banned items list (set) ............................................................. 231
#      Member data, order history, reviews, order number ............................... 234-238
#      Today's date (from the laptop date) ................................................. 243
#
#  DISPLAY FUNCTIONS
#      Reading the terminal width ...................................................... 248-250
#      Spaces to center text ........................................................... 253-255
#      Printing one centered line ...................................................... 258-261
#      Left margin and print replacement (print_col) ................................... 267-281
#      Centered white input box (input replacement) .................................... 287-376
#          Centered typing (used for the name on the ticket) ........................... 330-338
#          Running the cat animation while waiting for typing .......................... 340-362
#          Reading Enter, Backspace, Ctrl+C keys ....................................... 363-376
#      Full-width divider line ......................................................... 379-381
#      Clearing the screen (draw from the top) ......................................... 384-393
#      Blank separator lines ........................................................... 396-399
#      Centered section title .......................................................... 402-405
#      Letter-by-letter typing animation ............................................... 408-420
#      Loading animation (spinner and progress bar) .................................... 423-434
#      Button fill colors .............................................................. 442-444
#      Printing colored cartoon buttons ................................................ 447-482
#      Printing the 3-line title board ................................................. 485-498
#      White-background receipt line ................................................... 501-507
#      Order status color (Picked Up / Not Picked Up) .................................. 510-514
#
#  DATE FUNCTIONS
#      Leap year check ................................................................. 519-521
#      Number of days in a month ....................................................... 524-527
#      Date plus n days ................................................................ 530-540
#      Difference between two dates (member days left) ................................. 543-548
#      Formula for the weekday name from a date ........................................ 551-558
#      Date format (Friday, 27 November 2026) .......................................... 561-563
#      Sunday check (shop closed) ...................................................... 566-567
#
#  HELPER AND CALCULATION FUNCTIONS
#      Money format (Rp30.000) ......................................................... 572-574
#      Number input with validation (try except) ....................................... 577-591
#      Yes / no question ............................................................... 594-602
#      Making the order code (LDR001) .................................................. 605-609
#      Calculating member days left .................................................... 612-617
#      Member status text and color .................................................... 620-632
#      Banned item check ............................................................... 635-637
#      Bed sheet / blanket check (extra fee) ........................................... 640-644
#      Printing the numbered item list ................................................. 647-655
#      Calculating the weight discount ................................................. 660-668
#      Counting bed sheets / blankets .................................................. 671-679
#      Calculating the laundry ready date .............................................. 682-687
#      Payment menu Cash / QRIS ........................................................ 690-742
#          QRIS display (amount must be exact) ......................................... 704-734
#          Cash validation ............................................................. 735-742
#      Printing change per denomination ................................................ 745-759
#      Bed sheet / blanket fee note .................................................... 764-766
#      Item list menu (add, insert, remove, sort) ...................................... 769-833
#      Printing the receipt ............................................................ 838-877
#
#  A. CUSTOMER
#      Showing the customer menu (buttons 0 to 5) .................................... 1654-1680
#          Customer menu drawing ..................................................... 1657-1664
#          Menu choice passed on to functions ........................................ 1666-1680
#      Cat shape in menus (used by customer and admin menus) ......................... 1441-1448
#      Menu top gap (change if the cat is cut off) ........................................ 1451
#      Drawing the menu: cat, title board, buttons ................................... 1454-1509
#          Cat, heart and star animation ............................................. 1494-1509
#      0. Shop info and rules ........................................................ 1174-1436
#          Drawing the info card ..................................................... 1180-1188
#          Drawing the cat and speech bubble ......................................... 1191-1218
#          Waiting for a key (Enter / arrows) while animating ........................ 1221-1294
#          Shop info text (4 pages) .................................................. 1297-1380
#              Page 1: services and calculation order ................................ 1301-1317
#              Page 2: weight discount, bed sheets / blankets ........................ 1319-1335
#              Page 3: membership and payment ........................................ 1337-1351
#              Page 4: banned items and day rules .................................... 1353-1380
#          Showing info page by page (forward / back) ................................ 1383-1436
#      1. New order .................................................................... 882-993
#          Choose service .............................................................. 898-903
#          Choose Supersonic ........................................................... 905-913
#          Laundry weight input ........................................................ 915-916
#          Fill the item list .......................................................... 918-928
#          Calculate price and discounts ............................................... 930-946
#          Showing the price details ................................................... 947-955
#          Payment ..................................................................... 957-963
#          Save to history ............................................................. 965-990
#          Print receipt ............................................................... 992-993
#      2. Pick up laundry ............................................................. 998-1018
#      3. Join member (VIP ticket) ................................................... 1023-1169
#          Big letter shapes for the name on the ticket .............................. 1027-1036
#          Turning the name into big letters ......................................... 1040-1052
#          Showing the member VIP ticket ............................................. 1055-1117
#              Ticket row layout ..................................................... 1090-1112
#              Ticket top gap (raise if cut off) ..................................... 1113-1115
#              Ticket appears row by row ............................................. 1116-1117
#          Name input in the middle of the ticket .................................... 1120-1141
#              Input box in the middle of the ticket ................................. 1130-1134
#              Name redrawn as big letters ........................................... 1135-1141
#          Member registration and payment process ................................... 1144-1169
#              Pay the membership fee ................................................ 1158-1162
#              Save the new member ................................................... 1163-1169
#      4. Rating and review .......................................................... 1518-1651
#          Calculating the average stars ............................................. 1530-1537
#          Full / empty star text .................................................... 1540-1542
#          Showing stars and review count on the dashboard ........................... 1545-1579
#          Rating and review form .................................................... 1582-1599
#          Showing review cards (button E) ........................................... 1602-1651
#
#  B. ADMIN
#      Admin login (3 attempts) ...................................................... 1865-1875
#      Showing the admin menu (buttons 1 to 6) ....................................... 1878-1908
#          Admin menu drawing ........................................................ 1881-1888
#          Menu choice passed on to functions ........................................ 1890-1907
#          Screen cleared, admin menu back at the top ..................................... 1908
#      1. Showing all order history .................................................. 1685-1698
#          Searching history by name ................................................. 1701-1709
#          Order history menu ........................................................ 1712-1727
#      2. Check member status ........................................................ 1778-1787
#      3. Showing the table of all members ........................................... 1797-1845
#          Drawing the table box ..................................................... 1826-1829
#          One box per member ........................................................ 1831-1845
#          Blue box row of the member table .......................................... 1790-1794
#      4. Deactivate member .......................................................... 1848-1860
#      5. Banned items (view, add, remove) ........................................... 1732-1773
#
#  C. ADVANCE DAY
#      Jump n days ahead (button C) .................................................. 1913-1918
#
#  D. MAIN DASHBOARD AND MAIN PROGRAM
#      Showing the main dashboard (program starts here) .............................. 2053-2112
#          Opening title ............................................................. 2056-2059
#          Dashboard loop ............................................................ 2061-2063
#          Showing the name board ......................................................... 2064
#          Showing the rating stars .................................................. 2065-2066
#          Showing the dashboard title and date ...................................... 2067-2076
#          Showing buttons A, B, C, E, D ............................................. 2077-2088
#          Dashboard choice input ......................................................... 2089
#          A : customer menu ......................................................... 2091-2096
#          B : login and admin menu .................................................. 2097-2100
#          C : advance day ........................................................... 2101-2104
#          E : view reviews .......................................................... 2105-2107
#          D : exit program .......................................................... 2108-2112
#      Letter shapes for the dashboard name board .................................... 1924-1931
#      Turning text into big block letters ........................................... 1939-1947
#      Drawing the LAUNDRY ARVA & ALI name board ..................................... 1950-1997
#      Cat-with-glasses animation on the name board .................................. 2000-2050
#
#  FREQUENTLY CHANGED SPOTS
#      Changing service prices and durations ............................................... 210
#      Changing Supersonic price, bed sheet fee, discount, membership period ............... 223
#      Changing the admin password ......................................................... 228
#      Changing the VIP ticket width ...................................................... 1023
#      Changing the VIP ticket text ....................................................... 1090
#      Ticket cut off at the top (ticket top gap) ......................................... 1113
#      Cat cut off in the menu (menu top gap) ............................................. 1451
#      Changing the customer menu buttons ................................................. 1658
#      Changing the admin menu buttons .................................................... 1882
#      Changing the main dashboard buttons ................................................ 2077
#=================================================

import datetime     # only used to read today's date from the laptop
import os           # to enable colors in the Windows terminal
import shutil       # to read the terminal width (centering)
import re           # to strip color codes when measuring text length
import random       # for twinkling stars
import sys          # for the typing animation (print without a new line)
import time         # for animation pauses
import textwrap     # to wrap long review comments

os.system("")       # trick: makes ANSI color codes work in Windows CMD / PowerShell

# ===== COLOR CODES (ANSI) =====
RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
GRAY = "\033[90m"
PURPLE = "\033[95m"
ORANGE = "\033[38;5;214m"
WHITE_BG = "\033[47;30m"    # white background, black text (for the receipt)

# ===== GLOBAL DATA [M5] (readable from all functions) =====

# [M6] tuple: (name, price per kg, normal duration (days), duration with Supersonic (days))
services = (("Wash Only", 4000, 1, 0),
            ("Wash & Dry", 5000, 2, 1),
            ("Wash & Iron", 7000, 3, 1),
            ("Iron Only", 4000, 1, 0))

# [M6] other tuples whose contents never change
day_names = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
month_names = ("January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December")
days_per_month = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
denominations = (100000, 50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100)
paid_items = ("bed sheet", "bedsheet", "blanket")    # items that carry an extra fee

supersonic_price = 5000     # extra per kg
bedding_price = 5000        # extra per 1 bed sheet / 1 blanket
member_discount = 10        # percent, taken off the FINAL TOTAL if the customer is a member
membership_price = 30000    # membership sign-up fee
membership_days = 30        # membership validity (days), after that it expires automatically
admin_password = "Admin1234"   # <- CHANGE THE ADMIN PASSWORD HERE (fixed, cannot be changed from the program)

# [M7] set: collection of items we do not accept (no duplicates)
banned_items = {"underpants", "bra", "boxers", "underwear"}

# [M7] dictionary
members = {}                # name -> {"joined": join date, "active": True / False}
history = {}                # order code -> dictionary of order data
reviews = []                # [M6] review list: each entry = dictionary {name, stars (1-5), comment, date}

order_number = 0            # order code counter (changed using 'global')

# [M6] dates are stored as a tuple (year, month, day)
# the date is taken automatically from the laptop's date when the program starts
laptop_date = datetime.date.today()
today = (laptop_date.year, laptop_date.month, laptop_date.day)


# ===== DISPLAY FUNCTIONS : ANIMATION, BUTTONS, RECEIPT =====

def screen_width():
    # current terminal width (assume 80 columns if it cannot be read)
    return shutil.get_terminal_size((80, 24)).columns


def center_pad(length):
    # left spaces so that text 'length' letters long sits in the middle of the screen
    return " " * max(0, (screen_width() - length) // 2)


def print_center(text, color=""):
    # print text centered (color codes inside the text are not counted in its length)
    length = len(re.sub(r"\033\[[0-9;]*m", "", text))
    print(center_pad(length) + color + text + RESET)


CONTENT_WIDTH = 70          # width of the program's content "column"; this column is placed in the middle of the screen


def margin():
    # left spaces so the content column sits in the middle of the screen
    return " " * max(0, (screen_width() - CONTENT_WIDTH) // 2)


def print_col(*parts, end="\n"):
    # replacement for print(): works exactly the same, but every line is shifted to the middle of the screen
    text = " ".join(str(x) for x in parts)
    result = []
    for line in text.split("\n"):              # [M3] [M6] process line by line
        if line == "":
            result.append("")
        else:
            result.append(margin() + line)
    print("\n".join(result), end=end)


INPUT_WIDTH = 40            # width of the white input box (grows by itself if the question is long)


def ask(message="", animation=None, fixed_left=None, fixed_width=None, style=None, centered=False, transform=None):
    # replacement for input(): a centered white box, what the user types stays inside the box.
    # plain input() cannot do this, so keys are read one by one and the box is redrawn.
    # 'animation' (optional) = function called every 0.25 s while waiting for typing (the cat moves).
    # 'fixed_left', 'fixed_width', 'style' (optional) = put the input box at a given position / size / color (e.g. inside the ticket).
    # 'centered' (optional) = typing is shown in the middle of the box; 'transform' (optional) = function that changes the letter style shown.
    parts = message.split("\n")
    for line in parts[:-1]:                     # lines before the question (if there is a \n)
        print_col(line)
    prompt = parts[-1]

    # fallback: if this is not a real terminal (e.g. IDLE), use plain input()
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return input(margin() + prompt)

    width = max(INPUT_WIDTH, len(prompt) + 8)   # all boxes are equally wide (wider only if the question is very long)
    left = center_pad(width)                    # left spaces so the box is in the middle of the screen
    if fixed_width != None:
        width = fixed_width
    if fixed_left != None:
        left = " " * fixed_left
    if style == None:
        style = WHITE_BG
    fits = width - len(prompt) - 3              # how many letters fit in the box (longer typing scrolls to the left)
    answer = ""

    try:
        import msvcrt                           # Windows
        windows = True
    except ImportError:
        import termios                          # Linux / Mac
        import tty
        import select
        windows = False
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        tty.setcbreak(fd)                       # read keys directly, without the terminal's built-in echo

    try:
        finished = False
        n = 0                                   # animation frame number
        while finished == False:                # [M3]
            shown = answer[-fits:] if len(answer) > fits else answer     # show only the tail of the typing
            if centered:
                fancy = transform(shown) if transform != None else shown
                content = " " * ((width - len(fancy)) // 2) + fancy      # typing is always in the middle of the box
            else:
                content = " " + prompt + shown
            # draw the white box, then put the cursor right at the end of the typing
            sys.stdout.write("\r" + left + style + content.ljust(width) + RESET)
            sys.stdout.write("\r" + f"\033[{len(left) + len(content)}C")
            sys.stdout.flush()

            while animation != None:                     # while waiting: move the animation
                animation(n)
                n += 1
                if windows:
                    if msvcrt.kbhit():
                        break
                    time.sleep(0.25)
                elif select.select([sys.stdin], [], [], 0.25)[0]:
                    break

            if windows:
                chunk = msvcrt.getwch()
                if chunk in ("\x00", "\xe0"):           # arrow keys etc: ignore
                    msvcrt.getwch()
                    chunk = ""
            else:
                chunk = os.read(fd, 1024).decode("utf-8", errors="ignore")
                if chunk.startswith("\x1b"):             # arrow keys etc: ignore
                    chunk = ""

            for ch in chunk:
                if ch == "\x03":                         # Ctrl+C
                    raise KeyboardInterrupt
                if ch in ("\r", "\n"):                   # Enter
                    finished = True
                    break
                if ch in ("\x7f", "\x08"):               # Backspace
                    answer = answer[:-1]
                elif ch.isprintable():                   # no limit on answer length
                    answer += ch
    finally:
        if windows == False:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)   # restore terminal settings
        sys.stdout.write(RESET + "\n")                       # turn white OFF BEFORE moving to the next line
        sys.stdout.flush()

    return answer


def full_line(color=""):
    # divider line as wide as the screen, from left edge to right edge
    print(color + "=" * screen_width() + RESET)


def new_screen():
    # push the old display up until it is gone from view (still scrollable),
    # then start drawing from the very top row
    if sys.stdout.isatty():
        rows = shutil.get_terminal_size((80, 24)).lines
        print("\n" * rows, end="")
        sys.stdout.write("\033[H")             # cursor back to the top-left corner
        sys.stdout.flush()
    else:
        spacer(5)


def spacer(count=3):
    # a few blank lines so the menus have more breathing room
    for i in range(count):
        print()


def heading(text, color=CYAN):
    # menu / section title, centered
    spacer(2)
    print_center(f"--- {text} ---", color)


def typewrite(text, color="", delay=0.02, centered=False):
    # typing animation: letters are printed one by one
    if centered:
        sys.stdout.write(center_pad(len(text)))   # left spaces appear immediately, without animation
    else:
        sys.stdout.write(margin())
    sys.stdout.write(color)
    for ch in text:                             # [M3]
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(RESET + "\n")
    sys.stdout.flush()


def loading(text, seconds=1.5):
    # loading animation: spinner + progress bar
    spin = "|/-\\"
    steps = 20
    for i in range(steps + 1):
        bar = "█" * i + "░" * (steps - i)
        percent = i * 100 // steps
        sys.stdout.write(f"\r{margin()}{CYAN}{text} {spin[i % 4]} [{bar}] {percent:>3}%{RESET}")
        sys.stdout.flush()
        time.sleep(seconds / steps)
    sys.stdout.write(f"\r{margin()}{GREEN}{text} ✔ [{'█' * steps}] 100%{RESET}\n")
    sys.stdout.flush()


# button fill colors (256-color codes) for each base color, so buttons look "cartoon-like"
FILL_COLORS = {GREEN: 78, BLUE: 75, YELLOW: 220, RED: 203, GRAY: 245,
               PURPLE: 177, CYAN: 87, ORANGE: 214}


def fill_color(color):
    # turn a text color (e.g. GREEN) into a 256-color number for the button fill
    return FILL_COLORS.get(color, 250)


def print_buttons(buttons):
    # buttons holds tuples (letter, text, color); printed in one row and centered
    # cartoon-style button: fully colored fill, rounded ends, a shadow underneath
    # if the terminal is too narrow, buttons automatically wrap to the next row
    # the function returns the number of rows printed (used to compute the cat position)
    width = 24                                  # button width
    gap = 2                                     # gap between buttons
    per_row = max(1, (screen_width() + gap) // (width + gap))
    printed = 0

    for start in range(0, len(buttons), per_row):      # [M4] nested loop: row, then buttons
        row = buttons[start:start + per_row]
        top = []
        middle = []
        bottom = []
        for letter, text, color in row:         # [M6] unpacking tuple
            w = fill_color(color)
            fg = f"\033[38;5;{w}m"              # letter color = button color
            bg = f"\033[48;5;{w}m"              # background = button color
            badge = f" {letter} "               # small white box holding the letter / number
            rest = width - len(badge) - 1 - len(text)
            pad_l = rest // 2
            pad_r = rest - pad_l
            top.append(" " + fg + "▄" * (width - 2) + RESET + " ")
            middle.append(bg + " " * pad_l
                          + "\033[48;5;231;38;5;16;1m" + badge
                          + bg + "\033[38;5;16;1m" + " " + text + " " * pad_r + RESET)
            bottom.append(" " + "\033[48;5;238m" + fg + "▀" * (width - 2) + RESET + " ")
        total = len(row) * width + (len(row) - 1) * gap
        left = center_pad(total)
        separator = " " * gap
        print(left + separator.join(top))
        print(left + separator.join(middle))
        print(left + separator.join(bottom))
        printed += 3
    return printed


def title_board(text, color=CYAN):
    # cartoon-style title board (3 rows), centered; returns 3 (number of rows)
    w = fill_color(color)
    fg = f"\033[38;5;{w}m"
    bg = f"\033[48;5;{w}m"
    content = f"✦  {text}  ✦"
    width = max(36, len(content) + 8)
    rest = width - len(content)
    pad_l = rest // 2
    left = center_pad(width)
    print(left + " " + fg + "▄" * (width - 2) + RESET)
    print(left + bg + " " * pad_l + "\033[38;5;16;1m" + content + " " * (rest - pad_l) + RESET)
    print(left + " " + "\033[48;5;238m" + fg + "▀" * (width - 2) + RESET)
    return 3


def receipt_line(text=""):
    # one receipt line: white background, black text, fixed width
    print(center_pad(42) + WHITE_BG + (" " + text).ljust(42) + RESET)


def receipt_rule(char):
    receipt_line(char * 40)


def status_color(status):
    # order status: green if picked up, red if not yet
    if status == "Picked Up":
        return GREEN + status + RESET
    return RED + status + RESET


# ===== DATE FUNCTIONS [M1] [M6] =====

def is_leap_year(year):
    # [M1] logical operators and, or
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def days_in_month(month, year):
    if month == 2 and is_leap_year(year):
        return 29
    return days_per_month[month - 1]


def add_days(date, n):
    year, month, day = date                     # [M6] unpacking tuple
    for i in range(n):
        day += 1
        if day > days_in_month(month, year):
            day = 1
            month += 1
            if month > 12:
                month = 1
                year += 1
    return (year, month, day)


def days_between(start, end):
    count = 0
    while start < end:                          # [M3] tuples are compared: year first, then month, then day
        start = add_days(start, 1)
        count += 1
    return count                                # 0 if the end date has already passed


def weekday_index(date):
    # formula to find the weekday from a date (no import needed)
    year, month, day = date
    offsets = (0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4)
    if month < 3:
        year -= 1
    w = (year + year // 4 - year // 100 + year // 400 + offsets[month - 1] + day) % 7   # [M1]
    return (w + 6) % 7                          # 0 = Monday ... 6 = Sunday


def format_date(date):
    year, month, day = date
    return f"{day_names[weekday_index(date)]}, {day} {month_names[month - 1]} {year}"


def is_sunday(date):
    return weekday_index(date) == 6


# ===== HELPER FUNCTIONS =====

def format_rp(amount):
    # [M5] amount and text here are local, they only live inside this function
    return "Rp" + f"{amount:,}".replace(",", ".")


def input_number(message, is_int, minimum, maximum):
    # [M3] while True + [M7] try except: keep repeating until the input is valid
    while True:
        try:
            if is_int:
                value = int(ask(message))
            else:
                value = float(ask(message))
            # [M1] logical operator or
            if value < minimum or value > maximum:
                print_center(f"{RED}Enter a number from {minimum} to {maximum}!{RESET}")
                continue            # [M3] skip the rest of the loop, ask for input again
            return value
        except ValueError:
            print_center(f"{RED}Input must be a number!{RESET}")


def confirm(question):
    # used before deleting something and for yes/no questions
    while True:
        reply = ask(f"{question} (y/n): ").strip().lower()
        if reply == "y":
            return True
        if reply == "n":
            return False
        print_center(f"{RED}Answer with y or n!{RESET}")


def make_code():
    # [M5] without the word 'global', order_number would be treated as a new local variable -> error
    global order_number
    order_number += 1
    return f"LDR{order_number:03d}"


def member_days_left(name):
    data = members.get(name)                    # [M7] get() -> None if the key does not exist
    if data == None or data["active"] == False:
        return 0
    limit = add_days(data["joined"], membership_days)
    return days_between(today, limit)           # 0 = expired / deactivated / not a member


def member_status_data(name):
    # result: (status text, color). green if active, red if expired / deactivated
    if members[name]["active"] == False:
        return ("Deactivated by admin", RED)
    left = member_days_left(name)
    if left > 0:
        return (f"Active ({left} days left)", GREEN)
    return ("Expired", RED)


def member_status(name):
    text, color = member_status_data(name)      # [M6] unpacking tuple
    return color + text + RESET


def item_allowed(item_name):
    # [M7] set membership check
    return item_name not in banned_items


def is_paid_item(item_name):
    for word in paid_items:                     # [M6] loop over a tuple
        if word in item_name:
            return True
    return False


def show_list(items):
    if len(items) == 0:
        print_col("   (item list is still empty)")
    else:
        for i in range(len(items)):
            if is_paid_item(items[i]):
                print_col(f"   {i + 1}. {items[i]}  {YELLOW}(+{format_rp(bedding_price)}){RESET}")
            else:
                print_col(f"   {i + 1}. {items[i]}")


# ===== CALCULATION FUNCTIONS [M1] [M2] =====

def weight_discount(weight):
    # weight discount: from 6 kg = 5%, every extra 1 kg adds 5%
    percent = 0
    if weight >= 6:
        percent = (int(weight) - 5) * 5
    # maximum weight discount is 30%
    if percent > 30:
        percent = 30
    return percent


def count_bedding(items):
    # [M4] nested loop: every item is checked against every bed sheet/blanket word
    count = 0
    for item in items:
        for word in paid_items:
            if word in item:
                count += 1
                break                           # [M3] one item only needs to be counted once
    return count


def ready_date(date_in, duration):
    date_ready = add_days(date_in, duration)
    # if it falls on a Sunday (closed) -> postponed to Monday
    if is_sunday(date_ready):
        date_ready = add_days(date_ready, 1)
    return date_ready


def pay(total):
    # result: (cash, method), or None if cancelled
    print_col("\nPayment method:")
    print_col("1. Cash")
    print_col("2. QRIS (exact amount only)")
    print_col("(type Cancel to cancel)")
    while True:
        method = ask("Choose method (1/2): ").strip()
        if method.lower() == "cancel":
            return None
        if method == "1" or method == "2":
            break
        print_center(f"{RED}Choose 1 or 2!{RESET}")

    if method == "2":
        heading("QRIS PAYMENT")
        print_col(f"Amount due: {format_rp(total)} (must be exact)")

    while True:
        if method == "1":
            text = ask("Cash (type Cancel to cancel): ")
        else:
            text = ask("QRIS amount (type Cancel to cancel): ")
        if text.strip().lower() == "cancel":
            return None
        # dots, commas, spaces, and 'Rp' are treated as decoration, so they are removed first
        # so that 100000, 100.000, 100,000, and Rp100.000 all work
        text = text.lower().replace("rp", "").replace(".", "").replace(",", "").replace(" ", "")
        try:                                    # [M7]
            cash = int(text)
        except ValueError:
            print_center(f"{RED}Input must be a number! (example: 100000 or 100.000){RESET}")
            continue
        if cash < 0:
            print_center(f"{RED}Amount cannot be negative!{RESET}")
            continue
        if cash == 0:
            print_center(f"{RED}Amount cannot be 0!{RESET}")
            continue
        if method == "2":
            if cash != total:
                print_center(f"{RED}QRIS payment must be exactly {format_rp(total)}!{RESET}")
                continue
            loading("Processing QRIS payment", 1.2)
            return (cash, "QRIS")
        if cash % 100 != 0:
            print_center(f"{RED}Cash must be a multiple of Rp100!{RESET}")
            continue
        if cash < total:
            print_center(f"{RED}Short by {format_rp(total - cash)}!{RESET}")
            continue
        loading("Processing payment", 1.0)
        return (cash, "Cash")


def show_change(change, receipt=False):
    # receipt=True -> printed with a white background (used on the receipt)
    lines = [f"Change        : {format_rp(change)}"]
    left = change
    # [M6] loop over the denominations tuple, from the largest
    for denomination in denominations:
        count = left // denomination    # [M1] integer division
        if count > 0:
            lines.append(f"            {count} x {format_rp(denomination)}")
            left = left % denomination  # [M1] remainder
    for text in lines:
        if receipt:
            receipt_line(text)
        else:
            print_col(text)


# ===== ITEM INPUT [M6] list: append, insert, remove, sort =====

def bedding_note():
    print_col(f"   {YELLOW}NOTE: there is an extra fee of {format_rp(bedding_price)} per bed sheet or blanket.{RESET}")
    print_col("   Still want to add it? If not, remove it via menu no. 3 (Remove item).")


def input_items():
    items = []                          # empty list
    while True:                         # [M3]
        heading("ITEM LIST")
        print_col("1. Add items (several allowed, separate with commas)")
        print_col("2. Insert an item at a specific position")
        print_col("3. Remove an item by name")
        print_col("4. Sort A-Z")
        print_col("5. View list")
        print_col("6. Done")
        choice = ask("Choose: ").strip()

        if choice == "1":
            typed = ask("Item name: ").lower()
            candidates = typed.split(",")
            for item in candidates:
                item = item.strip()
                if item == "":
                    continue                                        # [M3]
                if item_allowed(item) == False:
                    print_center(f"{RED}'{item}' is not accepted (banned item)!{RESET}")
                    continue
                items.append(item)                                  # [M6] add at the end
                print_center(f"{GREEN}'{item}' added.{RESET}")
                if is_paid_item(item):
                    bedding_note()

        elif choice == "2":
            item = ask("Item name: ").lower().strip()
            if item == "":
                print_center(f"{RED}Item name cannot be empty!{RESET}")
            elif item_allowed(item) == False:
                print_center(f"{RED}'{item}' is not accepted (banned item)!{RESET}")
            else:
                position = input_number(f"Position (1-{len(items) + 1}): ", True, 1, len(items) + 1)
                items.insert(position - 1, item)                    # [M6] insert
                print_center(f"{GREEN}'{item}' inserted at position {position}.{RESET}")
                if is_paid_item(item):
                    bedding_note()

        elif choice == "3":
            item = ask("Name of item to remove: ").lower().strip()
            if item in items:
                if confirm(f"Are you sure you want to remove '{item}' from the list?"):
                    items.remove(item)                              # [M6] remove by name
                    print_center(f"{GREEN}'{item}' removed.{RESET}")
                else:
                    print_center("Removal cancelled.")
            else:
                print_center(f"{RED}Item is not in the list!{RESET}")

        elif choice == "4":
            items.sort()                                            # [M6]
            print_center(f"{GREEN}List has been sorted.{RESET}")

        elif choice == "5":
            show_list(items)

        elif choice == "6":
            break                                                   # [M3] exit the loop

        else:
            print_center(f"{RED}Invalid menu!{RESET}")

    return items


# ===== RECEIPT (white background, black text) =====

def print_receipt(code, data, cash, change):
    print_col()
    receipt_rule("=")
    receipt_line("          LAUNDRY RECEIPT")
    receipt_rule("=")
    receipt_line(f"Code       : {code}")

    name_text = f"Customer   : {data['name']}"
    if data["is_member"]:
        name_text += " (Member)"
    receipt_line(name_text)

    service_text = f"Service    : {data['service']}"
    if data["supersonic"]:
        service_text += " (Supersonic)"
    receipt_line(service_text)

    receipt_line(f"Weight     : {data['weight']} kg")
    receipt_line("Items      :")
    # [M7] set removes duplicates, [M6] count counts how many of each
    for item in sorted(set(data["items"])):
        receipt_line(f"   - {item} x{data['items'].count(item)}")
    receipt_rule("-")
    receipt_line(f"Wash subtotal : {format_rp(data['subtotal'])}")
    receipt_line(f"Weight disc.  : {data['discount_pct']}% (-{format_rp(data['discount_amt'])})")
    receipt_line(f"Sheet/blanket : {data['bedding_count']} x {format_rp(bedding_price)} = {format_rp(data['bedding_fee'])}")
    if data["is_member"]:
        receipt_line(f"Amount        : {format_rp(data['amount'])}")
        receipt_line(f"Member disc.  : {member_discount}% (-{format_rp(data['member_discount_amt'])})")
    receipt_line(f"TOTAL         : {format_rp(data['total'])}")
    receipt_line(f"Pay method    : {data['method']}")
    receipt_line(f"Paid          : {format_rp(cash)}")
    if data["method"] == "Cash":
        show_change(change, True)
    else:
        receipt_line("Change        : - (QRIS paid exactly)")
    receipt_rule("-")
    receipt_line(f"Date in    : {format_date(data['date_in'])}")
    receipt_line(f"Ready on   : {format_date(data['date_ready'])}")
    receipt_rule("=")


# ===== CUSTOMER 1 : NEW ORDER =====

def new_order():
    new_screen()
    heading("NEW ORDER")
    name = ask("Customer name: ").strip().title()
    if name == "":
        print_center(f"{RED}Name cannot be empty!{RESET}")
        return

    is_member = member_days_left(name) > 0      # a member is only active during the validity period
    if is_member:
        print_center(f"{GREEN}Active member ({member_days_left(name)} days left)! {member_discount}% member discount at the end.{RESET}")
    elif name in members:
        print_center(f"{RED}Your membership is no longer active (expired/deactivated). Re-register in the Customer menu for the member discount.{RESET}")
    else:
        print_center(f"(Not a member yet? Join in the Customer menu, {format_rp(membership_price)} for {membership_days} days.)")

    # ----- choose service -----
    print_col("\nChoose a service:")
    for i in range(len(services)):
        print_col(f"{i + 1}. {services[i][0]} - {format_rp(services[i][1])}/kg ({services[i][2]} {'day' if services[i][2] == 1 else 'days'})")
    choice = input_number(f"Choice (1-{len(services)}): ", True, 1, len(services))
    service_name, price_kg, duration, duration_super = services[choice - 1]   # [M6] unpacking tuple

    # ----- supersonic (all services) -----
    supersonic = False
    print_center(f"Supersonic = laundry finished faster (+{format_rp(supersonic_price)}/kg)")
    if confirm("Use Supersonic?"):
        supersonic = True
        price_kg = price_kg + supersonic_price
        duration = duration_super       # 0 = same day, 1 = tomorrow
    else:
        pass                            # [M3] without Supersonic, price and duration stay normal

    # ----- weight -----
    weight = input_number("Laundry weight (kg): ", False, 0.1, 100)

    # ----- items -----
    item_list = input_items()
    if len(item_list) == 0:
        print_center(f"{RED}Item list is empty, order cancelled.{RESET}")
        return

    # [M7] set operation: double-check that no banned item slipped through
    flagged = set(item_list) & banned_items
    if len(flagged) > 0:
        print_col(f"{RED}There are banned items:{RESET}", flagged)
        return

    # ----- calculate price -----
    # order: (1) wash price -> (2) weight discount -> (3) add bed sheet/blanket -> (4) member discount at the end
    bedding_count = count_bedding(item_list)
    bedding_fee = bedding_count * bedding_price
    subtotal = int(weight * price_kg)
    percent = weight_discount(weight)
    discount_amt = subtotal * percent // 100
    amount = subtotal - discount_amt + bedding_fee  # amount before member discount

    member_discount_amt = 0
    if is_member:
        member_discount_amt = amount * member_discount // 100

    total = amount - member_discount_amt
    total = total - (total % 100)               # rounded down (multiple of 100)

    loading("Calculating details", 0.8)
    heading("DETAILS")
    print_col(f"Service       : {service_name}")
    print_col(f"Wash subtotal : {format_rp(subtotal)}")
    print_col(f"Weight disc.  : {percent}% (-{format_rp(discount_amt)})")
    print_col(f"Sheet/blanket : {bedding_count} x {format_rp(bedding_price)} = {format_rp(bedding_fee)}")
    if is_member:
        print_col(f"Amount        : {format_rp(amount)}")
        print_col(f"Member disc.  : {member_discount}% (-{format_rp(member_discount_amt)})")
    print_col(f"{BOLD}TOTAL         : {format_rp(total)}{RESET}")

    # ----- pay -----
    pay_result = pay(total)
    if pay_result == None:
        print_center(f"{RED}Order cancelled.{RESET}")
        return
    cash, method = pay_result                   # [M6] unpacking tuple
    change = cash - total

    # ----- save to history -----
    code = make_code()
    date_ready = ready_date(today, duration)

    # [M7] dictionary inside a dictionary
    history[code] = {
        "name": name,
        "is_member": is_member,
        "service": service_name,
        "supersonic": supersonic,
        "weight": weight,
        "items": item_list,
        "bedding_count": bedding_count,
        "subtotal": subtotal,
        "discount_pct": percent,
        "discount_amt": discount_amt,
        "bedding_fee": bedding_fee,
        "amount": amount,
        "member_discount_amt": member_discount_amt,
        "total": total,
        "method": method,
        "date_in": today,
        "date_ready": date_ready,
        "date_picked": None,
        "status": "Not Picked Up"
    }

    loading("Printing receipt", 1.0)
    print_receipt(code, history[code], cash, change)


# ===== CUSTOMER 2 : PICK UP LAUNDRY =====

def pickup_laundry():
    new_screen()
    heading("PICK UP LAUNDRY")
    print_col(f"Today: {format_date(today)}")
    code = ask("Order code: ").strip().upper()

    try:
        data = history[code]                    # [M7] KeyError if the code does not exist
    except KeyError:
        print_center(f"{RED}Order code not found!{RESET}")
        return

    # [M2] checks in order
    if data["status"] == "Picked Up":
        print_center(f"{YELLOW}This laundry has already been picked up.{RESET}")
    elif today < data["date_ready"]:
        print_center(f"{RED}Laundry is not ready yet. Ready on {format_date(data['date_ready'])}.{RESET}")
    else:
        data["status"] = "Picked Up"
        data["date_picked"] = today
        print_center(f"{GREEN}{data['name']}'s laundry was picked up successfully. Thank you!{RESET}")


# ===== CUSTOMER 3 : JOIN MEMBER (VIP ticket) =====

TICKET_WIDTH = 60            # width of the ticket content (between the two vertical lines)


# big 3-row letters made from box-drawing characters, so they look the same in any terminal font
TICKET_FONT = {
    "A": ("╔═╗", "╠═╣", "╩ ╩"), "B": ("╔╗ ", "╠╩╗", "╚═╝"), "C": ("╔═╗", "║  ", "╚═╝"),
    "D": ("╔╦╗", "║║ ", "═╩╝"), "E": ("╔═╗", "║╣ ", "╚═╝"), "F": ("╔═╗", "╠╣ ", "╚  "),
    "G": ("╔═╗", "║ ╦", "╚═╝"), "H": ("╦ ╦", "╠═╣", "╩ ╩"), "I": ("╦", "║", "╩"),
    "J": ("  ╦", "  ║", "╚═╝"), "K": ("╦╔═", "╠╩╗", "╩ ╩"), "L": ("╦  ", "║  ", "╩═╝"),
    "M": ("╔╦╗", "║║║", "╩ ╩"), "N": ("╔╗╔", "║║║", "╝╚╝"), "O": ("╔═╗", "║ ║", "╚═╝"),
    "P": ("╔═╗", "╠═╝", "╩  "), "Q": ("╔═╗", "║ ║", "╚═╬"), "R": ("╦═╗", "╠╦╝", "╩╚═"),
    "S": ("╔═╗", "╚═╗", "╚═╝"), "T": ("╔╦╗", " ║ ", " ╩ "), "U": ("╦ ╦", "║ ║", "╚═╝"),
    "V": ("╦  ╦", "╚╗╔╝", " ╚╝ "), "W": ("╦ ╦", "║║║", "╚╩╝"), "X": ("╚╗╔╝", " ╠╣ ", "╔╝╚╗"),
    "Y": ("╦ ╦", "╚╦╝", " ╩ "), "Z": ("╔═╗", " ╔╝", "╚═╝"), " ": ("   ", "   ", "   "),
}


def ticket_name_letters(text):
    # turn the name into big 3-row letters. result = list of 3 strings (every row the same length)
    rows3 = ["", "", ""]
    for h in text.upper():
        pattern = TICKET_FONT.get(h, ("   ", " " + h + " ", "   "))   # other characters (digits, dots) are shown normally
        width_h = max(len(x) for x in pattern)
        for i in range(3):
            rows3[i] += pattern[i].ljust(width_h) + " "
    rows3 = [x.rstrip() for x in rows3]
    max_width = max(len(x) for x in rows3)
    if max_width > TICKET_WIDTH - 4:                # too long: use one normal row
        return ["", text.upper()[:TICKET_WIDTH - 4], ""]
    return [x.ljust(max_width) for x in rows3]


def member_ticket():
    # draw the VIP ticket. result = (row number of the name, number of ticket rows, ticket left spaces)
    # or None if the screen is too narrow
    w = TICKET_WIDTH
    if screen_width() < w + 4:
        return None
    BG = "\033[48;5;233m"                      # black ticket fill
    GOLD = "\033[38;5;220m"
    DARK_GOLD = "\033[38;5;178m"
    DIM = "\033[38;5;245m"
    BRIGHT = "\033[38;5;255m"
    bold = "\033[1m"
    normal = "\033[22m"
    left = center_pad(w + 2)

    def length(text):
        return len(re.sub(r"\033\[[0-9;]*m", "", text))

    def row(text=""):
        # one ticket row, content centered
        rest = w - length(text)
        pad_l = rest // 2
        return left + BG + DARK_GOLD + "║" + " " * pad_l + text + BG + " " * (rest - pad_l) + DARK_GOLD + "║" + RESET

    def row_left(text):
        rest = w - length(text)
        return left + BG + DARK_GOLD + "║" + text + BG + " " * rest + DARK_GOLD + "║" + RESET

    pattern = random.Random(7)                  # random barcode but always the same
    barcode = "".join(pattern.choice("█▌▎█▍▏█▊ █▌ ▎") for i in range(44))

    info = (GOLD + bold + "VALID " + str(membership_days) + " DAYS" + normal + DIM + "   ✦   "
            + GOLD + bold + "DISCOUNT " + str(member_discount) + "%" + normal + DIM + "   ✦   "
            + GOLD + bold + format_rp(membership_price) + normal)

    rows = [
        left + DARK_GOLD + "╔" + "═" * w + "╗" + RESET,
        row(),
        row(GOLD + "✦ ✧ ✦" + DIM + "   ─────────   " + GOLD + "✦ ✧ ✦"),
        row(GOLD + bold + "LAUNDRY  ARVA & ALI" + normal),
        row(BRIGHT + bold + "V I P   M E M B E R" + normal),
        row(DIM + "exclusive membership card"),
        row(),
        left + DARK_GOLD + BG + "╟" + "┄" * w + "╢" + RESET,
        row(DIM + "─  M E M B E R   N A M E  ─"),
        None,                                   # <- row where the name is typed (big letters use 3 rows from here)
        row(),
        row(),
        row(),
        left + DARK_GOLD + BG + "╟" + "┄" * w + "╢" + RESET,
        row(info),
        row(),
        row(DIM + barcode),
        row(DIM + "N O .  " + str(900100 + len(members) + 1) + "   ·   " + format_date(today)),
        left + DARK_GOLD + "╚" + "═" * w + "╝" + RESET,
    ]
    name_row = rows.index(None)
    rows[name_row] = row_left("")               # empty for now, the input box is filled in later
    spacer(4)                                   # lower the ticket a bit so the top is not cut off
    for b in rows:
        print(b)
        time.sleep(0.04)                        # ticket appears row by row
    return (name_row, len(rows), len(left), row, GOLD, bold, normal)


def ask_ticket_name():
    # ask for the name directly INSIDE the ticket. if the screen is narrow / not a real terminal: a normal box
    result = member_ticket()
    if result == None or not (sys.stdin.isatty() and sys.stdout.isatty()):
        return ask("Name: ").strip().title()
    number, height, left, row, GOLD, bold, normal = result
    box_width = TICKET_WIDTH - 10               # input box in the middle of the ticket (equal left-right)
    up = height - number                        # from the bottom of the ticket up to the name row
    sys.stdout.write(f"\033[{up}A\r")
    sys.stdout.flush()
    name = ask("", None, left + 1 + 5, box_width, "\033[48;5;236m" + GOLD + bold,
               True, lambda t: " ".join(t.upper())).strip().title()
    # redraw the name row so it looks neat (without the gray box), then go down to the bottom of the ticket
    shown = name[:TICKET_WIDTH - 12] if name != "" else "..."
    sys.stdout.write("\033[1A\r")                # go up to the name row, rewrite it as big letters
    for piece in ticket_name_letters(shown):
        sys.stdout.write(row(GOLD + bold + piece + normal) + "\n")
    down = height - number - 3                  # then go down to the bottom of the ticket
    if down > 0:
        sys.stdout.write(f"\033[{down}B\r")
    sys.stdout.flush()
    return name


def register_member():
    new_screen()
    name = ask_ticket_name()
    if name == "":
        print_center(f"{RED}Name cannot be empty!{RESET}")
        return

    left = member_days_left(name)
    if left > 0:
        print_center(f"{GREEN}{name} is still an active member ({left} days left).{RESET}")
        return
    if name in members:
        print_center("Previous membership is no longer active, this is a re-registration.")

    pay_result = pay(membership_price)          # uses the same pay() function
    if pay_result == None:
        print_center(f"{RED}Registration cancelled.{RESET}")
        return
    cash, method = pay_result
    members[name] = {"joined": today, "active": True}       # [M7] dictionary inside a dictionary
    until = add_days(today, membership_days - 1)
    print_center(f"{GREEN}{name} is now an official member until {format_date(until)}.{RESET}")
    if method == "Cash":
        show_change(cash - membership_price)
    else:
        print_center("Paid via QRIS (exact), no change.")


# ===== CUSTOMER 0 : SHOP INFO & RULES =====

CARD_WIDTH = 66            # width of the card (box) on the shop info pages

# [M6] tuple: symbols for the twinkling stars (blank = star off)
STARS = (YELLOW + "✦", CYAN + "✧", "\033[97m*", YELLOW + "·", " ", " ", " ")


def card(title, rows, color):
    # one card: box with rounded corners, title on the top line, content inside
    left = center_pad(CARD_WIDTH + 2)
    print(left + color + "╭─ " + BOLD + title + RESET + color + " " + "─" * (CARD_WIDTH - len(title) - 3) + "╮" + RESET)
    for text in rows:
        content = text[:CARD_WIDTH - 2].ljust(CARD_WIDTH - 2)
        print(left + color + "│" + RESET + " " + content + " " + color + "│" + RESET)
        time.sleep(0.03)                        # rows appear one by one
    print(left + color + "╰" + "─" * CARD_WIDTH + "╯" + RESET)


def draw_cat(n, row0, col, star_positions, speech=""):
    # draw the cat head + stars on frame n (absolute position on screen)
    # if 'speech' is not empty, the cat "talks" through a bubble below it
    eyes = "o.o"
    if n % 12 in (8, 9):                        # every 12 frames, the cat blinks one eye
        eyes = "-.o"
    body = ("/\\_/\\".center(9), f"=( {eyes} )=", "> ^ <".center(9))
    out = "\0337"                               # save cursor position
    for i in range(len(body)):                  # [M3]
        out += f"\033[{row0 + i};{col}H" + ORANGE + BOLD + body[i] + RESET
    if n % 12 == 9:                             # when blinking, a small heart appears
        out += f"\033[{row0};{col + 10}H" + RED + "♥" + RESET
    else:
        out += f"\033[{row0};{col + 10}H "
    if speech != "":                            # speech bubble below the cat
        bubble_inner = " " + speech + " "
        bubble_w = len(bubble_inner) + 2
        bubble_left = max(1, col - 9)
        tail = col + 4 - bubble_left            # position of the bubble's tail right below the cat
        bubble_top = "╭" + "─" * (tail - 1) + "┴" + "─" * (bubble_w - tail - 2) + "╮"
        out += f"\033[{row0 + 3};{bubble_left}H" + YELLOW + bubble_top + RESET
        out += f"\033[{row0 + 4};{bubble_left}H" + YELLOW + "│" + RESET + GREEN + BOLD + bubble_inner + RESET + YELLOW + "│" + RESET
        out += f"\033[{row0 + 5};{bubble_left}H" + YELLOW + "╰" + "─" * (bubble_w - 2) + "╯" + RESET
    for row, column in star_positions:          # randomly twinkling stars
        out += f"\033[{row};{column}H" + random.choice(STARS) + RESET
    out += "\0338"                              # restore cursor position
    sys.stdout.write(out)
    sys.stdout.flush()


def wait_animated(text, cat, can_go_back=False, right_arrow_next=True):
    # white centered label, then the cat animates until the user presses a key:
    #   Enter / right arrow -> "next" (right arrow only if right_arrow_next=True)
    #   left arrow          -> "back" (only if can_go_back=True)
    # cat = (row, column, star_positions, speech) or None if the screen is too small
    sys.stdout.write(center_pad(len(text) + 2) + WHITE_BG + " " + text + " " + RESET)
    sys.stdout.flush()

    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        input()                                 # fallback: not a real terminal
        return "next"

    try:
        import msvcrt                           # Windows
        windows = True
    except ImportError:
        import termios                          # Linux / Mac
        import tty
        import select
        windows = False
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        tty.setcbreak(fd)

    result = "next"
    try:
        n = 0
        finished = False
        while finished == False:                # [M3]
            if cat != None:
                draw_cat(n, cat[0], cat[1], cat[2], cat[3])
            n += 1
            if windows:
                time.sleep(0.25)
                while msvcrt.kbhit() and finished == False:
                    key = msvcrt.getwch()
                    if key in ("\x00", "\xe0"):             # arrow key: the second code decides the direction
                        direction = msvcrt.getwch()
                        if direction == "K" and can_go_back:         # left arrow
                            result = "back"
                            finished = True
                        elif direction == "M" and right_arrow_next:  # right arrow
                            result = "next"
                            finished = True
                    elif key in ("\r", "\n"):
                        result = "next"
                        finished = True
            else:
                ready = select.select([sys.stdin], [], [], 0.25)[0]
                if ready:
                    keys = os.read(fd, 1024).decode("utf-8", errors="ignore")
                    i = 0
                    while i < len(keys) and finished == False:
                        if keys.startswith(("\x1b[D", "\x1bOD"), i):        # left arrow
                            if can_go_back:
                                result = "back"
                                finished = True
                            i += 3
                        elif keys.startswith(("\x1b[C", "\x1bOC"), i):      # right arrow
                            if right_arrow_next:
                                result = "next"
                                finished = True
                            i += 3
                        elif keys[i] in ("\r", "\n"):                       # Enter
                            result = "next"
                            finished = True
                        else:
                            i += 1
    finally:
        if windows == False:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        sys.stdout.write("\n")
        sys.stdout.flush()
    return result


def build_info_pages():
    # result: list of pages, each page = list of cards (title, content, color)
    # all numbers are read from the global data, so if prices / the banned list change, the info changes too

    # --- page 1 : services + calculation order ---
    rows = [f"{'Service':<14}{'Price':<13}{'Normal':<9}{'Supersonic':<12}"]
    for name, price, duration, duration_super in services:       # [M6] unpacking tuple
        if duration_super == 0:
            when = "today"
        else:
            when = "tomorrow"
        rows.append(f"{name:<14}{format_rp(price) + '/kg':<13}{str(duration) + (' day' if duration == 1 else ' days'):<9}{when:<12}")
    rows.append("")
    rows.append(f"✦ Supersonic: +{format_rp(supersonic_price)}/kg, finishes faster (all services)")
    services_card = ("SERVICES & PRICES", rows, CYAN)

    order_card = ("PRICE CALCULATION ORDER",
                  ["1) Weight x price per kg (+ Supersonic if chosen)",
                   "2) Minus the weight discount",
                   "3) Plus the bed sheet/blanket fee",
                   f"4) Member: minus another {member_discount}% of that amount"], GREEN)

    # --- page 2 : weight discount + bed sheets/blankets ---
    cuts = []
    for kg in range(5, 11):                             # [M3] range
        cuts.append(f"{kg} kg: {weight_discount(kg)}%")
    cuts.append(f"11+ kg: {weight_discount(11)}%")
    discount_card = ("WEIGHT DISCOUNT",
                     ["From 6 kg: 5% off, +5% for every extra kg (max. 30%).",
                      "Applies to wash fees only, not to bed sheets/blankets.",
                      "",
                      "   ".join(cuts[:4]),
                      "   ".join(cuts[4:])], YELLOW)

    bedding_card = ("BED SHEETS & BLANKETS",
                    [f"Extra fee of {format_rp(bedding_price)} per bed sheet or blanket.",
                     "Counted automatically when items are added to the list.",
                     "Changed your mind? Remove the item before pressing Done.",
                     "Pillowcases & bolster covers are free of charge."], PURPLE)

    # --- page 3 : membership + payment ---
    membership_card = ("MEMBERSHIP",
                       [f"Sign up via the Customer menu, fee {format_rp(membership_price)}.",
                        f"Valid for {membership_days} days, then expires (you can re-register).",
                        f"{member_discount}% off the FINAL TOTAL (bed sheets/blankets included).",
                        "Member discount is applied after the weight discount.",
                        "Admin can deactivate a membership at any time."], BLUE)

    payment_card = ("PAYMENT",
                    ["Total is rounded down to a multiple of Rp100.",
                     "Cash: multiples of Rp100, must not be less than the total.",
                     "   Change is shown with a breakdown by denomination.",
                     "QRIS: the amount must be EXACT, no change is given.",
                     "You can type 100000 or 100.000.",
                     "Type Cancel to cancel before paying."], YELLOW)

    # --- page 4 : banned items + day rules ---
    banned = []
    current = ""
    for item in sorted(banned_items):                   # [M7] set sorted into a list
        piece = "✗ " + item
        if current == "":
            current = piece
        elif len(current) + 3 + len(piece) <= 58:
            current += "   " + piece
        else:
            banned.append(current)
            current = piece
    if current != "":
        banned.append(current)
    if len(banned) == 0:
        banned = ["(none yet)"]
    banned_card = ("BANNED ITEMS (we do not accept)", banned, RED)

    rules_card = ("DATES, HOLIDAYS & PICKUP",
                  ["Sunday is a HOLIDAY: no orders, pickups or member sign-ups.",
                   "If laundry is ready on a Sunday, pickup moves to Monday.",
                   "Pick up laundry using the order code on your receipt.",
                   "Orders that have been placed CANNOT BE CANCELLED."], CYAN)

    return [[services_card, order_card],
            [discount_card, bedding_card],
            [membership_card, payment_card],
            [banned_card, rules_card]]


def shop_info():
    pages = build_info_pages()
    total = len(pages)
    number = 0
    while number < total:                               # [M3] one screen per page, can go forward & back
        new_screen()
        full_line(CYAN)
        typewrite("✦  OUR SHOP INFO & RULES  ✦", CYAN + BOLD, 0.02, True)
        full_line(CYAN)
        print()
        height = 4
        for card_title, card_rows, card_color in pages[number]:      # [M6] unpacking tuple
            card(card_title, card_rows, card_color)
            height += len(card_rows) + 2
        print()
        dots = " ".join("●" if i == number else "○" for i in range(total))
        print_center(f"Page {number + 1}/{total}    {dots}", YELLOW)
        print()
        height += 4

        last = number == total - 1
        speech = ""
        if last:
            speech = "Have a good day! ♥"              # the cat greets on the last page

        # the cat only appears if the screen is wide and tall enough
        cat = None
        size = shutil.get_terminal_size((80, 24))
        if size.columns >= CARD_WIDTH + 2 + 40 and size.lines > height + 1:
            row0 = 5
            col = size.columns - 14
            candidates = []
            for r in range(row0 - 1, row0 + 6):             # [M4] nested loop: row x column
                for c in range(col - 8, col + 13):
                    in_cat = row0 <= r <= row0 + 2 and col - 1 <= c <= col + 11
                    in_bubble = speech != "" and r >= row0 + 3     # keep stars off the bubble area
                    if in_cat == False and in_bubble == False:
                        candidates.append((r, c))
            cat = (row0, col, random.sample(candidates, 12), speech)

        # the key hint text changes with the page
        if last:
            hint = "← Previous    Enter Back to menu"
        elif number == 0:
            hint = "Enter / → Next"
        else:
            hint = "← Previous    Enter / → Next"

        direction = wait_animated(hint, cat, number > 0, last == False)
        if direction == "back":
            number -= 1                                 # left arrow: previous page
        else:
            number += 1                                 # Enter / right arrow: next page
    new_screen()


# ===== MENU DISPLAY WITH A TALKING CAT =====

def cat_shape(n, eyes, blink_eyes, color):
    # three rows of the cat's body on frame n (every 12 frames the cat blinks)
    m = eyes
    if n % 12 in (8, 9):
        m = blink_eyes
    return (color + BOLD + "/\\_/\\".center(9) + RESET,
            color + BOLD + f"=( {m} )=" + RESET,
            color + BOLD + "> ^ <".center(9) + RESET)


MENU_TOP_GAP = 4          # number of blank rows above the cat (change this number to move it up / down)


def show_cat_menu(title, title_color, button_rows, speech, cat_color, eyes, blink_eyes):
    # prints: cat + speech bubble, title board, then the buttons.
    # result = animation function (attached to ask) or None if the screen is too small.
    # the cat position is computed RELATIVE to the input row, so it stays correct even after the screen has scrolled.
    block_width = 10 + len(speech) + 4          # cat (9) + connector (1) + bubble
    room = center_pad(block_width)
    left = len(room)
    body = cat_shape(0, eyes, blink_eyes, cat_color)
    line = "─" * (len(speech) + 2)

    spacer(MENU_TOP_GAP)                        # lower the display from the top edge so the cat is not cut off
    print()                                     # blank row (place for stars)
    print(room + body[0] + " " + YELLOW + "╭" + line + "╮" + RESET)
    print(room + body[1] + YELLOW + "─┤ " + RESET + GREEN + BOLD + speech + RESET + YELLOW + " │" + RESET)
    print(room + body[2] + " " + YELLOW + "╰" + line + "╯" + RESET)
    print()                                     # blank row (place for stars)
    title_board(title, title_color)
    print_col()
    buttons_height = 0
    for row in button_rows:
        buttons_height += print_buttons(row)

    # number of rows from the cat's first row to the input row (including 1 blank row from ask)
    up = 4 + 3 + 1 + buttons_height + 1

    size = shutil.get_terminal_size((80, 24))
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return None
    if size.columns < block_width + 22 or size.lines < up + 3:
        return None                             # screen too small: the cat stays still

    # star positions: left / right of the cat and in the two blank rows above-below
    candidates = []
    for r in range(-1, 4):                      # [M4] nested loop: row x column
        for c in range(left - 7, left + block_width + 9):
            in_block = 0 <= r <= 2 and left + 1 <= c <= left + block_width
            if in_block == False and c >= 1:
                candidates.append((r, c))
    stars = random.sample(candidates, 14)

    def animation(n):
        out = "\0337"                           # save cursor position (in the input box)
        shape = cat_shape(n, eyes, blink_eyes, cat_color)
        for i in range(3):                      # [M3]
            out += "\0338" + f"\033[{up - i}A" + f"\033[{left + 1}G" + shape[i]
        heart = " "
        if n % 12 == 9:                         # when blinking, a small heart appears
            heart = RED + "♥" + RESET
        out += "\0338" + f"\033[{up}A" + f"\033[{left + 9}G" + heart
        for r, c in stars:                      # randomly twinkling stars
            out += "\0338" + f"\033[{up - r}A" + f"\033[{c}G" + random.choice(STARS) + RESET
        out += "\0338"                          # restore cursor to the input box
        sys.stdout.write(out)
        sys.stdout.flush()

    return animation


# ===== CUSTOMER MENU =====

# ===== CUSTOMER 4 : RATING & REVIEW + STARS ON THE DASHBOARD =====

# [M6] tuple: pixel image of 1 star (9 columns x 8 pixel rows). '#' = lit pixel.
# 2 pixel rows are merged into 1 text row using half-block characters (▀ ▄ █)
STAR_SHAPE = ("....#....",
              "...###...",
              "#########",
              ".#######.",
              "..#####..",
              "..#####..",
              ".###.###.",
              ".##...##.")
STAR_FILLED_COLOR = "\033[38;5;220;1m"        # golden yellow
STAR_EMPTY_COLOR = "\033[38;5;242m"           # gray (empty star)


def average_rating():
    # average stars from all reviews, rounded to a multiple of 0.5 (so half stars are possible)
    if len(reviews) == 0:
        return 0.0
    total = 0
    for r in reviews:                           # [M3]
        total += r["stars"]
    return round(total / len(reviews) * 2) / 2


def star_text(value):
    # small 1-row stars for the review card, e.g. 4 -> ★★★★☆
    return YELLOW + "★" * value + GRAY + "☆" * (5 - value) + RESET


def show_stars():
    # 5 big stars under the name board + the text "X Reviews". result = number of rows printed
    value = average_rating()
    count = len(reviews)
    left = center_pad(5 * 9 + 4 * 2)
    print()
    for row in range(4):                        # [M4] nested loop: text row x star x column
        pieces = []
        for i in range(5):
            fill = min(1.0, max(0.0, value - i))    # 1 = full, 0.5 = half, 0 = empty
            text = ""
            for col in range(9):
                top = STAR_SHAPE[row * 2][col] == "#"
                bottom = STAR_SHAPE[row * 2 + 1][col] == "#"
                if top and bottom:
                    ch = "█"
                elif top:
                    ch = "▀"
                elif bottom:
                    ch = "▄"
                else:
                    text += " "
                    continue
                if fill >= 1 or (fill == 0.5 and col <= 4):
                    text += STAR_FILLED_COLOR + ch + RESET
                else:
                    text += STAR_EMPTY_COLOR + ch + RESET
            pieces.append(text)
        print(left + "  ".join(pieces))
    if count == 0:
        print_center(f"{GRAY}No reviews yet - be the first! (Customer > 4){RESET}")
    else:
        print_center(f"{YELLOW}{BOLD}{value:.1f} / 5{RESET}   {GRAY}|{RESET}   "
                     f"{CYAN}\033[4m{count} Review{'s' if count != 1 else ''}{RESET}   {GRAY}(press E to view){RESET}")
    return 6


def give_rating():
    new_screen()
    heading("GIVE RATING & REVIEW", PURPLE)
    print_center("Tell us about your experience at Laundry Arva & Ali!")
    name = ""
    while name == "":
        name = ask("Your name: ").strip()
        if name == "":
            print_center(f"{RED}Name cannot be empty!{RESET}")
    name = name[:20]
    stars = input_number("Stars (1-5): ", True, 1, 5)
    comment = ask("Comment: ").strip()[:200]
    if comment == "":
        comment = "(no comment)"
    reviews.append({"name": name, "stars": stars, "comment": comment, "date": today})
    print_center(star_text(stars))
    print_center(f"{GREEN}Thank you {name}, your review has been saved!{RESET}")
    ask("\nPress Enter to return...")


def show_reviews():
    # looks like the Play Store: rating summary on top, then review cards (newest first)
    new_screen()
    heading("CUSTOMER REVIEWS", YELLOW)
    if len(reviews) == 0:
        print_center("No reviews yet.")
        ask("\nPress Enter to return...")
        return

    # --- summary: average + bar chart of the count for each star ---
    value = average_rating()
    count = len(reviews)
    total = 0
    for r in reviews:
        total += r["stars"]
    print_center(f"{YELLOW}{BOLD}{total / count:.1f}{RESET}  out of 5   ({count} reviews)")
    print()
    left = center_pad(40)
    for n in range(5, 0, -1):                   # [M3] 5 down to 1
        amount = 0
        for r in reviews:
            if r["stars"] == n:
                amount += 1
        length = round(amount / count * 24)
        print(left + f"{n} {YELLOW}★{RESET} " + YELLOW + "█" * length + GRAY + "░" * (24 - length)
              + RESET + f" {amount}")
    print()

    # --- review cards, 3 per page ---
    newest = reviews[::-1]                      # [M6] slicing: reverse the order, newest on top
    per_page = 3
    for start in range(0, len(newest), per_page):
        for r in newest[start:start + per_page]:
            width = 56
            left = center_pad(width + 2)
            print(left + GRAY + "╭" + "─" * width + "╮" + RESET)
            head = f"{BOLD}{r['name']}{RESET}"
            date = format_date(r["date"])
            rest = width - 2 - len(r["name"]) - len(date)
            print(left + GRAY + "│" + RESET + " " + head + " " * rest + GRAY + date + " " + "│" + RESET)
            print(left + GRAY + "│" + RESET + " " + star_text(r["stars"]) + " " * (width - 6)
                  + GRAY + "│" + RESET)
            for line in textwrap.wrap(r["comment"], width - 2):
                print(left + GRAY + "│" + RESET + " " + line.ljust(width - 2) + " " + GRAY + "│" + RESET)
            print(left + GRAY + "╰" + "─" * width + "╯" + RESET)
        if start + per_page < len(newest):
            if ask("\nEnter = see more, 0 = done: ").strip() == "0":
                return
        else:
            ask("\nDone. Press Enter to return...")


def customer_menu():
    new_screen()
    while True:
        animation = show_cat_menu(
            "CUSTOMER MENU", GREEN,
            [[("0", "Info & Rules", CYAN), ("1", "New Order", GREEN),
              ("2", "Pick Up Laundry", YELLOW), ("3", "Join Member", PURPLE),
              ("4", "Give Rating", ORANGE)],
             [("5", "Back", RED)]],
            "The customer is king!", ORANGE, "o.o", "-.o")
        choice = ask("\nChoose: ", animation).strip()

        if choice == "0":
            shop_info()
        elif choice == "1":
            new_order()
        elif choice == "2":
            pickup_laundry()
        elif choice == "3":
            register_member()
        elif choice == "4":
            give_rating()
            new_screen()
        elif choice == "5":
            break
        else:
            print_center(f"{RED}Invalid menu!{RESET}")


# ===== ADMIN 1 : ORDER HISTORY (view and search only, no cancelling) =====

def show_history():
    if len(history) == 0:
        print_center("No order history yet.")
        return
    # [M4] nested loop: outer = each order, inner = each item
    for code in history:
        data = history[code]
        print_col(f"\n[{code}] {data['name']} | {data['service']} | {data['weight']} kg | {format_rp(data['total'])} | {data['method']}")
        print_col(f"   Date in: {format_date(data['date_in'])} | Status: {status_color(data['status'])}")
        if data["status"] == "Picked Up":
            print_col(f"   Picked up: {format_date(data['date_picked'])}")
        print_col("   Items:")
        for item in data["items"]:
            print_col(f"      - {item}")


def search_history():
    query = ask("Search customer name: ").strip().lower()
    found = False
    for code, data in history.items():          # [M7] items() -> key and value together
        if query in data["name"].lower():
            print_col(f"[{code}] {data['name']} | {data['service']} | {format_rp(data['total'])} | {status_color(data['status'])}")
            found = True
    if found == False:
        print_center(f"{RED}Order not found.{RESET}")


def history_menu():
    new_screen()
    while True:
        heading("ORDER HISTORY")
        print_col("1. View all history")
        print_col("2. Search by name")
        print_col("3. Back")
        choice = ask("Choose: ").strip()
        if choice == "1":
            show_history()
        elif choice == "2":
            search_history()
        elif choice == "3":
            break
        else:
            print_center(f"{RED}Invalid menu!{RESET}")


# ===== ADMIN 2 : BANNED ITEMS [M7] set: add, discard =====

def banned_menu():
    new_screen()
    while True:
        heading("BANNED ITEMS")
        print_col("1. View list")
        print_col("2. Add a banned item")
        print_col("3. Remove from the banned list")
        print_col("4. Back")
        choice = ask("Choose: ").strip()

        if choice == "1":
            if len(banned_items) == 0:
                print_center("(list is empty)")
            for item in sorted(banned_items):
                print_col(f"- {item}")

        elif choice == "2":
            item = ask("Item name: ").lower().strip()
            if item == "":
                print_center(f"{RED}Item name cannot be empty!{RESET}")
            elif item in banned_items:
                print_center("Item is already in the list.")
            else:
                banned_items.add(item)                  # [M7] add to the set
                print_center(f"{GREEN}Added. Shop info is updated automatically.{RESET}")

        elif choice == "3":
            item = ask("Item name: ").lower().strip()
            if item in banned_items:
                if confirm(f"Are you sure you want to remove '{item}' from the banned list?"):
                    banned_items.discard(item)          # [M7] discard does not raise an error if it is missing
                    print_center(f"{GREEN}Removed. Shop info is updated automatically.{RESET}")
                else:
                    print_center("Removal cancelled.")
            else:
                print_center(f"{RED}Item is not in the list!{RESET}")

        elif choice == "4":
            break

        else:
            print_center(f"{RED}Invalid menu!{RESET}")


# ===== ADMIN 3 : MEMBERS (check status, show all, deactivate) =====

def check_member_status():
    name = ask("Member name: ").strip().title()
    if name not in members:
        print_center(f"{RED}Has never registered as a member.{RESET}")
        return
    joined = members[name]["joined"]
    ends = add_days(joined, membership_days - 1)
    print_col(f"{name}: {member_status(name)}")
    print_col(f"   Joined  : {format_date(joined)}")
    print_col(f"   Expires : {format_date(ends)}")


def outer_row(content, length, inner_width):
    # one row inside the big box: the content (real letter length = 'length') is placed in the middle
    rest = inner_width - length
    pad_l = rest // 2
    return BLUE + "║" + RESET + " " * pad_l + content + " " * (rest - pad_l) + BLUE + "║" + RESET


def show_all_members():
    if len(members) == 0:
        print_center("No members yet.")
        return

    # prepare each member's data: (name, join date, status text, status color)
    data_rows = []
    for name, data in members.items():          # [M7] items() -> key and value together
        text, color = member_status_data(name)
        data_rows.append((name, format_date(data["joined"]), text, color))

    # width of each column = the longest text in that column
    w1 = len("NAME")
    w2 = len("JOIN DATE")
    w3 = len("STATUS")
    for name, date, text, color in data_rows:   # [M6] unpacking tuple
        w1 = max(w1, len(name))
        w2 = max(w2, len(date))
        w3 = max(w3, len(text))

    box_width = (w1 + 2) + (w2 + 2) + (w3 + 2) + 4      # member rectangle (including border lines)
    inner = box_width + 2                                # content of the big box (leave 1 space left-right)
    left = center_pad(inner + 2)                         # so the whole table is in the middle of the screen

    table_title = "ALL MEMBERS LIST"
    columns = (" " + "NAME".center(w1 + 2) + " " + "JOIN DATE".center(w2 + 2)
               + " " + "STATUS".center(w3 + 2) + " ")

    print()
    print(left + BLUE + "╔" + "═" * inner + "╗" + RESET)
    print(left + outer_row(BOLD + table_title + RESET, len(table_title), inner))
    print(left + outer_row("", 0, inner))
    print(left + outer_row(YELLOW + BOLD + columns + RESET, box_width, inner))

    for name, date, text, color in data_rows:   # one rectangle for each member
        top = CYAN + "┌" + "─" * (w1 + 2) + "┬" + "─" * (w2 + 2) + "┬" + "─" * (w3 + 2) + "┐" + RESET
        middle = (CYAN + "│" + RESET + " " + name.ljust(w1) + " "
                  + CYAN + "│" + RESET + " " + date.ljust(w2) + " "
                  + CYAN + "│" + RESET + " " + color + text.ljust(w3) + RESET + " "
                  + CYAN + "│" + RESET)
        bottom = CYAN + "└" + "─" * (w1 + 2) + "┴" + "─" * (w2 + 2) + "┴" + "─" * (w3 + 2) + "┘" + RESET
        print(left + outer_row(top, box_width, inner))
        print(left + outer_row(middle, box_width, inner))
        print(left + outer_row(bottom, box_width, inner))

    total = f"Total: {len(data_rows)} member{'s' if len(data_rows) != 1 else ''}"
    print(left + outer_row("", 0, inner))
    print(left + outer_row(total, len(total), inner))
    print(left + BLUE + "╚" + "═" * inner + "╝" + RESET)


def deactivate_member():
    name = ask("Name of member to deactivate: ").strip().title()
    if name not in members:
        print_center(f"{RED}Member not found!{RESET}")
    elif members[name]["active"] == False:
        print_center("This member is already deactivated.")
    elif member_days_left(name) == 0:
        print_center("This membership has already expired, no need to deactivate.")
    elif confirm(f"Are you sure you want to deactivate member {name}?"):
        members[name]["active"] = False                 # [M7] change a value inside the dictionary
        print_center(f"{GREEN}Member {name} deactivated successfully.{RESET}")
    else:
        print_center("Deactivation cancelled.")


# ===== ADMIN LOGIN & MENU =====

def admin_login():
    attempts = 3
    while attempts > 0:                         # [M3]
        pw = ask("Admin password: ")
        if pw == admin_password:
            loading("Verifying password", 1.0)
            return True
        attempts -= 1
        print_center(f"{RED}Wrong password! Attempts left: {attempts}{RESET}")
    print_center(f"{RED}Admin access denied.{RESET}")
    return False


def admin_menu():
    new_screen()
    while True:
        animation = show_cat_menu(
            "ADMIN MENU", BLUE,
            [[("1", "Order History", BLUE), ("2", "Member Status", CYAN),
              ("3", "All Members", GREEN), ("4", "Deactivate", ORANGE),
              ("5", "Banned Items", PURPLE)],
             [("6", "Back", RED)]],
            "The admin has arrived!", CYAN, "■.■", "-.■")
        choice = ask("\nChoose: ", animation).strip()

        if choice == "6":
            break
        elif choice == "1":
            history_menu()                      # has its own menu, on return the screen is cleared right away
        elif choice == "5":
            banned_menu()
        elif choice == "2":
            check_member_status()
            ask("\nPress Enter to return to the admin menu...")
        elif choice == "3":
            show_all_members()
            ask("\nPress Enter to return to the admin menu...")
        elif choice == "4":
            deactivate_member()
            ask("\nPress Enter to return to the admin menu...")
        else:
            print_center(f"{RED}Invalid menu!{RESET}")
            time.sleep(1)
        new_screen()                            # after each action: the admin menu is redrawn from the very top


# ===== ADVANCE DAY (simulation) =====

def advance_day():
    global today                                # [M5] 'global' is required because the value is changed
    days = input_number("Advance how many days? ", True, 1, 30)
    loading(f"Jumping {days} days ahead", 1.5)
    today = add_days(today, days)
    typewrite(f"Now: {format_date(today)}.", GREEN, 0.02, True)


# ===== BIG NAME BOARD + CAT WITH GLASSES (top of the dashboard) =====

# [M7] dictionary: big letters made of 5 rows of block characters (each letter is 5 columns wide)
BIG_LETTERS = {
    "L": ["█    ", "█    ", "█    ", "█    ", "█████"],
    "A": [" ███ ", "█   █", "█████", "█   █", "█   █"],
    "U": ["█   █", "█   █", "█   █", "█   █", " ███ "],
    "N": ["█   █", "██  █", "█ █ █", "█  ██", "█   █"],
    "D": ["████ ", "█   █", "█   █", "█   █", "████ "],
    "R": ["████ ", "█   █", "████ ", "█  █ ", "█   █"],
    "Y": ["█   █", " █ █ ", "  █  ", "  █  ", "  █  "],
    "V": ["█   █", "█   █", "█   █", " █ █ ", "  █  "],
    "I": ["█████", "  █  ", "  █  ", "  █  ", "█████"],
    "&": [" ██  ", "█  █ ", " ██  ", "█  ██", " ██ █"],
    " ": ["   ", "   ", "   ", "   ", "   "],
}


def big_letters(text):
    # turn the text into 5 rows of big letters (1 column of space between letters)
    result = []
    for row in range(5):                        # [M4] nested loop: row x letter
        piece = ""
        for h in text:
            piece += BIG_LETTERS[h][row] + " "
        result.append(piece[:-1])
    return result


def name_board():
    # big name board "LAUNDRY ARVA & ALI" with a cat wearing glasses sitting on top.
    # if the terminal is too narrow, it is replaced with a normal title board.
    rows1 = big_letters("LAUNDRY")
    rows2 = big_letters("ARVA & ALI")
    content_width = max(len(rows1[0]), len(rows2[0]))
    rows1 = [b.ljust(len(rows1[0])) for b in rows1]      # equalize every row's length so the letters line up
    rows2 = [b.ljust(len(rows2[0])) for b in rows2]
    width = content_width + 10                  # board width including the frame
    if screen_width() < width + 2:
        title_board("LAUNDRY ARVA & ALI", ORANGE)
        return None

    left = center_pad(width)
    edge = "\033[48;5;214m"                     # orange frame
    inner = "\033[48;5;23m"                     # dark blue board fill
    gold = "\033[38;5;220;1m"
    light_blue = "\033[38;5;159;1m"
    WHITE = "\033[97;1m"

    # cat with glasses, right in the top middle of the board
    cat = [
        ORANGE + BOLD + "/\\_/\\".center(8) + RESET,
        ORANGE + BOLD + "=(" + WHITE + "⌐■_■" + ORANGE + BOLD + ")=" + RESET,
        ORANGE + BOLD + "> ^ <".center(8) + RESET,
    ]
    cat_room = center_pad(8)
    print()
    for row in cat:                             # [M3]
        print(cat_room + row)

    def board_row(content, letter_color):
        rest = width - 2 - len(content)
        pad_l = rest // 2
        print(left + edge + " " + inner + " " * pad_l + letter_color + content
              + " " * (rest - pad_l) + RESET + edge + " " + RESET)

    print(left + "\033[38;5;214m" + "▄" * width + RESET)
    board_row("", gold)
    for b in rows1:
        board_row(b, gold)
    board_row("", gold)
    for b in rows2:
        board_row(b, light_blue)
    board_row("", gold)
    print(left + "\033[48;5;238m\033[38;5;214m" + "▀" * width + RESET)
    # result = (cat's left column, number of rows from the cat's first row to the bottom of the board)
    return (len(cat_room), 3 + 1 + 5 + 1 + 5 + 1 + 1 + 1)


def make_board_animation(left, up):
    # the cat with glasses on the name board moves: glasses sparkle, blink + heart, ear twitches.
    # 'up' = number of rows from the cat's first row to the input row (relative position).
    # result = animation function (attached to ask) or None if the screen is too small.
    size = shutil.get_terminal_size((80, 24))
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        return None
    if size.lines < up + 6:
        return None                             # screen not tall enough: the cat stays still

    WHITE = "\033[97;1m"
    # star positions: left / right of the cat and in the empty rows above it
    candidates = []
    for r in range(-3, 3):                      # [M4] nested loop: row x column
        for c in range(max(1, left - 14), left + 23):
            near_cat = r >= -1 and left <= c <= left + 10
            if near_cat == False:
                candidates.append((r, c))
    stars = random.sample(candidates, 12)

    def animation(n):
        phase = n % 16                          # one cycle of movement = 16 frames
        ears = "/\\_/\\"
        glasses = "⌐■_■"
        mouth = "> ^ <"
        heart = " "
        if phase == 6:                          # sparkle on the left lens
            glasses = "⌐" + YELLOW + "✦" + WHITE + "_■"
        elif phase == 7:                        # sparkle moves to the right lens
            glasses = "⌐■_" + YELLOW + "✦" + WHITE
        elif phase in (10, 11):                 # blink + small heart
            glasses = "⌐-_-"
            mouth = "> w <"
            heart = RED + "♥" + RESET
        elif phase in (13, 14):                 # left ear twitches
            ears = "/|_/\\"
        shape = (ORANGE + BOLD + ears.center(8) + RESET,
                 ORANGE + BOLD + "=(" + WHITE + glasses + ORANGE + BOLD + ")=" + RESET,
                 ORANGE + BOLD + mouth.center(8) + RESET)

        out = "\0337"                           # save cursor position (in the input box)
        for i in range(3):                      # [M3]
            out += "\0338" + f"\033[{up - i}A" + f"\033[{left + 1}G" + shape[i]
        out += "\0338" + f"\033[{up + 1}A" + f"\033[{left + 10}G" + heart
        for r, c in stars:                      # randomly twinkling stars
            out += "\0338" + f"\033[{up - r}A" + f"\033[{c}G" + random.choice(STARS) + RESET
        out += "\0338"                          # restore cursor to the input box
        sys.stdout.write(out)
        sys.stdout.flush()

    return animation


# ===== MAIN PROGRAM =====

full_line(CYAN)
typewrite("LAUNDRY MANAGEMENT SYSTEM", CYAN + BOLD, 0.04, True)
full_line(CYAN)
typewrite("First time here? Choose A (Customer), then type 0", "", 0.02, True)
typewrite("to see our shop info and rules.", "", 0.02, True)

while True:
    closed = is_sunday(today)                   # Sunday = shop closed
    spacer()
    cat_pos = name_board()                      # (cat column, block height) or None if the screen is narrow
    star_rows = show_stars()                    # 5 stars + "X Reviews" under the name board
    print()
    title_board("LAUNDRY DASHBOARD", ORANGE)
    print()
    typewrite(f"Today: {format_date(today)}", YELLOW, 0.015, True)
    if closed:
        print_center("** SUNDAY: SHOP CLOSED, Customer menu cannot be accessed **", RED)
        customer_button = ("A", "Customer (closed)", GRAY)
    else:
        customer_button = ("A", "Customer", GREEN)

    print_col()
    buttons_height = print_buttons([customer_button, ("B", "Admin", BLUE), ("C", "Advance Day", YELLOW),
                                    ("E", "Reviews", CYAN)])
    buttons_height += print_buttons([("D", "Exit", RED)])      # Exit alone in the middle

    animation = None
    if cat_pos != None:
        # rows after the name board: blank(1) + title(3) + blank(1) + date(1) + [closed(1)]
        #                           + blank(1) + buttons + blank from ask(1)
        after = star_rows + 1 + 3 + 1 + 1 + 1 + buttons_height + 1
        if closed:
            after += 1
        animation = make_board_animation(cat_pos[0], cat_pos[1] + after)
    choice = ask("\nChoose menu: ", animation).strip().upper()

    if choice == "A":
        if closed:
            print_center(f"{RED}The shop is closed on Sundays, the Customer menu cannot be accessed!{RESET}")
        else:
            customer_menu()
            new_screen()
    elif choice == "B":
        if admin_login():
            admin_menu()
            new_screen()
    elif choice == "C":
        advance_day()
        time.sleep(1.2)                         # give time to read the new date, then clear the screen
        new_screen()
    elif choice == "E":
        show_reviews()
        new_screen()
    elif choice == "D":
        typewrite("Thank you for using our service!", GREEN, 0.03, True)
        break
    else:
        print_center(f"{RED}Invalid menu!{RESET}")
