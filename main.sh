#!/bin/bash

read -p "Entrez le nom du fichier de données .txt: " fichier
read -p "Entrez la valeur du pas entre toutes ses valeurs : " pas
if [ -e "$fichier" ] && [ -f  "$fichier" ]
then
	if [ ! -s "$fichier" ]
	then 
		echo "Erreur : Fichier $fichier illisible"
	fi
	
	if [ -s "$fichier" ]
	then
		python3 intensité.py $fichier $pas
	else
		echo "Erreur : Fichier $fichier vide"
	fi
else
	echo "Erreur: Fichier $fichier introuvable"
fi
