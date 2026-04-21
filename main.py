from pyscript import display, document

# importing matplotlib and numpy attributes
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import numpy as np
import matplotlib.pyplot as plt

# prelimenary codes
plt.figure()
plt.plot([0,1], [0,1])
plt.close()

# list for days and absent
dayss = []
absent = []

# def for button
def adding_absences(e):

# to get values from inputs
    day_input = document.getElementById("days").value
# converting to integer
    absent_input = int(document.getElementById("absences").value)

# adding to given value
    dayss.append(day_input)
    absent.append(absent_input)

# converting number of absences to an array
    conv_absences = np.array(absent)

# plotting input values
    plt.clf()
    plt.plot(dayss, conv_absences)
    plt.title("Attendance Tracker") 
    plt.ylabel("Number of Absences")
    plt.xlabel("Days of the Week")
    plt.show()