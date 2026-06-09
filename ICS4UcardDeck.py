#march 9, 2026
cardtxt=open("carddata.txt","r")
list=[[], [], [], []]
vcounter=0
scounter=0

value=(cardtxt.readline().rstrip("\n")).split(',') #reads the values from the text file seperated bt the commas
suits=(cardtxt.readline()).split(',') #reads the suits from the text file seperated bt the commas
cardtxt.close()

for i in range(len(suits)):
    vcounter=0 
    for i in range(len(value)): #loops through the values for the suit
        list[scounter].append(suits[scounter]+value[vcounter]) #adds the current suit and the current value to the lisy
        vcounter+=1 #value goes up by one so it can add the net valeu
    scounter+=1 #changes the suit after its done adding all the values for that suit

global another
another='a' #i just added this so it says "would you like to remove a card" the first time, then switches to saying "another card"
global updated
updated=1

def inputloop():
    global updated
    global another
    if updated==1: #only if the deck has been updated it prints it
        print('\n                 Deck \n ' +(str(list).replace('[', '').replace(']', '').replace(',', '').replace("'", "").replace('A', 'A\n')))
        updated=0 #changes updated to 0 so it doesnt print it again unless its updated
    remove_yn=input('Would you like to remove ' + another+' card? ')

    if remove_yn == 'y' or remove_yn == 'yes':
        another='another'
        removedcard=input('Which card would you like to remove? Please write it in the format "Jack of hearts"'
        ' or "HJ", or "10 of hearts" or "H10", for example ').upper() #changes it to all caps 
        
        if ' OF ' in removedcard: #if it was entered as value of suit this converts it to the format used in the list
            splitcard=removedcard.split(' OF ') #splits what they entered by ' of '
            if '10' in removedcard: #this takes the first item in splitcard if its 10, instead of the first character of the first item like i did for everything else, cause if it took the first character 10 would be seen as 1
                removedcard=(splitcard[1][0]+splitcard[0]).upper() #sets removedcard to the first charatcer of the suit + 10
            else:
                removedcard=(splitcard[1][0]+splitcard[0][0]).upper() #sets removedcard to teh first character of each each word entered. for example jack of hearts -> jack, hearts -> j h -> HJ
        scounter=0#resets the counter. im just reusing suit counter so i dont have to make a new variable
        for i in range(4): #for each of the suits(sublists)
            if removedcard in list[scounter]: #if its in the current sublist
                list[scounter][(list[scounter].index(removedcard))] = '——' #changes the one chosen to be removed to '--'
                updated=1 #sets updated to 1 so it knows that the list has actually been changed, and when it loops it prints the new list
                inputloop()
            else:   
                updated=0
            scounter+=1

        if updated==0: #if it hasnt been updated after looping through all the sublists and checking if it was entered, ehihc means they didnt type a card in any of the ways i accounted fro above
            print('Thats not a card in the deck, please try again\n')
            inputloop() #loops so you can enter it again

    elif remove_yn == 'n' or remove_yn == 'no': #if they didnt want to remove a card it just says ok
        print('Ok')
    else: #if they didnt write yes or no 
        print('Please type yes or no')
        inputloop() #it loops so they can try again
 
inputloop()