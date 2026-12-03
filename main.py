import pygame
import pygame_gui
import sys
from sys import exit
import character
import entities
import items
import city
import math
import random


    


#Game Stuff
ahn = 1000
areas = city.areas
current_area = "J Corp Alleyways"
days = 1
actions = 5

# Set up the player real quick
player = character.player
player.suitslot = items.regsuit
player.suit_equip()

# Quick Item shop stuff

# Relationships

reeniworkshoprel = 0
chiyohazardsrel = 0
relationships = []
relationships.append("Chiyo's Hazard's")
relationships.append("Reeni's Workshop")

# Have combat slots for later
team1slot1 = None
team1slot2 = None
team1slot3 = None
team1slot4 = None
team1slot5 = None
team1backup = {}

team2slot1 = None
team2slot2 = None
team2slot3 = None
team2slot4 = None
team2slot5 = None
team2backup = {}

# Set Up Functions
def showday():
     print(f"It is Day: {days}")
     

def showplayerstats():
    pweapon1 = player.weapon1
    pweapon2 = player.weapon2
    psuit = player.suitslot
    print(f"Name: {player.name}")
    print()
    print("Status")
    print(f"Health: {player.health}/{player.maxhealth:.0f}")
    print(f"Sanity: {player.sanity}/{player.maxsanity:.0f}")
    print(f"Stagger: {player.stagger}/{player.maxstagger:.0f}")
    print(f"Status Effects: {player.statuses}")
    print()
    print("Stats")
    print(f"Fortitude: {player.fortitude}")
    print(f"Prudence: {player.prudence}")
    print(f"Temperence: {player.temperence}")
    print(f"Justice: {player.justice}")
    print()
    print("Combat Stats")
    print(f"Level: {player.level}")
    print(f"Offensive Level: {player.offensive_level}")
    print(f"Defensive Level: {player.defensive_level}")
    print(f"Reactions: {player.maxreactions}")
    print(f"Attack: {player.atk}")
    print(f"Attack Speed: {player.atkspeed}")
    print(f"Speed: {player.minspeed:.0f} - {player.maxspeed:.0f}")
    print(f"Work Ethinc: {player.workgain}")
    print(f"Work Speed: {player.workspeed}")
    print()
    print("Resistances")
    print(f"Slash Resistance: {player.slashres} | Pierce Resistance: {player.pierceres} | Blunt Resistance: {player.bluntres}")
    print(f"Slash Stagger Resistance: {player.slashstgres} | Pierce Stagger Resistance: {player.piercestgres} | Blunt Stagger Resistance: {player.bluntstgres}")
    print(f"Red Resistance: {player.redres} | Red Stagger Resistance {player.redstgres}")
    print(f"White Resistance: {player.whiteres} | White Stagger Resistance {player.whitestgres}")
    print(f"Black Resistance: {player.blackres} | Black Stagger Resistance {player.blackstgres}")
    print(f"Pale Resistance: {player.paleres}")
    print(f"Wrath Resistance: {player.wrathres} | Lust Resistance: {player.lustres}")
    print(f"Sloth Resistance: {player.slothres} | Gluttony Resistance: {player.gluttonyres}")
    print(f"Gloom Resistance: {player.gloomres} | Pride Resistance: {player.prideres}")
    print(f"Envy Resistance: {player.envyres}")
    print()
    print("Items and Equipment")
    print(f"Inventory: {player.inventory}")
    if player.weapon1 != None:
        print(f"Weapon Slot 1: {pweapon1.name}")
    else:
        print(f"Weapon Slot 1: {player.weapon1}")
    if player.weapon2 != None:
            print(f"Weapon Slot 2: {pweapon2.name}")
    else:
            print(f"Weapon Slot 2: {player.weapon2}")
    if player.suitslot != None:
        print(f"Suit Slot: {psuit.name}")
    else:
        print(f"Suit Slot: {player.suitslot}")
    print(f"Ego Gifts: {player.gifts}")
    
    
def add_to_combat(team, entity):
    global team1slot1
    global team1slot2 
    global team1slot3
    global team1slot4 
    global team1slot5

    global team2slot1 
    global team2slot2 
    global team2slot3 
    global team2slot4 
    global team2slot5 
    
    new_member = entity
    
    if team == 1:
        if team1slot1 == None:
            team1slot1 = new_member
        elif team1slot2 == None:
            team1slot2 = new_member
        elif team1slot3 == None:
            team1slot3 = new_member
        elif team1slot4 == None:
            team1slot4 = new_member
        elif team1slot5 == None:
            team1slot5 = new_member
        else:
            print("Team 1 Full")
            
    if team == 2:
        if team2slot1 == None:
            team2slot1 = new_member
        elif team2slot2 == None:
            team2slot2 = new_member
        elif team2slot3 == None:
            team2slot3 = new_member
        elif team2slot4 == None:
            team2slot4 = new_member
        elif team2slot5 == None:
            team2slot5 = new_member
        else:
            print("Team 2 Full")
        
add_to_combat(1, player)


