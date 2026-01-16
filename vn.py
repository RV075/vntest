import random

menu = input("""
1. start
2. options
3. credits
4. exit
5. random
""").lower().strip()

# if menu == 1 or "start":
#     # starts game
# elif menu == 2 or "options":
#      # language
# elif menu == 3 or "credits":
#     # no ai
# elif menu == 4 or "exit":
#     # leave game
# elif menu == 5 or "random":
#     random.choice
#     #choose random option from menu

scenes = [""" sunset
                       ||
               \       ||       /         /\
                \     ****     /         //\\
   /\              **      **           ///\\\
  //\\           **          **         ///\\\
  //\\     ==== **            ** ====  ////\\\\
_%//\\_,___,__,__**          **___,_____,,||@,__,_
_%@||___,__ __,,__ **      **_,__ __,_ _ $%$@% _,_
@%@%##                ****               ##%%%@@@@
                
""",

""" waterfall

 _____
⨌⨌
⨌

"""
]
while True:
    print("\nas the sun goes down, you make the spontaneous decision to take a walk by yourself in a forest while on vacation in *-?-*")
    print("\nwait, there's a part missing")
    country = input("do you still remember which country you're in? [enter country: ").lower().strip()
    print(f"\nright, it's midnight when you make the spontaneous decision to take a walk by yourself in a forest while on vacation in {country} when you hear a faint, mysterious sound coming from a distance")
    choice = input("what do you do?\noption 1: take a closer look / option 2: continue walking / option 3: stand still ").lower().strip()
    if choice == 1:
        print("1")
    elif choice == 2:
        print("2")
    elif choice == 3:
        print("3")
    else:
        print("choose a valid option")