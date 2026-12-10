import re
import os
import sys
import recherche_plot as rp

if len(sys.argv) < 2:
	print ("\n\tAjoutez un nom de fichier à l'exécution du programme")
	sys.exit(1)

fichier = sys.argv[1]

if len(sys.argv) == 2:
	pas = 10
else:
	while True:
		try :
			pas = int(sys.argv[2])
			break

		except ValueError:
			pas = int(input("\n\tErreur de typage !! Entrez une valeur entière pour le pas: "))
		sys.argv[2] = pas
while pas < 0:
	pas = int(input("\n\tErreur !! Entrer une valeur positive pour le pas: "))

longueur_onde = [] #Contient ttes les longueurs d'onde
intensité = [] #Toute les intensités
cle_fenetre = [] #cle du dictionnaire (fenêtre) contenant les valeurs de longueurs d'onde partitionnées
intensité_fenetre = [] #Valeurs associées à chaque fenêtre

données = {} #bibliothèque qui contiendra les intensités max,min,moy,...
fichier = open(fichier,"r")

#Boucle pour ignorer les commentaires dans le fichier
for ligne in fichier:
	if not re.match("^#|>",ligne): # if .... else contracté
		res = re.match(r"([^ ]+)\s+([^ ]+)",ligne)
		longueur_onde.append(float(res.group(1)))
		intensité.append(float(res.group(2)))
fichier.close()

#Partitionnement des données en plusieurs fenêtres
debut = 0
for i in range(len(longueur_onde)):

	if longueur_onde[i]-longueur_onde[debut] > pas:
		données[tuple(cle_fenetre)] = intensité_fenetre.copy()
		cle_fenetre.clear()
		intensité_fenetre.clear()
		debut = i

	cle_fenetre.append(longueur_onde[i])
	intensité_fenetre.append(intensité[i])

if len(cle_fenetre) > 0:
	données[tuple(cle_fenetre)] = intensité_fenetre.copy()

# Ajout des statistiques demandées
for clef, valeurs in données.items():
	données[clef] = {} #Sous dictionnaire
	données[clef]["intensités"] = valeurs
	données[clef]["nombre_données_intensités"] = len(valeurs)
	données[clef]["minimum"] = min(valeurs)
	données[clef]["moyenne"] = sum(valeurs)/len(valeurs)
	données[clef]["maximum"] = max(valeurs)

f = open("Données_traitées.txt",'w')
f.write("#Données triées et indexées en fenêtres de pas de ")
f.write(str(pas))
f.write("\n#Colonne 1: longueur d'onde (nm)\tColonne 2: Intensité (coups)\n")
for clef, valeurs in données.items():
	for i in range(len(clef)):
		f.write(str(clef[i]))
		f.write("\t")
		f.write(str(données[clef]["intensités"][i]))
		f.write("\n")
	f.write("\nNombre de données d'intensités: ")
	f.write(str(données[clef]["nombre_données_intensités"]))
	f.write("\tValeur minimale: ")
	f.write(str(données[clef]["minimum"]))
	f.write("\tValeur maximale: ")
	f.write(str(données[clef]["maximum"]))
	f.write("\tValeur moyenne: ")
	f.write(str(données[clef]["moyenne"]))
	f.write("\n\n")
f.close()
print("\n\nDonnées séparées en plusieurs fenêtres de pas de ",pas,"et enregistrées dans le fichier 'Données_traitées.txt'")

rp.recherche(longueur_onde,intensité)