def take_damage(entity, damage, type, affinity, sin):
    health = entity.health
    stagger = entity.stagger
    sanity = entity.sanity
    currenthealth = entity.health
    currentstagger = entity.stagger
    currentsanity = entity.sanity
    maxhealth = entity.maxhealth
    maxstagger = entity.maxstagger
    maxsanity = entity.maxsanity
    staggered = entity.staggered
    staggeredx2 = entity.staggeredx2
    staggeredx3 = entity.staggeredx3

    
    dmgmod = 0.0
    stgdmgmod = 0.0
    typedmgmod = 0.0
    typestgdmgmod = 0.0
    sindmgmod = None
    finalmod = None
    finalstgmod = None
    typedmg = None
    
    if affinity == "Slash":
        dmgmod = (dmgmod + entity.slashres)
        stgdmgmod = (stgdmgmod + entity.slashstgres)
        
    if affinity == "Blunt":
            dmgmod = (dmgmod + entity.bluntres)
            stgdmgmod = (stgdmgmod + entity.bluntstgres)
            
    if affinity == "Pierce":
            dmgmod = (dmgmod + entity.pierceres)
            stgdmgmod = (stgdmgmod + entity.piercestgres)
            
    if type == "Red":
        typedmgmod = (typedmgmod + entity.redres)
        typestgdmgmod = (typestgdmgmod + entity.redstgres)
        
    if type == "White":
            typedmgmod = (typedmgmod + entity.whiteres)
            
    if type == "Black":
        typedmgmod = (typedmgmod + entity.whiteres)
        typestgdmgmod = (typestgdmgmod  + entity.blackres)
        
    if type == "Pale":
        typedmgmod = (typedmgmod + entity.paleres)
        
        
    if sin != "None":
        # Put all the sin res here when ready deary
        
        if sindmgmod <= 0.0:
            finalmod = ((dmgmod - 1) + (typedmgmod - 1) + (-0.5))
            finalstgmod = ((stgdmgmod - 1) + (typestgdmgmod - 1))
        elif sindmgmod <= .9:
            finalmod = ((dmgmod - 1) + (typedmgmod - 1) + ((sindmgmod - 1)/2))
        elif sindmgmod >= 1.0:
            finalmod = ((dmgmod - 1) + (typedmgmod - 1) + (sindmgmod - 1))
        
    if sin == "None":
        if not any([staggered, staggeredx2, staggeredx3]):
            finalmod = ((dmgmod - 1) + (typedmgmod - 1))
            finalstgmod = ((stgdmgmod - 1) + (typestgdmgmod - 1))
        if staggered == True:
            finalmod = ((2) + (2))
            finalstgmod = ((2) + (2))
        if staggeredx2 == True:
            finalmod = ((2.5) + (2.5))
            finalstgmod = ((2.5) + (2.5))
        if staggeredx3 == True:
            finalmod = ((3) + (3))
            finalstgmod = ((3) + (3))
    
    if type == "Red":
        if finalmod != 0.0:
            noheal = health
            health = (health - (round(damage * finalmod, 1)))
            if health > noheal:
                health = noheal
            print(f"{entity.name} takes {round(damage * finalmod, 1)} Red damage")
            entity.health = health
        else:
            health = (health - (damage))
            print(f"{entity.name} takes {round(damage, 1)} Red damage")
            entity.health = health
        
        if finalstgmod != 0.0:
            nostaggerheal = stagger
            stagger = (stagger - (round(damage * finalstgmod, 1)))
            if stagger > nostaggerheal:
                stagger = nostaggerheal
            print(f"{entity.name} takes {round(damage * finalstgmod, 1)} Red stagger damage")
            entity.stagger = stagger
        else:
            stagger = (stagger - (damage))
            print(f"{entity.name} takes {round(damage * finalstgmod, 1)} Red stagger damage")
            entity.stagger = stagger

    # Stagger Systems
    if stagger <= 0 and staggered == False:
        print(f"{entity.name} gets staggered.")
        entity.staggered = True
        
    
    if stagger <= maxstagger * -.5 and staggered == True and staggeredx2 == False:
        print(f"{entity.name} is staggered+!")
        entity.staggeredx2 = True
    
    if stagger <= maxstagger * -1 and staggeredx2 == True and staggeredx3 == False:
        print(f"{entity.name} is staggered++!")
        entity.staggeredx3 = True
    
    # Dying message
    if health <= 0:
        print(f"{entity.name} has been killed.")
        entity.health = 0
        return
    

    # Display the health, stagger, and sanity if they have changed
    if health < currenthealth:
        print(f"{entity.name}'s Health: {health}/{maxhealth}")
    
    if stagger < currentstagger:
        print(f"{entity.name}'s Stagger: {stagger}/{maxstagger}")
    
    if sanity < currentsanity:
        print(f"{entity.name}'s Sanity: {sanity}/{maxsanity}")
    
    input()
    

