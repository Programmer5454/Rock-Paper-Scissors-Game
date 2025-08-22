import random




# حفظ صور الاختيارات في متغيرات

Rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

Paper="""
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

"""

Scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""





# حفظ اختيار الكومبيوتر في متغير

computer=random.choice(["Rock","Paper","Scissors"])




# الرسالة الترحيبية

print("         *** Welcome to my game: 'Rock' , 'Paper' , 'Scissors'")




#'طلب من المستخدم انه اذا كان يريد ان يفهم القواعد يكتب 'نعم

person=input("-Did you want to understand the game rules ? ").capitalize()






# القيام بالشرط بالنسبة للقواعد

if person=="Yes":
  print("""                       *** Rules ***
                 1)-Rock beats Scissors.
                 2)-Scissors beats Paper.
                 3)-Paper beats Rock.
                 4)-If there is not win ,repeated the game.""")



# طلب من المستخدم ان يختار: حجر ,ورقة ,مقص

person2=input("Choose one of the options : Rock ,Paper ,Scissors\n-->").capitalize()


# 'القيام بمجموعة شروط بالنسبة لاختيار 'المستخدم

if person2=="Rock":
  print(f"Your choice :{Rock}")

elif person2=="Paper":
  print(f"Your choice :{Paper}")

elif person2=="Scissors":
  print(f"Your choice :{Scissors}")

else:
  print("Please ,respect the rules game.")

# 'القيام بمجموعة شروط بالنسبة لاختيار 'الكومبيوتر

if computer=="Rock":
    print(f"Computer choice :{Rock}")

elif computer=="Paper":
    print(f"Computer choice :{Paper}")

elif computer=="Scissors":
    print(f"Computer choice :{Scissors}")


# 'القيام بمجموعة من الشروط لتحديد 'الفائز' و 'الخاسر


if person2=="Rock" and computer=="Scissors" or person2=="Paper" and computer=="Rock" or person2=="Scissors" and computer=="Paper":
    print(f"You win.\n'{person2}' beats '{computer}'.")
    pass
elif computer=="Rock" and person2=="Scissors" or computer=="Paper" and person2=="Rock" or computer=="Scissors" and person2=="Paper":
    print(f"You lost.\n'{computer}' beats '{person2}'.")
    pass
else:
     print("There is no win.\nrepeated the game.")


















































































































































































































































