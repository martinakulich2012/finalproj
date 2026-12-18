import tkinter
import pygame
import random

class character:
    def __init__(self, health, exp, skillpoints, scoring, defense, agility, physicals, money):
        self.health = health
        self.exp = exp
        self.skillpoints = skillpoints
        self.scoring = scoring
        self.defense = defense
        self.agility = agility
        self.physicals = physicals
        self.money = money

    def levelup():
        lebron.skillpoints += 25
        lebron.exp = 0

    def shooting():
        playerresult = random.randint(lebron.scoring, 250)
        print(playerresult)
    
    def defending():
        playerresult = random.randint(lebron.defense, 250)
        print(playerresult)

    def analyze():
        playerresult = random.randint(lebron.physicals, 25)
        print(playerresult)
        #temporarily buff shooting stat until end of combat
    def stepback():
        playerresult = random.randint(lebron.agility, 250)
        print(playerresult)
lebron = character(100, 1, 1, 1, 1, 1, 1, 50)

lebron.shooting
lebron.defending
lebron.analyze
lebron.stepback

#1v1 system is RNG based, with the chances being your stat - 250 against theirs
#ex: scoring = 50, your scoring moves will be generated 50 - 250