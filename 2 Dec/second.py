class Startpoint:
    # roygbv
    counter = 0

    def sol(self):
        with open("input.txt") as datei:
            text = datei.read().strip()
        carr = list(text)
        curr = 'r'
        i = 0

        while i < len(carr):
            nxt = carr[i]

            if curr == nxt:
                self.counter += 6
            elif curr == 'r' and nxt == 'o' or curr == 'o' and nxt == 'y' or curr == 'y' and nxt == 'g' or curr == 'g' and nxt == 'b' or curr == 'b' and nxt == 'v' or curr == 'v' and nxt == 'r':
                self.counter += 1
            elif curr == 'r' and nxt == 'y' or curr == 'o' and nxt == 'g' or curr == 'y' and nxt == 'b' or curr == 'g' and nxt == 'v' or curr == 'b' and nxt == 'r' or curr == 'v' and nxt == 'o':
                self.counter += 2
            elif curr == 'r' and nxt == 'g' or curr == 'o' and nxt == 'b' or curr == 'y' and nxt == 'v' or curr == 'g' and nxt == 'r' or curr == 'b' and nxt == 'o' or curr == 'v' and nxt == 'y':
                self.counter += 3
            elif curr == 'r' and nxt == 'b' or curr == 'o' and nxt == 'v' or curr == 'y' and nxt == 'r' or curr == 'g' and nxt == 'o' or curr == 'b' and nxt == 'y' or curr == 'v' and nxt == 'g':
                self.counter += 4
            elif curr == 'r' and nxt == 'v' or curr == 'o' and nxt == 'r' or curr == 'y' and nxt == 'o' or curr == 'g' and nxt == 'y' or curr == 'b' and nxt == 'g' or curr == 'v' and nxt == 'b':
                self.counter += 5

            curr = nxt
            i += 1

        print(self.counter)


obj1 = Startpoint()
obj1.sol()