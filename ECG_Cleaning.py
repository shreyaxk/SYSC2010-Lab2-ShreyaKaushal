import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the ECG CSV file
df = pd.read_csv("Lab2_ecg.csv")

#Plot of Time vs lead_I 
plt.plot(df["t"], df["lead_I"])
plt.xlabel("Time")
plt.ylabel("Lead I")
plt.title("ECG Lead I vs Time")
plt.show()

#Subset plot of first 1000 data points in subset (15000-20000)
ecg = df.iloc[15000:16000] #Reads only 15000 to 16000
plt.plot(ecg["t"], ecg["lead_I"])
plt.xlabel("Time (s)")
plt.ylabel("Lead I")
plt.title("ECG Subset")
plt.show()

#Baseline DC removal 
t = df["t"]         
lead_I = df["lead_I"]     
mean_val = np.mean(lead_I) #mean set of a data, hint from lab
lead_Icentered = lead_I - mean_val

plt.plot(t,lead_Icentered)
plt.xlabel("Time (s)")
plt.ylabel("lead_I")
plt.title("ECG after Mean Removal")
plt.show()

#Signal smoothing
window_size = 50 #Change to 1 and 10000 for lab report 
smoothed = np.convolve(lead_I, np.ones(window_size)/window_size, mode='same')
plt.figure()
plt.plot(t, lead_I, label="Original", alpha=0.5)
plt.plot(t, smoothed, label="Smoothed", linewidth=2)
plt.legend()
plt.title("ECG Smoothed with Moving Average")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.show()

#500 points from smooth signal 
t = df["t"]         
lead_I = df["lead_I"]      
window_size = 5  
smoothed = np.convolve(lead_I, np.ones(window_size)/window_size, mode='same')

start = 1500
end = start + 500

plt.figure()

plt.plot(t[start:end], lead_I[start:end], label="Original")
plt.plot(t[start:end], smoothed[start:end], label="Smoothed", linewidth=2)

plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("1500 + 500 Points ECG")
plt.legend()
plt.show()
