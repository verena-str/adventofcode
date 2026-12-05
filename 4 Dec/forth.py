class Aoc:
    counter=0
    b0=False
    is_zero=False

    def letters(self):
        rows = []
        with open('input.txt') as file:
            for line in file:
                rows.append(line.strip())
        for i in range(len(rows)):
            for j in range(len(rows[i])):
                    curr=rows[i][j]
                    empty=[None]*len(rows)
                    compl=len(rows)
                    intcount=0
                    #zeile auf nur ? checken
                    for i in range (len(rows)):
                         if curr[i]=='?':
                              self.bo=True
                         else:
                              self.bo=False
                              break
                    #rest checken
                    
                    
                         
                              