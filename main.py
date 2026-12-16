import random
import math
from numpy.random import choice
from classes import FoundAll
from classes import relu
import numpy as np
import matplotlib.pyplot as plt
#Let us define the setting of the game, and the specifications
#There will be an agent that, given a state, will take actions
#We will first continue with the matchbox method
#We must first define what the environment is
#Let 2 models play against each other, this could be easier
#First, think about, for every state, how we could model the beads. We could create a dictionary, each for one state, where the keys are the state
#And the values is a tuple of how many beads there are for each choice that is possible. We can use 0 beads if the value is not possible at that stage
#We can start by defining a take_action function, that for every state, given as a parameter, as a dictionary, we return the action we take.
#The state is actually just a number, since it's how many balls are left when its the agents turn
#And the dictionary should be one for each model, keys are numbers from 1 to 3, and the values are a tuple of the number of beads
#Don't make it a tuple, rather a list. Don't try to be efficient, just correct at first
#Opening All of the Files:
fA = open('logsA.txt', mode="w")
#fB = open('logsB.txt', mode="w")
fB = fA
fHA = open('High-levelA.txt', mode="w")
fHB = open('High-levelB.txt', mode="w")


#A: Making the list for all the possible states, for mA and for mB.
#These are the dictionaries of actions, to keep track of what was chosen and change the beads
#For the according choices depending on whether the model has won or lost this game
#This will, for simplicity later, store the index of the choice in the list of choices for each state
#So we can access it directly later on
n = 1000
k=18
statesA = {}
statesB = {}
for j in range(1,22):

    lst_ma = []
    for i in range(1, 4):
        lst_ma.append(3)
        #This is setting the number of the beads at the beginning to 3 per number 
        #Here, there should be 1 list of 3 elements, each being 3, and each index + 1 corresponding to the number played. 
        #Don't forget the +1
    assert len(lst_ma) == 3
    statesA[j] = lst_ma
    lst_mb = []
    for k in range(1, 4):
        lst_mb.append(3)
        #This is setting the number of the beads at the beginning to 3 per number 
        #Here, there should be 1 list of 3 elements, each being 3, and each index + 1 corresponding to the number played. 
        #Don't forget the +1
    assert len(lst_mb) == 3
    statesB[j] = lst_mb
assert len(statesA) == 21
assert len(statesB) == 21
lst_actsA = {}
lst_actsB = {}
Ahas_won = None

def store_stats(state_num, choice_num, stats_source, stats_output):
    try:
        stats_output.append(relu(stats_source[state_num][choice_num])/relu(stats_source[state_num][0] + stats_source[state_num][1] + stats_source[state_num][2]))
    except ZeroDivisionError:
        stats_output.append(1/3)
def update_all(k, decision_lst, states_lst):
    """
    This function takes in an integer, 3, 1, or -1 is what the model will add to each value that contributed to this final state.
    It also takes in another parameter, the dictionary of states to update,
    It goes back to the global list lst_actsA, or lst_actsB, depending on the list given, and updates each list of each dictionary 
    Win: +3 beads to all winning choices, Draw: +1 bead to all winning choices, Loss: -2 beads to all losing choices
    """
    for i in decision_lst.items():
        if states_lst[i[0]][i[1]] + k >= 0:
            states_lst[i[0]][i[1]] +=k
        else:
            states_lst[i[0]][i[1]] = 0
    return states_lst
choose1prob = []
choose2prob = []
choose3prob = []
choose4prob = []
choose5prob = []
choose6prob = []

