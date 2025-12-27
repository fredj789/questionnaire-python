"""
Programme Cuisson des oeufs
Vous aimez les oeufs a la coque , ou les oeufs durs ? Dans tous les cas le plus important c'est de respecter la cuisson. 
Pour cette programme , vous allez realiser un programme de type minuteur qui permettra d afficher en temp reel le temp restant de cuisson :
Votre programme proposera 3 options : 
-Oeufs a la coque : 3 minutes 
-oeufs mollets : 6 minutes 
-Oeufs durs : 9 minutes  
une fois l'option choisie, votre programme commencera a attendre la duree concernee. 
A chaque seconde , vous afficherez un "." sur une meme ligne (afin que l'on voit un effet de progression ). 
Et toutes les 10 secondes vous irez a la ligne suivante en affichant le temp restant 
Exemple  
Temps Restant :2:50 ......en minute et seconde 
Temps Restant : 2:40 ....
Quand mpe  est ecoule , vous afficherez "Cuisson terminee" et votre programme se terminera.
 """

print("Cuisson des oeufs")
print("1-Oeufs a la coque : 3 minutes ")
print("2-oeufs mollets : 6 minutes ")
print("3-Oeufs durs : 9 minutes   ")
choix= input("Votre choix :")
duree =0 
if choix =="1":
    duree = 3 * 60 
if choix =="2":
    duree = 6 * 60 
if choix =="3":
     duree = 9 * 60 
while True
