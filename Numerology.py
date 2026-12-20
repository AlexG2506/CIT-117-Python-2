
class Numerology:
    dletter_values = {
        'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7, 'H': 8, 'I': 9,
        'J': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'O': 6, 'P': 7, 'Q': 8, 'R': 9,
        'S': 1, 'T': 2, 'U': 3, 'V': 4, 'W': 5, 'X': 6, 'Y': 7, 'Z': 8
    }

    AGvowels = "AEIOU"

    def __init__(self, AGsName,AGsDOB):
        self.AGsName = AGsName
        #so you can use / in the inputted birthday instead of -
        self.AGsDOB = AGsDOB.strip().replace('/', '-')

    def reduce(self, n):
        while n> 9:
            n = sum(int(AGdigit) for AGdigit in str(n))
        return n
#This should keep the
    # s from the birthday
    def getLifePath(self):
        AGdigits = [int(ch) for ch in self.AGsDOB if ch.isdigit()]
        AGtotal = sum(AGdigits)
        return self.reduce(AGtotal)
#Only need the day of the month for this
    def getBirthday(self):
        day = int(self.AGsDOB.split('-')[1])
        return self.reduce(day)
#Add day and month then make a single digit
    def getAttitude(self):
        AGparts = self.AGsDOB.split('-')
        AGmonth = int(AGparts[0])
        AGday = int(AGparts[1])
        return self.reduce(AGmonth + AGday)
#Uses the vowels in the name added up then made a single sigit
    def getSoul(self):
        AGtotal = 0
        for ch in self.AGsName.upper():
            if ch in self.AGvowels:
                AGtotal += self.dletter_values[ch]
        return self.reduce(AGtotal)
#This comes from the constants in the name
    def getPersonality(self):
        AGtotal = 0
        for ch in self.AGsName.upper():
            if ch.isalpha() and ch not in self.AGvowels:
                AGtotal += self.dletter_values[ch]
        return self.reduce(AGtotal)
#add the soul and personallity numbers
    def getPowerName(self):
        return self.reduce(self.getSoul() + self.getPersonality())
