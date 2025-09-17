import PiConFuncs as pcf
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


class FileExplorer:
    def __init__(self):
        self.prev_pc_path = "C:"
        print(self.prev_pc_path)
        self.prev_pi_path = ""
        self.available_dirs = []
        self.pc_path = ""
        self.pi_path = ""

    def get_pi_dir(self):
            current_dir = self.prev_pi_path + '/' + dest_entry.get()
            available_dirs = MyPi.dir_list(current_dir)
            dest_label.config(text = self.prev_pi_path)
            self.available_dirs = available_dirs
            self.prev_pi_path = current_dir.rstrip('/')
            dest_entry.config(values=self.available_dirs)
            dest_label.config(text = f"Destination: {self.prev_pi_path}")
            self.pi_path = self.prev_pi_path
            dest_entry.set('')
            
    def get_pc_dir(self):
        current_dir = source_entry.get()
        path = self.prev_pc_path + current_dir + "\\"
        self.prev_pc_path = path
        availble_dirs = pcf.get_PC_dirs(self.prev_pc_path)
        source_entry.config(values = availble_dirs)
        self.pc_path = self.prev_pc_path.rstrip('\\')
        source_label.config(text = f"Source File(s): {self.prev_pc_path}")
        source_entry.set('')
        
    def pi_go_home(self):
        self.prev_pi_path = ""
        dest_label.config(text = "Destination:")
        dest_entry.set('')
    
    def pc_go_home(self):
        self.prev_pc_path = "C:"
        

MyPi = pcf.MyPi()
Explorer = FileExplorer()
available_ips = pcf.get_ips()

def ip_selected():
    print(str(ip_combo.get()))

def connect():
    if MyPi.attempt_connect(str(ip_combo.get()),str(password.get())):
        ip_combo.config(state = 'disabled')
        password.config(state='disabled')
        source_entry.config(state = 'normal')
        swap_button.config(state = 'normal')
        pi_home_button.config(state = 'normal')
        pc_home_button.config(state = 'normal')
        dest_entry.config(state = 'normal',values=Explorer.get_pi_dir)
        submit_button.pack(side = 'bottom', pady = 5)
        submit_button.config(command = build_command)

    else:
        messagebox.showerror('Error Connecting','Failed to Connect. Check password and IP')

def route_swap():

    if MyPi.swap:
        MyPi.swap = False
        swap_button.config(text = "To DEST \nFrom SOURCE")
    else:
        MyPi.swap = True
        swap_button.config(text = "To SOURCE \nFrom DEST")

def build_command():
    pc_path = Explorer.pc_path + source_entry.get() + "\\"
    pi_path = Explorer.pi_path + dest_entry.get() + "/"
    if entire_directory_button:
        arg = "-r "
    else:
        arg = ""
    if MyPi.swap:
        print("scp" + arg + MyPi.address + ":'" + pi_path + " '" + pc_path + "'")
    else:
        print("scp "+ arg + "'" + pc_path + "' " + MyPi.address + ":" + "'" + pi_path + "'")


main = tk.Tk()
main.title("Speedy SCP Widget")

min_width = 300
min_height = 430
main.minsize(min_width,min_height)
screen_width = main.winfo_screenwidth()
screen_height = main.winfo_screenheight()
main.maxsize(screen_width,screen_height)
main.geometry(f"{min_width}x{min_height}+{round(screen_width/2 - min_width/2)}+{round(screen_height/2 - min_height/2)}")

ip_combo = ttk.Combobox(main,width = 15, height = 8, values = available_ips, postcommand=pcf.get_ips)
password = tk.Entry(main, width = 18, show='*')

# scan_button = tk.Button(main, text = "SCAN NETWORK\n FOR IPs", width = 15, height = 2, command = pcf.get_ips)
submit_button = tk.Button(main,text = "SUBMIT", width = 15, height = 2, command=connect) 

ip_label = tk.Label(main,text = "Target IP Address/Device Name")
pw_label = tk.Label(main,text = "Enter Password")

ip_label.pack(side = 'top',pady = 5)
ip_combo.pack(side = 'top')

pw_label.pack(side = 'top',pady = 5)
password.pack(side = 'top')

# scan_button.pack(side = 'top', pady = 5)
submit_button.pack(side = 'top', pady = 5)


source_label = tk.Label(main,text = "Source File(s)")
source_entry = ttk.Combobox(main, width = 30,state='disabled',postcommand=Explorer.get_pc_dir)

pc_home_button = tk.Button(main,text = "PC Home", command = Explorer.pc_go_home, width = 8 , height = 1,state='disabled')
swap_button = tk.Button(main,text = "To DEST \nFrom SOURCE",command=route_swap,width=15,height = 2,state='disabled')

dest_label = tk.Label(main,text = "Destination")
dest_entry = ttk.Combobox(main, width = 30, height = 8, values = ['1','2','3'],postcommand=Explorer.get_pi_dir,state='disabled')

pi_home_button = tk.Button(main,text = "Pi Home",command = Explorer.pi_go_home, width = 8 , height = 1,state='disabled')


source_label.pack(side = 'top',pady = 5)
source_entry.pack(side = 'top',pady = 5)
pc_home_button.pack(side='top',pady = 5)

swap_button.pack(side = 'top',pady = 5)

dest_label.pack(side = 'top',pady = 5)
dest_entry.pack(side = 'top',pady = 5)
pi_home_button.pack(side = 'top',pady = 5)

entire_directory_button = tk.Checkbutton(main,text = "Entire Directory?",onvalue=True,offvalue=False)
entire_directory_button.pack(side = 'top',pady = 5)


main.mainloop()