def h2hreaction_turn(target, damage, type, affinity, sin, attacker):
    if target.health <= 0:
        print(f"{target.name} is dead")
        return

    
    if any([target.staggered, target.staggeredx2, target.staggeredx3]):
        print(f"{target.name} is staggered and cannot react.")
        take_damage(target, damage, type, affinity, sin)
        return

    if target.reactions <= 0:
        print(f"{target.name} has no reactions left.")
        take_damage(target, damage, type, affinity, sin)
        return
    
    if target.reactions > 0:
        target.reactions -= 1

    defenseaction = ['block', 'parry', 'riposte', 'counter', 'redirect', 'clash', 'dodge']
    defenseweight = [5, 3, 0, 2, 0, 0, 3]
    chosenaction = random.choices(defenseaction, weights=defenseweight, k=1)[0]
    
    if chosenaction == 'block':
        # default chance to block fully, changed with offense and defensive level, if not fully blocked partially blocked
        baseblockchance = .4
        offensivelevel = attacker.offensive_level
        defensivelevel = target.defensive_level
        levelmod = ((defensivelevel - offensivelevel) / 30)
        blockchance = 0.0
        blockreduction = -0.2
        levelreduction = (((offensivelevel - defensivelevel) /  100) - 0.1)
        
        blockchance = (baseblockchance + levelmod)
        
        if random.random() < blockchance:
            print(f"{target.name} blocks the attack.")
            input()
        else:
            print(f"{target.name} shoulders the damage.")
            input()
            damage = (damage + (blockreduction + levelreduction))
            take_damage(target, damage, type, affinity, sin)
            
    elif chosenaction == 'parry':
        # default change to parry the attack decreasing enemiies stagger and harming some depending on circumstances
        baseparrychance = .3
        offensivelevel = attacker.offensive_level
        defensivelevel = target.defensive_level
        levelmod = ((defensivelevel - offensivelevel) / 40)
        parrychance = 0.0
        
        parrychance = (baseparrychance + levelmod)
        
        if random.random() < parrychance:
            print(f"{target.name} parries the attack dealing {damage} stagger damage to {attacker.name}.")
            attacker.stagger = (attacker.stagger - damage)
            if attacker.stagger <= 0.0:
                print(f"{attacker.name} is staggered.")
                attacker.staggered = True
            input()
        else:
            print(f"{target.name} fails to parry the attack.")
            take_damage(target, damage, type, affinity, sin)
            
            
        
    elif chosenaction == 'clash':
        # chances to clash and win, clash for multiple turns, each time multiplying damage taken
        print()
    elif chosenaction == 'counter':
        # take the damage to hit freely yourself
        take_damage(target, damage, type, affinity, sin)
        
        
        if target.health <= 0.0:
            return
        if target.stagger <= 0.0:
            return
        
        
        weapon1 = None
        weapon2 = None
        weapon1dmg = None
        weapon2dmg = None
        if target.weapon1 != None:
            weapon1 = target.weapon1
            weapon1dmg = random.randint(weapon1.mindamage, weapon1.maxdamage)
            
                
                
        if target.weapon2 != None:
            weapon2 = target.weapon2
            weapon2dmg = random.randint(weapon2.mindamage, weapon2.maxdamage)
            
                
                
        if weapon1 == None:
            print(f"{target.name} punches {attacker.name} in retaliation.")
            input()
            take_damage(attacker, 1, "Red", "Blunt", "None")
        else:
            print(f"{target.name} attacks {attacker.name} in retaliation.")
            input()
            take_damage(attacker, weapon1dmg, weapon1.damage_type, weapon1.weapon_affinity, "None")
            
                    
        if weapon2 == None:
            print()
        else:
            print(f"{target.name} attacks {attacker.name} in retaliation.")
            take_damage(attacker, weapon2dmg, weapon2.damage_type, weapon2.weapon_affinity, "None")
            
    elif chosenaction == 'redirect':
        # high skill ceiling to make attacker hit enemy team memeber or team member
        print()
    elif chosenaction == 'riposte':
        # high skill ceiling to make the enemy lose their weapon causing them to have to pick it back up
        print()
    elif chosenaction == 'dodge':
        dodgechance = 0.0
        offensivelevel = attacker.offensive_level
        defensivelevel = target.defensive_level
        levelmod = ((defensivelevel - offensivelevel) / 30)
        basedodgechance = .3
        dodgechance = (basedodgechance + levelmod)
        
        if random.random() < dodgechance:
            print(f"{target.name} dodges the attack.")
            target.stagger = (target.stagger + damage)
            if target.stagger > target.maxstagger:
                target.stagger = target.maxstagger
            print(f"{target.name} gains {damage} stagger from the dodge.")
            input()
        else:
            print(f"{target.name} tries to dodge the attack.")
            print(f"{target.name} is hit by the attack.")
            input()
            take_damage(target, damage, type, affinity, sin)

def take_turn(entity):
    staggered = entity.staggered
    staggeredx2 = entity.staggeredx2
    staggeredx3 = entity.staggeredx3

    if entity.health <= 0:
        print(f"{entity.name} is dead.")
        return

    if entity.staggertimer >= 1:
            print(f"{entity.name} recovers from stagger.")
            entity.staggered = False
            entity.staggeredx2 = False
            entity.staggeredx3 = False
            entity.stagger = entity.maxstagger
            entity.staggertimer = 0

    if any([staggered, staggeredx2, staggeredx3]):
        if entity.staggertimer == 0:
            print(f"{entity.name} is staggered and cannot take their turn.")
        entity.staggertimer += 1
        return

    print(f"{entity.name} takes their turn.")
    input("Press Enter to continue")

    team1 = []
    team2 = []
    target = None
    
    if entity in (team1slot1, team1slot2, team1slot3, team1slot4, team1slot5):
        team2.extend([v for v in (team2slot1, team2slot2, team2slot3, team2slot4, team2slot5) if v is not None])
        target = random.choice(team2)
        
    if entity in (team2slot1, team2slot2, team2slot3, team2slot4, team2slot5):
            team1.extend([v for v in (team1slot1, team1slot2, team1slot3, team1slot4, team1slot5) if v is not None])
            target = random.choice(team1)
        
        
        
    
    
    entityactions = ['h2h', 'skill', 'page' ]
    actionweights = [10, 0, 0]
    chosenaction = random.choices(entityactions, weights=actionweights, k=1)[0]
    if chosenaction == 'h2h':
        weapon1 = None
        weapon2 = None
        weapon1dmg = None
        weapon2dmg = None
        
        
       
        if entity.weapon1 != None:
            weapon1 = entity.weapon1
            weapon1dmg = random.randint(weapon1.mindamage, weapon1.maxdamage)
            
            
        
        
        if entity.weapon2 != None:
            weapon2 = entity.weapon2
            weapon2dmg = random.randint(weapon2.mindamage, weapon2.maxdamage)
            
        
        
        
        if weapon1 == None:
            print(f"{entity.name} throws a punch at {target.name}.")
            h2hreaction_turn(target, 1, "Red", "Blunt", "None", entity)
            
        else:
            print(f"{entity.name} attacks {target.name} with their {weapon1.name}.")
            h2hreaction_turn(target, weapon1dmg, weapon1.damage_type, weapon1.weapon_affinity, "None", entity)
            
        if weapon2 == None:
            print()
        else:
            print(f"{entity.name} attacks {target.name} with their {weapon2.name}.")
            h2hreaction_turn(target, weapon2dmg, weapon2.damage_type, weapon2.weapon_affinity, "None", entity)
        
    elif chosenaction == 'skill':
        print()
    elif chosenaction == 'page':
        print()
       
