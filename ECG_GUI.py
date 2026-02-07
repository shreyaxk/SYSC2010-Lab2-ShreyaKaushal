import matplotlib.pyplot as plt
import pandas as pd
import tkinter as tk
import numpy as num 

class MyGui:

    def __init__(self):
        self.window = tk.Tk()
        self.window.title("SYSC2010 - CSV plotter")
        self.window.geometry("500x400")
        
        #Adding a CSV name prompt in the GUI
        tk.Label(self.window, text="CSV File Name", font=('Arial', 12)).pack(pady=5)
        self.file_textbox = tk.Text(self.window, height=1, font=('Arial', 12))
        self.file_textbox.pack(padx=20)

        #Adding a X-Column name prompt in the GUI
        tk.Label(self.window, text="X-axis Column Name", font=('Arial', 12)).pack(pady=5)
        self.x_textbox = tk.Text(self.window, height=1, font=('Arial', 12))
        self.x_textbox.pack(padx=20)

        #Adding a Y-Column name prompt in the GUI
        tk.Label(self.window, text="Y-axis Column Name", font=('Arial', 12)).pack(pady=5)
        self.y_textbox = tk.Text(self.window, height=1, font=('Arial', 12))
        self.y_textbox.pack(padx=20)

        # Load and Plot Button
        self.button = tk.Button(self.window, text="Load & Plot", command=self.load_and_plot)
        self.button.pack(pady=20)

    def load_and_plot(self):
        file_path = self.file_textbox.get('1.0', tk.END).strip()
        x_col = self.x_textbox.get('1.0', tk.END).strip()
        y_col = self.y_textbox.get('1.0', tk.END).strip()

        data = pd.read_csv(file_path)
        plt.figure(figsize=(8,4))
        plt.plot(data[x_col], data[y_col])
        plt.xlabel(x_col)
        plt.ylabel(y_col)
        plt.title("ECG Data Plot")
        plt.show()

if __name__ == "__main__":
    gui = MyGui()
    gui.window.mainloop()
