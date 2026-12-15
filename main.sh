#!/bin/bash

#!/bin/bash

read -p "Enter the name of the .txt data file : " file
read -p "Enter the step value : " step
if [ -e "$file" ] && [ -f  "$file" ]
then
	if [ ! -r "$file" ]
	then 
		echo "Error : File '$file' unreadable"
		exit
	fi
	
	if [ -s "$file" ]
	then
		python3 intensity.py $file $step
	else
		echo "Error : File '$file' empty"
	fi
else
	echo "Error : File '$file' not found"
fi
