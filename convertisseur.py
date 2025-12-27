"""
1-demander a l"utilisateur si il souhaite convertir de 'pouces vers cm ' ou 'cm vers pouces'
2-Demander a l'utilisateur de rentrer la valeur a convertir (eb reprecisant l'unite)
3-Afficher la valeur convertie (et l'Unite ;cm ou pouces )
-Fin de programme 

Return :
 True : L'Utulisateur  ne veut plus convertir 
"""
#conversion Unit1 vers Unit2 
def effectuer_conversion(unit1:str , unit2:str , facteur:float):
    valeur_str= input(f"Conversion {unit1} ->{unit2}.Donnez la valeur en {unit1} (ou 'q' pour quitter ): ")
    if valeur_str =="q":
        return True
    try:
        valeur_float = float(valeur_str)
    except ValueError:
        print("ERREUR : Vous devez rentrer une valeur numerique ")
        print("Utilisez le point et nom la virgule pour les decimales")
        return effectuer_conversion(unit1 , unit2 , facteur)
    valeur_convertie = round(valeur_float *facteur ,2)
    print (f"Resultat de la conversion :{valeur_float} {unit1} = {valeur_convertie} {unit2}")
    return False

while True:
    print("Ce programme vous permet d'effectuer des conversion d'unites ")
    print("1-Pouces vers cm")
    print("2-cm vers pouces")
    choice = input("Votre choix (1 ou 2)")
    if choice =="1" or choice =="2":
        break
    print("ERREUR : Vous devez choisir 1 ou 2 \n")
while True:
    if choice == "1": 
       if effectuer_conversion("pouces" , "cm " , 2.54) :
           break
    if choice == "2": 
         if effectuer_conversion("cm" , "pouces " , 0.394) :
             break