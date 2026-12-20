
from Numerology import Numerology

def main():
    AGname = input("What is your full name? ").strip()
    AGdob = input("What is your birth date, in mm-dd-yyyy format: ").strip()

    n = Numerology(AGname, AGdob)


    print(f'Client Name: {AGname}')
    print(f'Client DOB: {AGdob}')
    print(f'Life Path: {n.getLifePath()}')
    print(f'Attitude: {n.getAttitude()}')
    print(f'Birthday: {n.getBirthday()}')
    print(f'Personality: {n.getPersonality()}')
    print(f'Power Name: {n.getPowerName()}')
    print(f'Soul: {n.getSoul()}')

if __name__ == '__main__':
    main()