#print(update_all(2, {2:1, 4:2, 13:0}, statesA))
acount = 0
bcount = 0
for q in range(0, n):
    def ma_action(num_beads=21):
        global Bhas_won, Ahas_won
        print("A called", file=fA)
        currstate = statesA[num_beads]
        sum_of_beads = relu(currstate[0]) + relu(currstate[1]) + relu(currstate[2])
        #assert all(relu(i/sum_of_beads) <= 1 for i in currstate )
        if num_beads >= 3:
            try:
                action = choice([1,2,3], 1, [relu(i/sum_of_beads) for i in currstate])[0]
            except ZeroDivisionError:
                action = choice([1,2,3], 1, [1/3, 1/3, 1/3])[0]

        elif num_beads == 2:
            try:
                sum_of_beads2 =relu(currstate[0]) + relu(currstate[1])
                action = choice([1,2], 1, [relu(i/sum_of_beads2) for i in currstate[:2]])[0]
            except ZeroDivisionError:
                action = choice([1,2], 1, [1/2, 1/2])[0]
        elif num_beads == 1:
            action = 1
        lst_actsA[num_beads] = action-1
        print(f"Current Number of Beads {num_beads} \nChose {action}\nCurrent state: {currstate}", file=fA, flush=True)

        num_beads = num_beads - action
        print(f"The number of beads after removal by A are {num_beads}\n\n", file=fA)


        if num_beads != 0:
            print("Calling B", file=fA)
            mb_action(num_beads=num_beads)
            print("Setting A to HAS WON", file=fA)
            
        else:
            print("Setting A to HAS NOT WON", file=fA)

            Ahas_won = False
            raise FoundAll("A has lost")


    def mb_action(num_beads=21):
        global Ahas_won
        print("B called", file =fB)
        currstate = statesB[num_beads]
        sum_of_beads = relu(currstate[0]) + relu(currstate[1]) + relu(currstate[2])
        #assert all(i/sum_of_beads <= 1 for i in currstate )
        if num_beads >= 3:
            try:
                action = choice([1,2,3], 1, [relu(i/sum_of_beads) for i in currstate])[0]
            except ZeroDivisionError:
                action = choice([1,2,3], 1, [1/3, 1/3, 1/3])[0]

        elif num_beads == 2:
            try:
                sum_of_beads2 =relu(currstate[0]) + relu(currstate[1])
                action = choice([1,2], 1, [relu(i/sum_of_beads2) for i in currstate[:2]])[0]
            except ZeroDivisionError:
                action = choice([1,2], 1, [1/2, 1/2])[0]
        elif num_beads == 1:
            action = 1
        print(f"Current Number of Beads {num_beads} \nChose {action}\nCurrent state: {currstate}", file=fB, flush=True)

        lst_actsB[num_beads] = action-1
        num_beads = num_beads-action
        print(f"The number of beads after removal by B {num_beads}\n\n", file=fB)
        if num_beads != 0:
            print("Calling A", file=fB)
            ma_action(num_beads=num_beads)
            print("Setting B to HAS WON", file=fA)

        else:
            print("Setting B to HAS NOT WON", file=fA)

            Ahas_won = True
            raise FoundAll("A has won")



    

    #We shall take as a variant num_beads, where it is a strictly positive strictly decreasing number, and the base case is at 0.
    #I think this update all function is not optimal for the structure of the function, since it is passing through every case back when it rolls back the stack. Therefore, a simple stack, setting
    #Has_Won to true, o
    try:
        ma_action()
    except FoundAll:
        if Ahas_won:
            update_all(3, lst_actsA, states_lst=statesA)
            update_all(-2, lst_actsB, states_lst=statesB)
            acount += 1
        else:
            update_all( 3, lst_actsB, states_lst=statesB)
            update_all(-2, lst_actsA, states_lst=statesA)
            bcount += 1
        print(f"{statesA=}", file=fA)
        print(f"{statesB=}",file=fB)
        store_stats(18, 0, statesA, choose1prob)
        store_stats(18, 1, statesA, choose2prob)
        store_stats(18, 2, statesA, choose3prob)
        store_stats(18, 0, statesB, choose4prob)
        store_stats(18, 1, statesB, choose5prob)
        store_stats(18, 2, statesB, choose6prob)
        print(f"Games finished: {q}/{n}", file=fHA)
        print(f"Games won by A {acount}         Games won by B {bcount}", file=fHA)
        print(f"Current Game: {q}\nurrent states:\nWeights of A:{statesA}\n", file=fHB)
        print(f"Weights of B:{statesB}", file=fHB)

    lst_actsA = {}
    lst_actsB = {}
    Ahas_won = None
print(choose1prob)
print(choose2prob)
print(choose3prob)

plt.plot(range(n), choose1prob, label="A Probability of choosing 1")
plt.plot(range(n), choose2prob, label="A Probability of choosing 2")
plt.plot(range(n), choose3prob, label="A Probability of choosing 3")
plt.plot(range(n), choose4prob, label="B Probability of choosing 1")
plt.plot(range(n), choose5prob, label="B Probability of choosing 2")
plt.plot(range(n), choose6prob, label="B Probability of choosing 3")
plt.legend()
plt.show()
