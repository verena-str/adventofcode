class Third:
    counter=1
    small_square=0

    def squares(self):
        rows = []
        with open('input.txt') as file:
            for line in file:
                rows.append(line.strip())
        for i in range(len(rows)):
            for j in range(len(rows[i])):
                field=rows[i][j]
                stuck=i
                self.counter = 1
                for h in range(len(rows)):
                    if field =='#':
                        while stuck+self.counter < len(rows) and rows[stuck+self.counter][j]!='#' :
                            self.counter+=1
                        if stuck+self.counter < len(rows) and j+self.counter < len(rows[i]) and rows[stuck][j]=='#' and rows[stuck+self.counter][j]=='#' and rows[stuck][j+self.counter]=='#' and rows[stuck+self.counter][j+self.counter]=='#':
                            self.small_square+=1
                        self.counter+=1
        print(self.small_square)
obj1=Third()
obj1.squares()