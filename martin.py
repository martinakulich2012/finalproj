import tkinter
import pygame

class character:
    def __init__(self, health, exp, scoring, defense, rebounding, physicals):
        self.health = 100
        self.exp = 0
        self.scoring = 0
        self.defense = 0
        self.rebounding = 0
        self.physicals = 0

lebron = character(100, 0, 0, 0, 0, 0)

print(lebron.health)