def start_combat():
    turn_order = []

    global team1slot1
    global team1slot2 
    global team1slot3
    global team1slot4 
    global team1slot5

    global team2slot1 
    global team2slot2 
    global team2slot3 
    global team2slot4 
    global team2slot5

    if team1slot1 != None:
        team1slot1.reactions = team1slot1.maxreactions
        speed = random.randint(team1slot1.minspeed, team1slot1.maxspeed)
        turn_order.append((speed, team1slot1))
    
    if team1slot2 != None:
        team1slot2.reactions = team1slot2.maxreactions
        speed = random.randint(team1slot2.minspeed, team1slot2.maxspeed)
        turn_order.append((speed, team1slot2))
    
    if team1slot3 != None:
        team1slot3.reactions = team1slot3.maxreactions
        speed = random.randint(team1slot3.minspeed, team1slot3.maxspeed)
        turn_order.append((speed, team1slot3))
    
    if team1slot4 != None:
        team1slot4.reactions = team1slot4.maxreactions
        speed = random.randint(team1slot4.minspeed, team1slot4.maxspeed)
        turn_order.append((speed, team1slot4))
    
    if team1slot5 != None:
        team1slot5.reactions = team1slot5.maxreactions
        speed = random.randint(team1slot5.minspeed, team1slot5.maxspeed)
        turn_order.append((speed, team1slot5))
        
    if team2slot1 != None:
        team2slot1.reactions = team2slot1.maxreactions
        speed = random.randint(team2slot1.minspeed, team2slot1.maxspeed)
        turn_order.append((speed, team2slot1))
        
    if team2slot2 != None:
        team2slot2.reactions = team2slot2.maxreactions
        speed = random.randint(team2slot2.minspeed, team2slot2.maxspeed)
        turn_order.append((speed, team2slot2))
        
    if team2slot3 != None:
        team2slot3.reactions = team2slot3.maxreactions
        speed = random.randint(team2slot3.minspeed, team2slot3.maxspeed)
        turn_order.append((speed, team2slot3))
        
    if team2slot4 != None:
        team2slot4.reactions = team2slot4.maxreactions
        speed = random.randint(team2slot4.minspeed, team2slot4.maxspeed)
        turn_order.append((speed, team2slot4))
        
    if team2slot5 != None:
        team2slot5.reactions = team2slot5.maxreactions
        speed = random.randint(team2slot5.minspeed, team2slot5.maxspeed)
        turn_order.append((speed, team2slot5))
    
    for speed, entity in sorted(turn_order, key=lambda x: x[0], reverse=True):
        take_turn(entity)
        print("Next Turn")
        print()
    
def begin_encounter():
    print("An encounter has begun.")
    in_combat = True
    turns = 1
    global team1slot1
    global team1slot2 
    global team1slot3
    global team1slot4 
    global team1slot5

    global team2slot1 
    global team2slot2 
    global team2slot3 
    global team2slot4 
    global team2slot5

    while in_combat:

        if team1slot1 != None:
            if team1slot1.health <= 0:
                team1slot1 = None
        if team1slot2 != None:
            if team1slot2.health <= 0:
                team1slot2 = None
        if team1slot3 != None:
            if team1slot3.health <= 0:
                team1slot3 = None
        if team1slot4 != None:
            if team1slot4.health <= 0:
                team1slot4 = None
        if team1slot5 != None:
            if team1slot5.health <= 0:
                team1slot5 = None
        if team2slot1 != None:
            if team2slot1.health <= 0:
                team2slot1 = None
        if team2slot2 != None:
            if team2slot2.health <= 0:
                team2slot2 = None
        if team2slot3 != None:
            if team2slot3.health <= 0:
                team2slot3 = None
        if team2slot4 != None:
            if team2slot4.health <= 0:
                team2slot4 = None
        if team2slot5 != None:
            if team2slot5.health <= 0:
                team2slot5 = None

        print(f"Turn {turns}")

        if not any(v is not None for v in (team1slot1, team1slot2, team1slot3, team1slot4, team1slot5)):
            print("Everyone Has Fallen...")
            in_combat = False
            break
        if not any(v is not None for v in (team2slot1, team2slot2, team2slot3, team2slot4, team2slot5)):
            print("All Enemies Have Fallen...")
            in_combat = False
            break

        start_combat()
        turns += 1

