
import csv

#This will open the CSV file and read it, then store the records in a new list that can be used later
def getDataInput():
    Records = []

    with open("RealEstateData.csv", 'r') as csvfile:
        cvsData = csv.reader(csvfile)
        next(cvsData)

        for record in cvsData:
            Records.append(record)
    return Records
#This functions will sort and calculate the median from the list inputted
def getMedian(Numbers):
    Numbers.sort
    iCountAG = len(Numbers)
#If the count is odd it will simply divide by two with integer division and take that value in the list as the median
    if iCountAG % 2 == 1:
        iMedianAG = Numbers[iCountAG//2]
#If its even then it will calculate by adding the two middle values and dividing by two to get the median
    else:
        iMiddleAG = iCountAG//2
        iMedianAG = (Numbers[iMiddleAG] + Numbers[iMiddleAG -1])/2

    return float(iMedianAG)


def main():
#This will put the output of the function into the list RealRecords
    RealRecords = getDataInput()
#Lists/dictionaries that will be needed inside the loop
    PropertyPrices = []
    CityTotals = {}
    ZipTotals = {}
    PropertyTypeTotals = {}

    for record in RealRecords:

#Each variable will be assigned from the index in the file
        sCityAG = record[1]
        sZipAG = record[2]
        sPropertyTypeAG = record[7]
        fPriceAG = float(record[8])

#the append will edit the list to include the latest price that the loop recieved
        PropertyPrices.append(fPriceAG)
#The next couple loops will use the dictionaries from earlier to update it with each
        if sCityAG in CityTotals:
            CityTotals[sCityAG] += fPriceAG
        else:
            CityTotals[sCityAG] = fPriceAG
        if sZipAG in ZipTotals:
            ZipTotals[sZipAG] += fPriceAG
        else:
            ZipTotals[sZipAG] = fPriceAG
        if sPropertyTypeAG in PropertyTypeTotals:
            PropertyTypeTotals[sPropertyTypeAG] += fPriceAG
        else:
            PropertyTypeTotals[sPropertyTypeAG] = fPriceAG

#This calculates the minium
    fMinimumAG = min(PropertyPrices)
    print(f"Minimum {fMinimumAG:>20,.2f} ")
#Maximum price
    fMaximumAG = max(PropertyPrices)
    print(f"Maximum {fMaximumAG:>20,.2f} ")
#The total price of everything
    fTotalSumAG = sum(PropertyPrices)
    print(f"Sum {fTotalSumAG:>24,.2f} ")
#Average price by dividing total price by the number of properties there is
    fAverageAG = fTotalSumAG/len(PropertyPrices)
    print(f"Avg {fAverageAG:>24,.2f} ")
#From the function earlier the median can be found
    fMedianAG = getMedian(PropertyPrices)
    print(f"Median {fMedianAG:>21,.2f} ")
#The next couple lines will be for printing out the city, zip and type summary lists
    print("\nSummary By City")
    for sCityAG, fTotalSumAG in CityTotals.items():
        print(f"{sCityAG:<25} {fTotalSumAG:>20,.2f}")
    print("\nSummary by Zip")
    for sZipAG, fTotalSumAG in ZipTotals.items():
        print(f"{sZipAG:<25} {fTotalSumAG:>20,.2f}")
    print("\nSummary by Property Type")
    for sPropertyTypeAG, fTotalSumAG in PropertyTypeTotals.items():
        print(f"{sPropertyTypeAG:<25} {fTotalSumAG:>20,}")


main()
