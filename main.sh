#!/bin/bash

read -p "Enter the name of the .txt data file : " file
read -p "Enter the step value between all its values : " step

if [ -e "$file" ] && [ -f  "$file" ] ; then
	if [ -z "$step" ] || (( step <= 10 )) ; then 
		step=10
	fi
	if [ ! -r "$file" ] ; then 
		echo "Error : File $file unreadable"
		
	elif [ -s "$file" ] ; then 
		python3 intensity.py "$file" "$step"
	else
		echo "Error : File $file empty"
	fi
else
	echo "Error : File $file not found"
fi

