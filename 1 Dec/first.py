import math


class First:
    nummern=[57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

    def multiply(self):
        counter=1
        for zahl in self.nummern:
            if zahl == 76:
                counter=counter*zahl
                print("76 ist hier")
            elif zahl == 57:
                counter=counter*zahl
                print("57 ist hier")
            elif zahl == 43:
                counter=counter*zahl
                print("43 ist hier")
        print(round(counter))

class Second:
    with open("input.txt") as datei:
        nummern = [int(zeile.strip()) for zeile in datei]
    zaehler_liste=[]
    first=[0,0]
    second=[0,0]
    third=[0,0]

    def boole(self, searched):
        for zahl in self.zaehler_liste:
            if zahl[0] == searched:
                return True
        return False

    def most_common(self):
        for zahl in self.nummern:
            if self.boole(zahl) == True:
                for nummer in self.zaehler_liste:
                    if nummer[0] == zahl:
                        nummer[1] += 1
            else:
                self.zaehler_liste.append([zahl,1])

    def final_three(self):
        for zahl in self.zaehler_liste:
            if zahl[1] > self.first[1]:
                self.third=self.second
                self.second=self.first
                self.first=zahl
            elif zahl[1] > self.second[1]:
                self.third=self.second
                self.second=zahl
            elif zahl[1] > self.third[1]:
                self.third=zahl

    def multip(self):
        result=self.first[0]*self.second[0]*self.third[0]
        print(result)

#obj1= Second()
#obj1.most_common()
#obj1.final_three()
#obj1.multip()

class Three:
    with open("input1.txt") as datei:
            nummern = [int(zeile.strip()) for zeile in datei]
    zaehler_liste=[]
    first=[0,10000]
    second=[0,10000]
    third=[0,10000]

    def boole(self, searched):
        for zahl in self.zaehler_liste:
            if zahl[0] == searched:
                return True
        return False

    def common(self):
        for zahl in self.nummern:
            if self.boole(zahl) == True:
                for nummer in self.zaehler_liste:
                    if nummer[0] == zahl:
                        nummer[1] += 1
            else:
                self.zaehler_liste.append([zahl,1])

    def final_three(self):
            for zahl in self.zaehler_liste[1:]:
                if zahl[1] < self.first[1]:
                    self.third=self.second
                    self.second=self.first
                    self.first=zahl
                elif zahl[1] < self.second[1]:
                    self.third=self.second
                    self.second=zahl
                elif zahl[1] < self.third[1]:
                    self.third=zahl

    def multip(self):
        result=self.first[0]*self.second[0]*self.third[0]
        print(result)

obj2=Three()
obj2.common()
obj2.final_three()
obj2.multip()
