#!/usr/bin/env python3

import re
import os
import sys
import search_plot as sp

if len(sys.argv) < 2 :
	print("\n\tAdd a file name when running the program")
	sys.exit(1)

file = sys.argv[1]

if len(sys.argv) == 2 :
	step = 10
else:
	val = sys.argv[2]
	while True :
		try:
			step = int(val)
			if step < 0 :
				val = input("\n\tError : Enter a positive value for the step : ")
				continue
			break
		except ValueError :
			val = input("\n\tTypeError : Enter an integer value for the step : ")

wavelength = [] # All wavelengths
intensity = [] # All intensities
window_key = [] # Key of the dictionary (window) containing the grouped wavelength values
window_intensity = [] # Values linked to each window

data = {} # Library that will contain the max, min, avg...
file = open(file, "r")

# Loop to ignore comments in the file
for line in file :
	if not re.match("^#|>", line): # Contracted if .... else
		res = re.match(r"(\S+)\s+(\S+)", line)
		if res:
			wavelength.append(float(res.group(1)))
			intensity.append(float(res.group(2)))
			# redondance
file.close()

# Data grouping into several windows
start = 0
for i in range(len(wavelength)) :

	if wavelength[i] - wavelength[start] > step :
		data[tuple(window_key)] = window_intensity.copy()
		window_key.clear()
		window_intensity.clear()
		start = i

	window_key.append(wavelength[i])
	window_intensity.append(intensity[i])
# premier tour vide à changer start à 1 , range 1?
# on prend la première valeur on mettant [0] au lieu de [i]
if len(window_key) > 0 :
	data[tuple(window_key)] = window_intensity.copy()

# Addition of requested statistics
for key, values in data.items() :
	data[key] = {} # Sub-dictionary
	data[key]["intensity"] = values
	data[key]["number_of_intensity_data"] = len(values)
	data[key]["minimum"] = min(values)
	data[key]["average"] = sum(values) / len(values)
	data[key]["maximum"] = max(values)

f = open("Processed_data.txt", 'w')
f.write("# Data sorted and indexed into windows with a step of ")
f.write(str(step))
f.write("\n# Column 1 : Wavelength (nm)\tColumn 2 : Intensity (counts)\n")
for key, values in data.items() :
	for i in range(len(key)) :
		f.write(str(key[i]))
		f.write("\t")
		f.write(str(data[key]["intensity"][i]))
		f.write("\n")
	f.write("\nNumber of intensity data : ")
	f.write(str(data[key]["number_of_intensity_data"]))
	f.write("\tMinimum value : ")
	f.write(str(data[key]["minimum"]))
	f.write("\tMaximum value : ")
	f.write(str(data[key]["maximum"]))
	f.write("\tAverage value : ")
	f.write(str(data[key]["average"]))
	f.write("\n\n")
f.close()
print("\n\nData separated into several windows with a step of ", step, "and saved in the file 'Processed_data.txt'")

sp.search(wavelength, intensity)