def encounters():
    global current_area
    global ahn

    encounter_chance = 0.0
    encounterloop = False
    if current_area == "J Corp Alleyways":
        encounter_chance = 0.2
        if random.random() < encounter_chance:
            encounterloop = True
            print("Some shadowy figures approach you begging for your Ahn.")
            print(f"You have {ahn} Ahn.")
            print("What do you do?")
            print("1. Give them some money (200 Ahn)")
            print("2. Brush them off and keep walking")
            print("3. Run away as fast as possible")
            print("4. Threaten to rob them")
            print("5. Attack the one asking for money")
            print("6. Reason with them")
            print()
            while encounterloop:
                player_choice = input("Enter your choice: ")
                if player_choice == "1":
                    if ahn >= 200:
                        print()
                        print("You hand them some Ahn for their troubles.")
                        ahn -= 200
                        print(f"You have {ahn} Ahn left.")
                        input()
                        print("J Corp Waster: 'Heh, thanks for this, I can feel my luck changing already!")
                        print("They leave.")
                        input()
                        encounterloop = False
                        break
                    else:
                        attack_chance = 0.5
                        print("You don't have enough Ahn to give them.")
                        print("J Corp Waster: 'Damn it! I knew this jackass was broke!")
                        print()
                        input()
                        if random.random() < attack_chance:
                            print("J Corp Waster: 'Lets just take his organs! It'll sell for well")
                            print("They attack you!")
                            input()
                            waster1 = entities.jcorpwaster(1)
                            waster2 = entities.jcorpwaster(1)
                            waster3 = entities.jcorpwaster(1)
                            add_to_combat(2, waster1)
                            add_to_combat(2, waster2)
                            add_to_combat(2, waster3)
                            begin_encounter()
                            encounterloop = False
                            break
                        else:
                            print("J Corp Waster: 'What a load of Shite...")
                            print("They leave.")
                            input()
                            encounterloop = False
                            break
                elif player_choice == "2":
                    attack_chance = 0.7
                    print("Brushing the first figure's shoulder you keep walking.")
                    input()
                    if random.random() < attack_chance:
                        print("J Corp Waster: 'Hurry and grab em! We'll just take what we want!")
                        print("They attack you!")
                        input()
                        waster1 = entities.jcorpwaster(1)
                        waster2 = entities.jcorpwaster(1)
                        waster3 = entities.jcorpwaster(1)
                        add_to_combat(2, waster1)
                        add_to_combat(2, waster2)
                        add_to_combat(2, waster3)
                        begin_encounter()
                        encounterloop = False
                        break
                    else:
                        print("J Corp Waster: 'Asshole...")
                        print("They leave.")
                        input()
                        encounterloop = False
                        break
                elif player_choice == "3":
                    print("You bolt, avoiding any type of manipulation tactics they may employ")
                    input()
                    encounterloop = False
                    break
                else:
                    print("That is not an option.")
    
# Shop setup items
itemtype = ["Weapon", "Suit"]
                        
print()
reeniitem1 = random.choice(itemtype)
reeniitem2 = random.choice(itemtype)
reeniitem3 = random.choice(itemtype)
reeniitem4 = random.choice(itemtype)
reeniprice1 = None
reeniprice2 = None
reeniprice3 = None
reeniprice4 = None
                        
if reeniitem1 == "Weapon":
    reeniitem1 = items.reeniweapons()
    reeniprice1 = items.item_price(reeniitem1)
elif reeniitem1 == "Suit":
    reeniitem1 = items.reenisuits()
    reeniprice1 = items.item_price(reeniitem1)
if reeniitem2 == "Weapon":
    reeniitem2 = items.reeniweapons()
    reeniprice2 = items.item_price(reeniitem2)
elif reeniitem2 == "Suit":
    reeniitem2 = items.reenisuits()
    reeniprice2 = items.item_price(reeniitem2)
if reeniitem3 == "Weapon":
    reeniitem3 = items.reeniweapons()
    reeniprice3 = items.item_price(reeniitem3)
elif reeniitem3 == "Suit":
    reeniitem3 = items.reenisuits()
    reeniprice3 = items.item_price(reeniitem3)
if reeniitem4 == "Weapon":
    reeniitem4 = items.reeniweapons()
    reeniprice4 = items.item_price(reeniitem4)
elif reeniitem4 == "Suit":
    reeniitem4 = items.reenisuits()
    reeniprice4 = items.item_price(reeniitem4)



def randomizereeni():
    global reeniitem1
    global reeniitem2
    global reeniitem3
    global reeniitem4
    global reeniprice1
    global reeniprice2
    global reeniprice3
    global reeniprice4

    reeniitem1 = random.choice(itemtype)
    reeniitem2 = random.choice(itemtype)
    reeniitem3 = random.choice(itemtype)
    reeniitem4 = random.choice(itemtype)

    if reeniitem1 == "Weapon":
        reeniitem1 = items.reeniweapons
        reeniprice1 = items.item_price(reeniitem1)
    elif reeniitem1 == "Suit":
        reeniitem1 = items.reenisuits
        reeniprice1 = items.item_price(reeniitem1)
    if reeniitem2 == "Weapon":
        reeniitem2 = items.reeniweapons
        reeniprice2 = items.item_price(reeniitem2)
    elif reeniitem2 == "Suit":
        reeniitem2 = items.reenisuits
        reeniprice2 = items.item_price(reeniitem2)
    if reeniitem3 == "Weapon":
        reeniitem3 = items.reeniweapons
        reeniprice3 = items.item_price(reeniitem3)
    elif reeniitem3 == "Suit":
        reeniitem3 = items.reenisuits
        reeniprice3 = items.item_price(reeniitem3)
    if reeniitem4 == "Weapon":
        reeniitem4 = items.reeniweapons
        reeniprice4 = items.item_price(reeniitem4)
    elif reeniitem4 == "Suit":
        reeniitem4 = items.reenisuits
        reeniprice4 = items.item_price(reeniitem4)
        
    


