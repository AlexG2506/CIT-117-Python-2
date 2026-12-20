
from NumerologyLifePathDetails import NumerologyLifePathDetails

def main():
    # This will validate the date and name
    AGname = input("What is your full name? ").strip()
    while not AGname:
        print("Name cannot be empty.")
        AGname = input("What is your full name? ").strip()
    AGdob = input("What is your birth date, in mm-dd-yyyy format: ").strip()


#this will check the digits and seperators
    digits_only = AGdob.replace('-', '').replace('/', '')
    while len(digits_only) != 8 or not digits_only.isdigit() or ('-' not in AGdob and '/' not in AGdob):
        print("Please type a birthdate with 8 digits including dashes or slashes")
        AGdob = input("What is your birth date, in mm-dd-yyyy format: ").strip()
        digits_only = AGdob.replace('-', '').replace('/', '')

    n = NumerologyLifePathDetails(AGname, AGdob)


    print(f'Client Name: {AGname}')
    print(f'Client DOB: {AGdob}')
    print(f'Life Path: {n.LifePath}')
    print(f'Attitude: {n.Attitude}')
    print(f'Birthday: {n.BirthDay}')
    print(f'Personality: {n.Personality}')
    print(f'Power Name: {n.PowerName}')
    print(f'Soul: {n.Soul}')
    print(f'{n.LifePathDescription}')

if __name__ == '__main__':
    main()