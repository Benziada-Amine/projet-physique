#!/bin/bash

read -p "Entrer le nom d'un fichier .txt: " fichier
read -p "Entrer la valeur du pas: " pas
if [ -e "$fichier" ] && [ -f  "$fichier" ]
then 
	if [ -s "$fichier" ]
	then
		python3 intensité.py $fichier $pas
	else
		echo "Le fichier est vide"
	fi
else
	echo "Fichier introuvable"
fi