def actionchoice():
    global current_area
    global relationships
    global ahn
    global days
    global actions
    global reeniitem1
    global reeniitem2
    global reeniitem3
    global reeniitem4
    global reeniprice1
    global reeniprice2
    global reeniprice3
    global reeniprice4
    if player.health <= 0:
        print()
        print("You have died.")
        print(f"Days Survived: {days}")
        print(f"Total Ahn Collected: {ahn}")
        print(f"Player Level {player.level}")
        return
    travel = {"1", "Travel", "travel", "T", "t"}
    interact = {"2", "Interact", "interact", "It", "it"}
    combatskills = {"3", "Combat Skills", "combat skills", "combat Skills", "Combat skills", "CS", "cs"}
    characterstatus = {"4", "Character Stats", "Character stats", "character Stats", "character stats", "CHS", "chs"}
    inventory = {"5", "Inventory", "inventory", "i", "I"}
    Team = {"6", "Team", "team", "Te", "te"}
    save = {"7", "Save", "save", "s", "S"}
    print(f"You have {actions} actions left")
    print(f"Current Area: {current_area}")
    print("\n" + areas[current_area]["description"])
    print("What do you do?")
    print("1. Travel")
    print("2. Interact")
    print("3. Combat Skills")
    print("4. Character Stats")
    print("5. Inventory")
    print("6. Team")
    print("7. Save")
    selected_action = input()
    if selected_action in travel:
        while True:
            print(areas[current_area]["exits"])
            choice = input("Where do you go? ('Stop' to go back.): ")
        
            if choice == "Stop":
                print("Going Back")
                break
            
            exits = areas[current_area]["exits"]
            numerical_choices = {str(i + 1): exit_name for i, exit_name in enumerate(exits)}
            if choice in numerical_choices:
                choice = numerical_choices[choice]
            if choice in exits:
                print(f"You go to {choice}")
                current_area = choice
                encounters()
                break
            else:
                print("Can't do that")
        actionchoice()
    elif selected_action in interact:
        
        if areas[current_area].get("interactable"):
            buy = ["Buy", "buy"]
            sell = ["Sell", "sell"]
            if areas[current_area].get("relationship"):
                print(f"{areas[current_area]["name"]} Relationship: {areas[current_area]["relationship"]}")
            else:
                print()
                
                
            print(areas[current_area]["interactable"])
            
            
            if areas[current_area]["name"] == "Reeni's Workshop":
                print()
                choice = input("What would you like to do? (Stop to go back) ")
                while True:
                    
                    if choice in buy:
                        print()
                        print(f"Current Ahn: {ahn}")
                        print()
                        if reeniitem1 is not None:
                            print("Items for Sale:")
                            print("1.")
                            items.item_display(reeniitem1)
                            print(f"Price: {reeniprice1} Ahn")
                            print()
                        else:
                            print()
                            print("Shop Slot 1 Out of Stock")
                            print()
                        if reeniitem2 is not None:
                            print("2.") 
                            items.item_display(reeniitem2)
                            print(f"Price: {reeniprice2} Ahn")
                            print()
                        else:
                            print()
                            print("Shop Slot 2 Out of Stock")
                            print()
                        if reeniitem3 is not None:
                            print("3.")
                            items.item_display(reeniitem3)
                            print(f"Price: {reeniprice3} Ahn")
                            print()
                        else:
                            print()
                            print("Shop Slot 3 Out of Stock")
                            print()
                        if reeniitem4 is not None:
                            print("4.")
                            items.item_display(reeniitem4)
                            print(f"Price: {reeniprice4} Ahn")
                            print()
                        else:
                            print()
                            print("Shop Slot 4 Out of Stock")
                            print()

                        itemchoice = input("Which item would you like to buy? (Stop to go back) ")

                        while True:
                            if itemchoice == "Stop" or itemchoice == "stop":
                                print("Going Back")
                                break
                            elif itemchoice == "1":
                                if ahn >= reeniprice1:
                                    print(f"You bought {reeniitem1.name} for {reeniprice1} Ahn.")
                                    player.inventory.append(reeniitem1)
                                    ahn -= reeniprice1
                                    reeniitem1 = None
                                    reeniprice1 = None
                                    print(f"You have {ahn} Ahn left.")
                                    
                                    break
                                else:
                                    print("You don't have enough Ahn for that item.")
                                    itemchoice = input("Which item would you like to buy? (Stop to go back) ")
                            elif itemchoice == "2":
                                if ahn >= reeniprice2:
                                    print(f"You bought {reeniitem2.name} for {reeniprice2} Ahn.")
                                    player.inventory.append(reeniitem2)
                                    ahn -= reeniprice2
                                    reeniitem2 = None
                                    reeniprice2 = None
                                    print(f"You have {ahn} Ahn left.")
                                    
                                    break
                                else:
                                    print("You don't have enough Ahn for that item.")
                                    itemchoice = input("Which item would you like to buy? (Stop to go back) ")
                            elif itemchoice == "3":
                                if ahn >= reeniprice3:
                                    print(f"You bought {reeniitem3.name} for {reeniprice3} Ahn.")
                                    player.inventory.append(reeniitem3)
                                    ahn -= reeniprice3
                                    reeniitem3 = None
                                    reeniprice3 = None
                                    print(f"You have {ahn} Ahn left.")
                                    
                                    break
                                else:
                                    print("You don't have enough Ahn for that item.")
                                    itemchoice = input("Which item would you like to buy? (Stop to go back) ")
                            elif itemchoice == "4":
                                if ahn >= reeniprice4:
                                    print(f"You bought {reeniitem4.name} for {reeniprice4} Ahn.")
                                    player.inventory.append(reeniitem4)
                                    ahn -= reeniprice4
                                    reeniitem4 = None
                                    reeniprice4 = None
                                    print(f"You have {ahn} Ahn left.")
                                   
                                    break
                                else:
                                    print("You don't have enough Ahn for that item.")
                                    itemchoice = input("Which item would you like to buy? (Stop to go back) ")
                            else:
                                print("That isn't an option")
                                itemchoice = input("Which item would you like to buy? (Stop to go back) ")
                        print()
                        
                        break
                    elif choice in sell:
                        print()
                        
                        break
                    elif choice == "Stop":
                        break
                    else:
                        print("That isn't an option")
                        choice = input("What would you like to do? (Stop to go back) ")
        else:
            print("There's nothing to interact with here.")
        input()
        actionchoice()
    elif selected_action in combatskills:
        print()
        actionchoice()
    elif selected_action in characterstatus:
        showplayerstats()
        input()
        actionchoice()  
    elif selected_action in inventory:
        option1 = ["View Item", "view item", "View item", "view Item", "1"]
        option2 = ["Equip Item", "equip item", "Equip item", "equip Item", "2"]
        option3 = ["Unequip Item", "unequip item", "Unequip item", "unequip Item", "3"]
        option4 = ["Use Item", "use item", "Use item", "use Item", "4"]
        option5 = ["Drop Item", "drop item", "Drop item", "drop Item", "5"]

        while True:
            print()
            print("Inventory:")
            player_inventory = player.inventory
            for item in player_inventory:
                print(f"- {item.name} (Type: {item.item_type})")
            print()
            print("Equiped Items:")
            print(f"Weapon 1: {player.weapon1.name if player.weapon1 is not None else 'None'}")
            print(f"Weapon 2: {player.weapon2.name if player.weapon2 is not None else 'None'}")
            print(f"Suit: {player.suitslot.name if player.suitslot is not None else 'None'}")
            print()
            print("Inventory Actions:")
            print("1. View Item")
            print("2. Equip Item")
            print("3. Unequip Item")
            print("4. Use Item")
            print("5. Drop Item")

            
            choice = input("What would you like to do? (Stop to go back) ")
            

            if choice in option1:
                print("What Item would you like to view?")
                for item in player_inventory:
                    print(f"- {item.name} (Type: {item.item_type})")
                    print()
                item_choice = input("Enter the name of the item you want to view (or type 'Stop' to go back): ")
                while True:
                    if item_choice == "Stop":
                        print("Going Back")
                        break
                    for item in player_inventory:
                        if item_choice == item.name:
                            items.item_display(item)
                            break
                    else:
                        print("That item is not in your inventory.")
                    item_choice = input("Enter the name of the item you want to view (or type 'Stop' to go back): ")
                break
            elif choice in option2:
                print("What Item would you like to equip?")
                for item in player_inventory:
                    print(f"- {item.name} (Type: {item.item_type})")
                print()
                item_choice = input("Enter the name of the item you want to equip (or type 'Stop' to go back): ")
                while True:
                    if item_choice == "Stop":
                        print("Going Back")
                        break
                    for item in player_inventory:
                        if item_choice == item.name:
                            if item.item_type == "Weapon":
                                if player.weapon1 is None:
                                    player.weapon1 = item
                                    print(f"You have equipped {item.name} as Weapon 1.")
                                    player_inventory.remove(item)
                                elif player.weapon2 is None:
                                    player.weapon2 = item
                                    print(f"You have equipped {item.name} as Weapon 2.")
                                else:
                                    print("You already have two weapons equipped. Please unequip one first.")
                            elif item.item_type == "Armor":
                                if player.suitslot is None:
                                    player.suitslot = item
                                    player.suit_equip()
                                    print(f"You have equipped {item.name} as your Suit.")
                                    player_inventory.remove(item)
                                else:
                                    print("You already have a suit equipped. Please unequip it first.")
                            break
                    else:
                        print("That item is not in your inventory.")
                    item_choice = input("Enter the name of the item you want to equip (or type 'Stop' to go back): ")
                break
            elif choice in option3:
                    
                print("You have the following items equipped:")
                if player.weapon1 is not None:
                    print(f"1. Weapon 1: {player.weapon1.name}")
                else:
                    print("1. Weapon 1: None")
                if player.weapon2 is not None:
                    print(f"2. Weapon 2: {player.weapon2.name}")
                else:
                    print("2. Weapon 2: None")
                if player.suitslot is not None:
                    print(f"3. Suit: {player.suitslot.name}")
                else:
                    print("3. Suit: None")

                unequip_choice = input("Enter the number of the item you want to unequip (or type 'Stop' to go back): ")
                while True:

                    if unequip_choice == "Stop" or unequip_choice == "stop":
                        print("Going Back")
                        break
                    elif unequip_choice == "1":
                        if player.weapon1 is not None:
                            player.inventory.append(player.weapon1)
                            print(f"You have unequipped {player.weapon1.name}.")
                            player.weapon1 = None
                        else:
                            print("You don't have a weapon equipped in slot 1.")
                        break
                    elif unequip_choice == "2":
                        if player.weapon2 is not None:
                            player.inventory.append(player.weapon2)
                            print(f"You have unequipped {player.weapon2.name}.")
                            player.weapon2 = None
                        else:
                            print("You don't have a weapon equipped in slot 2.")
                        break
                    elif unequip_choice == "3":
                        if player.suitslot is not None:
                            player.inventory.append(player.suitslot)
                            print(f"You have unequipped {player.suitslot.name}.")
                            player.suitslot = None
                        else:
                            print("You don't have a suit equipped.")
                        break
                    else:
                        print("That is not a valid option.")
                        unequip_choice = input("Enter the number of the item you want to unequip (or type 'Stop' to go back): ")
                print()
                break
            elif choice in option4:
                print()
            elif choice in option5:
                print()
            elif choice == "Stop" or choice == "stop":
                    
                break
            
        print()
        actionchoice()
    elif selected_action in Team:
        print("Team Members:")
        print(f"Slot 1: {team1slot1.name if team1slot1 is not None else 'Empty'}")
        print(f"Slot 2: {team1slot2.name if team1slot2 is not None else 'Empty'}")
        print(f"Slot 3: {team1slot3.name if team1slot3 is not None else 'Empty'}")
        print(f"Slot 4: {team1slot4.name if team1slot4 is not None else 'Empty'}")
        print(f"Slot 5: {team1slot5.name if team1slot5 is not None else 'Empty'}")
        input()
        actionchoice()
    elif selected_action in save:
        print()
        actionchoice()  
    else:
        print("That is not an option")
        input()
        actionchoice()

