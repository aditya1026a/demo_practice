
def game_win(user,computer):
    if user==computer:
        return None
    #snake vs water
    if user=="s"and computer=="w":
        return True
    elif user=="w"and computer=="s":
        return False
    #water vs gun
    if user=="w"and computer=="g":
            return True
    elif user=="g"and computer=="w":
            return False
    
    # gun vs snake
    if user=="g"and computer=="s":
                return True
    elif user=="s"and computer=="g":
                return False

rand_no=random.randint(1,3)
print("computer's turn: snake(s),water(w),gun(g)")
if rand_no==1:
    computer="s"
elif rand_no==2:
    computer="w"
else:
    computer="g"   
user=input("enter user:snake(s),Water(w),gun(g): ").lower()
result= game_win(user,computer)
print(f"\n you choose {user}")   
print(f"\n you choose {computer}")


if result is None:
    print("it is a drawn")
elif(result):
    print("you win!")
else:
    print("you lost!")        