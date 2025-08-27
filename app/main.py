class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(self, start: tuple, end: tuple, is_drowned: bool = False) -> None:
        self.decks = [
            Deck(x, y)
            for x in range(start[0], end[0] + 1)
            for y in range(start[1], end[1] + 1)
        ]
        self.is_drowned = is_drowned

    def get_deck(self, row: int, column: int) -> Deck | bool:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return False

    def fire(self, row: int, column: int) -> None:
        new_deck = self.get_deck(row, column)
        if isinstance(new_deck, Deck):
            new_deck.is_alive = False
        if all([not deck.is_alive for deck in self.decks]):
            self.is_drowned = True


class Battleship:
    def __init__(self, ships: list[Ship]) -> None:
        self.field = {}
        for (x1, y1), (x2, y2) in ships:
            ships_list = [(x, y) for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)]
            self.field[tuple(ships_list)] = Ship((x1, y1), (x2, y2), False)

    def fire(self, location: tuple) -> str:
        for i in self.field.keys():
            if location in i:
                self.field[i].fire(*location)
                if self.field[i].is_drowned:
                    return "Sunk!"
                return "Hit!"
        else:
            return "Miss!"

    def print_field(self) -> None:
        battle_field = [["~" for n in range(10)] for _ in range(10)]
        for ship in self.field.values():
            if ship.is_drowned:
                for deck in ship.decks:
                    battle_field[deck.row][deck.column] = "x"
            else:
                for deck in ship.decks:
                    if deck.is_alive:
                        battle_field[deck.row][deck.column] = "\u25a1"
                    else:
                        battle_field[deck.row][deck.column] = "*"
        for row in battle_field:
            print(" ".join(row))

    def _validate_field(self) -> bool:
        ships_size = [len(_) for _ in self.field.keys()]
        if len(ships_size) != 10:
            print("The total number of the ships should be 10")
        ships_count = 4
        deck_count = ["single", "double", "three", "four"]
        for num, deck in zip(range(1, 5), deck_count):
            if ships_size.count(num) != ships_count:
                print(f"There should be {ships_count} {deck}-deck ships")
            ships_count -= 1
        occupied = {}
        for ship in self.field.values():
            for deck in ship.decks:
                if (deck.row, deck.column) in occupied:
                    print(f"Error: overlapping ships at {(deck.row, deck.column)}")
                    return False
                occupied[(deck.row, deck.column)] = ship
        for (r, c), ship in occupied.items():
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if (nr, nc) in occupied and occupied[(nr, nc)] != ship:
                        print(f"Error: ships are touching at {(r, c)} and {(nr, nc)}")
                        return False
        return True
