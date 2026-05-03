''' abouslte value '''

def main():
    number = int(input('enter a number: '))
    if number < 0:
        number = -number
        
    print(f'the absoulte value of your number is {number}')

main()