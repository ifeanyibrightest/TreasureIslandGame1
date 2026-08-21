pyramids_1 = r"""

                .,aadd"'    `"bbaa,.
            ,ad8888P'          `Y8888ba,
         ,a88888888              88888888a,
       a88888888888              88888888888a
     a8888888888888b,          ,d8888888888888a
    d8888888888888888b,_    _,d8888888888888888b
   d88888888888888888888888888888888888888888888b
  d8888888888888888888888888888888888888888888888b
 I888888888888888888888888888888888888888888888888I
,88888888888888888888888888888888888888888888888888,
I8888888888888888PY8888888PY88888888888888888888888I
8888888888888888"  "88888"  "88888888888888888888888
8::::::::::::::'    `:::'    `:::::::::::::::::::::8
Ib:::::::::::"        "        `::::::' `:::::::::dI
`8888888888P            Y88888888888P     Y88888888'
 Ib:::::::'              `:::::::::'       `:::::dI
  Yb::::"                  ":::::"           "::dP
   Y88P                      Y8P               `P
    Y'                        "
                                `:::::::::::;8"
       "888888888888888888888888888888888888"
         `"8;::::::::::::::::::::::::::;8"'
            `"Ya;::::::::::::::::::;aP"'
                ``""YYbbaaaaddPP""''
"""
print(pyramids_1)
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice_1 = input('you\'re at the crossroad, where did you want to go? Type "left" or "Right" ').lower()
if choice_1 == "left":
    choice_2 = input('You have come to a lake, There is an island in the middle of the middle of the lake'
          'type "WAIT" for the a boat, type "SWIM" to swim across').lower()
    if choice_2 == "wait":
        choice_3 = input("you arrived the island unharmed. There is houses with three doors"
                         "one red one yello and one blue. which color did you choose.").lower()
        if choice_3 == "red":
            print("it a room full of fire. Game over!")
        elif choice_3 == "yellow":
            print("you found the treasure you win!")
        elif choice_3 == "blue":
            print("you enter the room of the beast. Game over.")
        else:
            print("you choose a door that does not exit. fuck out man.")
    else:
        print("you got attacked by an anger tout. Game Over")
else:
    print("You fell into the hole. Game over!")





