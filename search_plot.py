#!/usr/bin/env python3

import matplotlib.pyplot as plt
import os
import re
import sys

def search(wavelength,intensity):

	print("\n********** Plot of intensities as a function of wavelengths ************\n")
	print(f"Wavelength is included in the interval [{wavelength[0]}, {wavelength[-1]}]\n")
	while True:
		try :
			lower_bound = float(input("\nEnter the lower bound of a wavelength interval: "))
			upper_bound = float(input("\nEnter the upper bound of the interval: "))
			while (lower_bound < 0 or upper_bound < 0):
				print("\n\tWavelengths are positive numbers\n")
				lower_bound = float(input("\nEnter the lower bound of a wavelength interval: "))
				upper_bound = float(input("\nEnter the upper bound of the interval: "))
			break

		except ValueError:
			print("Error : Please enter positive numbers \n")
	
	if lower_bound > upper_bound:
		a = upper_bound
		upper_bound = lower_bound
		lower_bound = a
	if lower_bound < min(wavelength) or upper_bound > max(wavelength):
		print("\n\tError : Value not taken into account")
		exit(1)
	
	# Display of the interval entered by the user
	plt.figure(1)
	plt.xlim(lower_bound,upper_bound)
	plt.plot(wavelength, intensity, 'r', linestyle='none', marker='.', markersize=2)
	plt.xlabel(r'$\lambda \mathrm{(nm)}$')
	plt.ylabel("Intensity (counts)")
	plt.title('')
	
	# Display of the analyzed interval entered by the user
	plt.figure(2)
	plt.xlim(lower_bound,upper_bound)
	plt.scatter(wavelength, intensity, c=intensity, s=5, marker='.')
	plt.colorbar(label="Intensity (counts)", location='left', pad=0.02)
	plt.xlabel(r'$\lambda \mathrm{(nm)}$')
	plt.yticks([])
	plt.title('')
	
	# Display intensities as rays
	plt.figure(3)
	plt.xlim(lower_bound,upper_bound)
	plt.pcolormesh(wavelength, [1, 0], [intensity, intensity])
	plt.colorbar(label="Intensity (counts)", location='left', pad=0.02)
	plt.xlabel(r'$\lambda \mathrm{(nm)}$')
	plt.yticks([])
	plt.show()
