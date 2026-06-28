import logging
import sys

logging.basicConfig(filename='myProgramLog.txt', level=logging.DEBUG, format=' %(asctime)s -  %(levelname)s -  %(message)s')

player1_score = 0
player2_score = 0
player3_score = 0
player4_score = 0
player1_name = ''
player2_name = ''
player3_name = ''
player4_name = ''
num1 = 0
num2 = 0
operator = ''
active_player = ''

def do_math(name, current_score):
    global operator 
    
    operator = input(name + ', what would you like to do? \n Add, Subtract, Divide, Multiply, End. > ')
    
    try:
        assert operator in ['Add', 'Subtract', 'Divide', 'Multiply', 'End']
    except AssertionError:
        logging.warning('Invalid operator entered.')
        print('Please enter a valid operator!')
        return current_score

    if operator == 'End':
        print('The game is over!')
    elif operator == 'Add' or operator == 'Subtract':
        try:
            num1 = int(input('What is the number? > '))
            if operator == 'Add':
                current_score = current_score + num1
            elif operator == 'Subtract':
                current_score = current_score - num1
            print(name, 'you have', current_score, 'point(s)!')
        except ValueError:
            logging.warning('User did not enter a valid integer for points.')
            print('Error: Please enter a valid number.')
    elif operator == 'Multiply' or operator == 'Divide':
        try:
            num1 = int(input('What is the first number? > '))
            num2 = int(input('What is the second number? > '))
            if operator == 'Multiply':
                current_score = current_score + (num1 * num2)
                print(name, 'you have', current_score, 'point(s)!')
            elif operator == 'Divide':
                try:
                    current_score = current_score + (num1 // num2)
                    print(name, 'you have', current_score, 'point(s)!')
                except ZeroDivisionError:
                    logging.error('User attempted to divide by zero.')
                    print('Error: You cannot divide by zero.')
        except ValueError:
            logging.warning('User did not enter a valid integer for points.')
            print('Error: Please enter a valid number.')

    return current_score

def turn():
    global active_player, player1_score, player2_score, player3_score, player4_score, operator
    
    try:
        active_player = input('Whose turn is it? > ')

        if active_player == 'End':
            operator = 'End'
        elif active_player == player1_name:
            player1_score = do_math(player1_name, player1_score)     
        elif active_player == player2_name:
            player2_score = do_math(player2_name, player2_score)
        elif active_player == player3_name:
            player3_score = do_math(player3_name, player3_score)
        elif active_player == player4_name:
            player4_score = do_math(player4_name, player4_score)
        else:
            raise ValueError('Player not found')
    except ValueError:
        logging.error('Unrecognized player name entered.')
        print('Error: Player not found. Please check your spelling and try again.')

print("Hello and welcome to Ruslan's Fromage calculator!")
player1_name = input('What is the name of Player 1? > ')
player2_name = input('What is the name of Player 2? > ')
player3_name = input('What is the name of Player 3? > ')
player4_name = input('What is the name of Player 4? > ')
print('Welcome to Fromage, ' + player1_name + ', ' + player2_name + ', ' + player3_name + ', and ' + player4_name + '!')

while operator != 'End':
    turn()

print('The Final Scores were, ' + player1_name + ' with ' + str(player1_score) + ' points, ' + player2_name + ' with ' + str(player2_score) + ' points, ' + player3_name + ' with ' + str(player3_score) + ' points, and ' + player4_name + ' with ' + str(player4_score) + ' points. Good game everyone!')