#!/bin/python3

import matplotlib.pyplot as plt
import os
import re
import sys

def recherche(longueur_onde,intensité):

	print("\n********** Tracé des intensités en fonctions des longueurs d'onde ************\n")

	while True:
		try :
			borne_inf = float(input("\nEntrer la borne inférieure d'un intervalle de longueur d'onde: "))
			borne_sup = float(input("\nEntrer la borne supérieure de l'intervalle: "))
			while (borne_inf < 0 or borne_sup < 0):
				print("\n\tLes longueurs d'onde sont des nombres positifs\n")
				borne_inf = float(input("\nEntrer la borne inférieure d'un intervalle de longueur d'onde: "))
				borne_sup = float(input("\nEntrer la borne supérieure de l'intervalle: "))
			break

		except ValueError:
			print("Erreur !! Veuillez entrer  des nombres positifs \n")
	
	if borne_inf > borne_sup:
		a = borne_sup
		borne_sup = borne_inf
		borne_inf = a
	if borne_inf < min(longueur_onde) or borne_sup > max(longueur_onde):
		print("\n\tValeur non prise en compte")
		exit(1)
	plt.plot(longueur_onde,intensité,'r')
	plt.xlim(borne_inf,borne_sup)
	plt.xlabel(r'$\lambda \mathrm{(nm)}$')
	plt.ylabel("intensités(coups)")
	plt.title("Courbe des intensités en fonction des longueurs d'onde")
	plt.legend()
	plt.show()
	print("Affichons ce spectre autrement... en vrai (avec les couleurs)")
	
