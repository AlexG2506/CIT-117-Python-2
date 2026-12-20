

import pickle

from numpy.ma.core import true_divide


def main():
    #This will keep the factor conversions
    dictConvFact = {
        "Mercury": .38,
        "Venus": .91,
        "Moon": .165,
        "Mars": .38,
        "Jupiter": 2.34,
        "Saturn": .93,
        "Uranus": .92,
        "Neptune": 1.12,
        "Pluto": .066,
    }
    sFileNameAG = "agPlanetaryWeights.db"
    try:
        with open(sFileNameAG, 'rb') as file:
            dictPlanetHistory = pickle.load(file)

    except FileNotFoundError:
        dictPlanetHistory = {}
#This will ask if you want to see the history and will output it with the same formating as the normal program, otherwise wont display the history at all

    sViewHisAG = input("Would you like to see the previous entries? [Y/N]")

    if sViewHisAG == "Y" or sViewHisAG == "y":
        for sNameAG, dictPersonWeights in dictPlanetHistory.items():
            print("\n{}, here are you weights on our Solar System's planets.".format(sNameAG))
            for sPlanetAG, fPlanetWeightAG in dictPersonWeights.items():
                print("Weight on {}:{:>10.2f}".format(sPlanetAG, fPlanetWeightAG))
#This loop will get multiple things starting with the name, and make sure that no matter the capitalization it will not already be in the history
    while True:
        sNameAG = input("What is your name: ")

        if sNameAG.lower() in [name.lower() for name in dictPlanetHistory]:
            print(f"{sNameAG} is already in the history. Please enter a unique name.")
        elif sNameAG == "":
            break
        else:
#Ask for the earth weight and break out of the name loop
            while True:
                try:
                    fEarthWeightAG = float(input("Enter your weight: "))
                    break
                except ValueError:
                    print("Please enter a numeric value.")
            dictPersonWeights = {

            }
#after getting your weight it will calculate the weight on other planets one by one while using the dictionary from the start
            print("{}, here are your weights on our Solar System's planets.".format(sNameAG))
            for sPlanetAG, fFactorAG in dictConvFact.items():
                fPlanetWeightAG = fEarthWeightAG * fFactorAG
                print("Weight on {}:{:>10.2f}".format(sPlanetAG, fPlanetWeightAG))
                dictPersonWeights[sPlanetAG] = fPlanetWeightAG
            dictPlanetHistory[sNameAG] = dictPersonWeights
            break
    with open(sFileNameAG, 'wb') as file:
        pickle.dump(dictPlanetHistory, file)

main()