# Set up the game
def start_game():
    input("Press Enter to Continue. ")
    print("As you open your eyes you look around to see a few trash bins and huge crowding walls...")
    input()
    print("for whatever reason you've now found yourself stranded and alone in J Corp.")
    print("This new situation won't stop you from surviving in this unfair city...")
    input()
    # Change Players name from Player
    print("My name is...")
    player_name = input("Enter a Name: ")
    player.name = player_name
    print(f"This is the beginning of {player_name}'s Purgatory")
    input()
    showday()
    actionchoice()

# Visuals
screen_size = (1500, 750)

pygame.init()

screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption("OWPMG")
manager = pygame_gui.UIManager(screen_size)
clock = pygame.time.Clock()

#Menu Buttons
startgame_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((-200, 200), (150, 75)),
    text="Start Game",
    manager=manager,
    anchors={'right': 'right'})
continue_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((-200, 300), (150, 75)),
    text="Continue",
    manager=manager,
    anchors={'right': 'right'}
)
settings_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((-200, 400), (150, 75)),
    text="Settings",
    manager=manager,
    anchors={'right': 'right'}
)
quit_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((-200, 500), (150, 75)),
    text="Quit",
    manager=manager,
    anchors={'right': 'right'}
)

#settings panel

settings = {
    "resolution": "1500x750"
}
settings_panel = pygame_gui.elements.UIPanel(
    relative_rect=pygame.Rect((0, 0), (400, 400)),
    manager=manager,
    visible=False,
    anchors={'center': 'center'}
)
pygame_gui.elements.UILabel(
    relative_rect=pygame.Rect((5, 10), (380, 30)),
    text="Settings",
    manager=manager,
    container=settings_panel
)
current_resolution = pygame_gui.elements.UILabel(
    relative_rect=pygame.Rect((5, 60), (380, 30)),
    text="Resolution",
    manager=manager,
    container=settings_panel
)
resolution_dropdown = pygame_gui.elements.UIDropDownMenu(
    options_list=[
        "800x600",
        "1024x768",
        "1280x720",
        "1366x768",
        "1440x900",
        "1500x750",
        "1600x900",
        "1920x1080",
    ],
    starting_option="1500x750",
    relative_rect=pygame.Rect((10, 90), (380, 30)),
    manager=manager,
    container=settings_panel,
)
close_settings_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((10, 10), (50, 20)),
    text="Close",
    manager=manager,
    container=settings_panel
)


