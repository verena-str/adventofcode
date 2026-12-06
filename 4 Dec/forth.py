class Aoc:
    counter=0
    bo=False
    is_zero=False

    def letters(self):
        with open("input.txt") as datei:
            text = datei.read().strip()
            for i in range (len(text)):
                compl=len(text[i])
                row=list(text[i])
                for j in range(len(row)):
                        #zeile auf nur ? checken            
                        if row[j]=='?':
                            self.bo=True
                        else:
                            self.bo=False
                            break
                        
                
                    
                    
                         
                              