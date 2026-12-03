# importing required module
import customtkinter as tk
from playsound3 import playsound

def playaudio(file_name):
    playsound(file_name)

root = tk.CTk()
root.title('Plug-in #2')  #giving the title for our window
root.geometry('600x400')
root.columnconfigure((0, 1, 2), weight=1)
root.colormapwindows

button1 = tk.CTkButton(root, fg_color="green", text='cute', command=lambda : playaudio("SoftGas.wav"))
button1.grid(column=0, row=0, sticky='ew', padx=10, pady=10)

button2 = tk.CTkButton(root, fg_color="orange", text='respectable', command=lambda : playaudio("MediumGas.wav"))
button2.grid(column=1, row=0, sticky='ew', padx=(0, 10), pady=10)

button3 = tk.CTkButton(root, fg_color="red", text='cooking', command=lambda : playaudio("HardGas.wav"))
button3.grid(column=2, row=0, sticky='ew', padx=(0, 10), pady=10)

button4 = tk.CTkButton(root, fg_color="brown", text='The Hammer.', command=lambda : playaudio("TheHammer.wav"))
button4.grid(column=0, row=1, sticky='ew', padx=10, columnspan=3)

root.mainloop()