# Ingame UI
day_label = pygame_gui.elements.UILabel(
    relative_rect=pygame.Rect((5, 10), (100, 30)),
    text=f"Day: {days}",
    manager=manager,
    visible=False,
    anchors={'top': 'top', 'left': 'left'}
)
ahn_label = pygame_gui.elements.UILabel(
    relative_rect=pygame.Rect((5, 50), (100, 30)),
    text=f"Ahn: {ahn}",
    manager=manager,
    visible=False,
    anchors={'top': 'top', 'left': 'left'}
)
bottom_bar = pygame_gui.elements.UIPanel(
    relative_rect=pygame.Rect((0, 0), (screen_size[0], 100)),
    manager=manager,
    visible=False,
    anchors={'bottom': 'bottom'}
)
# ingame buttons

character_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((-200, -125), (150, 75)),
    text="Character",
    manager=manager,
    visible=False,
    anchors={'right': 'right', 'bottom': 'bottom'},
)
character_panel = pygame_gui.elements.UIPanel(
    relative_rect=pygame.Rect((0, 0), (600, 600)),
    manager=manager,
    visible=False,
    anchors={'center': 'center'}
)
close_character_button = pygame_gui.elements.UIButton(
    relative_rect=pygame.Rect((-100, 10), (75, 25)),
    text="Close",
    manager=manager,
    container=character_panel,
    anchors={'top': 'top', 'right': 'right'}
)



ingameplayer = pygame.Rect(100, 100, 50, 50)

def menudraw():
    screen.fill((128, 128, 128))
    manager.draw_ui(screen)

def gamedraw():
    screen.fill ((20, 20, 20))
    manager.draw_ui(screen)
    
    
def loadplayer():
    pygame.draw.rect(screen, (255, 0, 0), ingameplayer)
def hidemenu():
    startgame_button.hide()
    settings_button.hide()
    continue_button.hide()
    quit_button.hide()  
def showgame():
    day_label.show()
    ahn_label.show()
    bottom_bar.show()
    character_button.show()


def completeupdate():
    pygame.display.update()
    
gamerunning = False

while True:
    time = clock.tick(60) / 1000.0
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == startgame_button:
                gamerunning = True
                hidemenu()
            elif event.ui_element == settings_button:
                settings_panel.show()
                print("Settings")
            elif event.ui_element == quit_button:
                pygame.quit()
                sys.exit()
            elif event.ui_element == close_settings_button:
                settings_panel.hide()
            elif event.ui_element == character_button:
                if character_panel.visible:
                    character_panel.hide()
                else:
                    character_panel.show()
            elif event.ui_element == close_character_button:
                character_panel.hide()

        if event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED:
            if event.ui_element == resolution_dropdown:
                width, height = map(int, event.text.split("x"))
                current_res = (width, height)

                screen = pygame.display.set_mode(current_res)
                manager.set_window_resolution(current_res)
                
                print()
            
        # Makes the buttons and stuff work
        manager.process_events(event)
    
    manager.update(time)

    if not gamerunning:
        menudraw()
    else:
        gamedraw()
        showgame()


     
    completeupdate()
    
    
    
    
    







