#Les fonctions : Projet Questionnaire 
#Question : Quelle est la capitale de la france  ?
# (a) Marseille  
# (b) Nice  
# (c) Paris 
# (d) Nantes 
# votre reponse : 
# Bonne reponse \ Mauvaise reponse  
#.........
#Question : Quelle est la capitale de l'italie ? 
#.....
#Leprogramme contient de 4 Questions  
def question_1 ():
    print("Question:Quelle est la capitale de la France ?") 
    print("(a) Marseille")
    print("(b) Nice")
    print("(c) Paris")
    print("(d) Nantes")
    print()
    reponse = input("votre reponse :")
    if reponse== "c" :
        print ("Bonne Reponse ")
    else: 
        print("mauvaise Reponse")
def question_2():
    print("Question:Quelle est la capitale de italie")
    print("(a) Rome")
    print("(b) Venise")
    print("(c) Pise ")
    print("(d) Florence")
    print()
    reponse = input("votre reponse :")
    if reponse== "a" :
        print ("Bonne Reponse ")
    else: 
        print("mauvaise Reponse")
question_1()
question_2()

