import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

SYMBOL_COUNTS = {
    'A': 2,
    'B': 4,
    'C': 6,
    'D': 8,
}
SYMBOL_VALUES = {
    'A': 5,
    'B': 4,
    'C': 3,
    'D': 2,
}


def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []

    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            if column[line] != symbol:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        all_symbols.extend([symbol] * symbol_count)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)

    return columns


def print_slot_machine(columns):
    for row_index in range(len(columns[0])):
        row_values = [columns[col_index][row_index] for col_index in range(len(columns))]
        print(' | '.join(row_values))


def deposit():
    while True:
        amount = input("Enter the amount you want to deposit: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            print("Please enter an amount greater than 0.")
        else:
            print("Please enter a valid number.")


def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines you want to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            print(f"Please enter a number between 1 and {MAX_LINES}.")
        else:
            print("Please enter a valid number.")


def get_bet():
    while True:
        amount = input("What would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                return amount
            print(f"Amount must be between ${MIN_BET} and ${MAX_BET}.")
        else:
            print("Please enter a valid number.")


def play_round(balance):
    lines = get_number_of_lines()
    bet = get_bet()
    total_bet = bet * lines

    if total_bet > balance:
        print(f"You do not have enough balance to place that bet. Current balance: ${balance}")
        return 0

    balance -= total_bet
    print(f"Placing a total bet of ${total_bet} (${bet} on {lines} lines). Remaining balance: ${balance}")

    slots = get_slot_machine_spin(ROWS, COLS, SYMBOL_COUNTS)
    print_slot_machine(slots)

    winnings, winning_lines = check_winnings(slots, lines, bet, SYMBOL_VALUES)
    if winnings > 0:
        print(f"Congratulations! You won ${winnings} on lines: {', '.join(map(str, winning_lines))}.")
    else:
        print("No winning lines this spin.")

    return winnings - total_bet


def main():
    print("=== Welcome to the Slot Machine ===")
    balance = deposit()

    while True:
        print(f"\nCurrent balance: ${balance}")
        choice = input("Press Enter to spin, D to deposit more, or Q to quit: ").strip().lower()

        if choice == 'q':
            break
        if choice == 'd':
            balance += deposit()
            continue

        winnings = play_round(balance)
        balance += winnings

        if balance <= 0:
            print("You have run out of money. Game over.")
            break

    print(f"Thanks for playing! Final balance: ${balance}")


if __name__ == "__main__":
    main()
