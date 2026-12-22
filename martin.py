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

    def levelup(self):
        self.skillpoints += 25
        self.exp = 0

    def takedamage(self, x):
        self.health -= x

    def shooting(self):
        playerscore = random.randint(self.scoring, 250)
    
    def defending(self):
        playerscore = random.randint(self.defense, 250)

    def analyze(self):
        playerscore = random.randint(self.physicals, 25)
        #temporarily buff scoring until end of combat
    def stepback(self):
        playerscore = random.randint(self.agility, 250)

    def enemychoice(self):
        enemychoice = random.randint(1,4)
        if enemychoice == 1:
            enemyscore = random.randint(self.scoring, 250)
        if enemychoice == 2:
            enemyscore = random.randint(self.defense, 250)
        if enemychoice == 3:
            enemyscore = random.randint(self.physicals, 25)
        if enemychoice == 4:
            enemyscore = random.randint(self.agility, 250)

lebron = character(100, 1, 1, 1, 1, 1, 1, 50)
trainingdummy = character(100, 0, 0, 25, 25, 25, 25, 0)
wemby = character(100, 0, 0, 50, 50, 50, 50, 0)
larrybird = character(100, 0, 0, 100, 100, 100, 100, 0)
michaeljordan = character(100, 0, 0, 150, 150, 150, 150, 0)

#incombat == False

#while incombat == True: 

#1v1 system is RNG based, with the chances being your stat - 250 against theirs
#ex: scoring = 50, your scoring moves will be generated 50 - 250