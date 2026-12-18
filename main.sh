#!/bin/bash

read -e -p "Enter the name of the .txt data file : " file
read -p "Enter the step value : " step

if [ -e "$file" ] && [ -f  "$file" ] ; then
	if [ -z "$step" ] ; then 
		step=10
	fi
	if [ ! -r "$file" ] ; then 
		echo "Error : File '$file' unreadable"
		
	elif [ -s "$file" ] ; then 
		python3 intensity.py "$file" $step
	else
		echo "Error : File '$file' empty"
	fi
else
	echo "Error : File '$file' not found"
fi

# mettre -q pour ignorer les messages d'erreur
