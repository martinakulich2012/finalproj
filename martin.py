import tkinter
import pygame
import random

class character:
    def __init__(self, health, exp, skillpoints, scoring, defense, physicals, money):
        self.health = 100
        self.exp = 1
        self.skillpoints = 1
        self.scoring = 1
        self.defense = 1
        self.physicals = 1
        self.money = 50

    def shooting():
        playerresult = random.randint(lebron.scoring, 250)
        print(playerresult)
    
    def defending():
        playerresult = random.randint(lebron.defense, 250)
        print(playerresult)
lebron = character(100, 1, 1, 1, 1, 1, 50)

lebron.shooting
lebron.defending

#maybe 1v1 system is RNG based, with the chances being your stat - 250 against theirs
#ex: scoring = 50, your scoring moves will be generated 50 - 250