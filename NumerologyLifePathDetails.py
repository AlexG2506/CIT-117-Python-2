

class Numerology:
    AGvowels = "AEIOU"

    def __init__(self, AGsName, AGsDOB):
        self.AGsName = AGsName
            #replaces / with - incase someone inputs the birthday with /
        self.AGsDOB = AGsDOB.strip().replace('/', '-')

#everything here calculates once instead of everytime
        self.__iSoul = self._compute_soul()
        self.__iPersonality = self._compute_personality()
        self.__iPowerName = self.reduce(self.__iSoul + self.__iPersonality)
        self.__iLifePath = self._compute_lifepath()
        self.__iBirthday = self.reduce(int(self.AGsDOB.split('-')[1]))

        AGparts = self.AGsDOB.split('-')
        self.__iAttitude = self.reduce(int(AGparts[0]) + int(AGparts[1]))

    def reduce(self, n):
        while n > 9:
            n = sum(int(digit) for digit in str(n))
        return n

#You recommendation for converting characters into ASCII
    def _convert_char(self, char):
        if char.isalpha():
# ASCII math: (Position in alphabet % 9) + 1
            return (ord(char.upper()) - 65) % 9 + 1
        return 0


    def _compute_soul(self):
        total = sum(self._convert_char(ch) for ch in self.AGsName.upper() if ch in self.AGvowels)
        return self.reduce(total)

    def _compute_personality(self):
        total = sum(
            self._convert_char(ch) for ch in self.AGsName.upper() if ch.isalpha() and ch not in self.AGvowels)
        return self.reduce(total)

    def _compute_lifepath(self):
        total = sum(int(ch) for ch in self.AGsDOB if ch.isdigit())
        return self.reduce(total)


    @property
    def Name(self):
        return self.AGsName

    @property
    def Birthdate(self):
        return self.AGsDOB

    @property
    def Soul(self):
        return self.__iSoul

    @property
    def Personality(self):
        return self.__iPersonality

    @property
    def PowerName(self):
        return self.__iPowerName

    @property
    def LifePath(self):
        return self.__iLifePath

    @property
    def BirthDay(self):
        return self.__iBirthday

    @property
    def Attitude(self):
        return self.__iAttitude

class NumerologyLifePathDetails(Numerology):
    def __init__(self, Name, DateOfBirth):

        super().__init__(Name, DateOfBirth)

    @property
    def LifePathDescription(self):
        descriptions = {
                1: "The Independent: Wants to work/think for themselves",
                2: "The Mediator: Avoids conflict and wants love and harmony",
                3: "The Performer: Likes music, art and to perform or get attention",
                4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
                5: "The Adventurer: Likes to travel and meet others, often an extrovert",
                6: "The Inner Child: Is meant to be a parent and one or that is young at heart",
                7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
                8: "The Executive: Gravitates to money and power",
                9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
            }
        return descriptions.get(self.LifePath, "Unknown Life Path")