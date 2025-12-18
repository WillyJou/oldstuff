'''
absolute import for the athlete package
'''
import athlete as ath

'''
main function that creates an instance of a boxer and an instance of a swimmer
'''
def main():
    boxer1 = ath.Boxer('Manny Pacquiao', '12/17/1978', 'Philippines', [], 'Welterweight')
    swimmer1 = ath.Swimmer('Michael Phelps', '6/30/1985', 'USA', ['Gold 2004', 'Gold 2008', 'Gold 2012', 'Gold 2016'], ['Breaststroke', 'Butterfly', 'Backstroke', 'Freestyle'])

    print(boxer1)
    print(swimmer1)

if __name__ == '__main__':
    main()

