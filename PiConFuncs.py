import paramiko as pm
import subprocess
#import private

DEBUG = True
# could get more refined with exceptions for different cases and even consider trying to re-establish comms if they are lost

class MyPi:
    def __init__(self):
        self.client = pm.SSHClient()
        self.address = None
        self.password = None
        self.swap = False
        
    def attempt_connect(self,address, password):
        try:
            self.client.set_missing_host_key_policy(pm.AutoAddPolicy())
            self.client.connect(address,22,"pi",password,look_for_keys=True)
            self.address = address
            self.password = password

            if DEBUG == True:
                print("connected successfully")
            return(True)
        except:
            if DEBUG == True:
                print("login incorrect")
            return(False)
    
    def dir_list(self,current_dir=""):
        try:
            (stdin, stdout, stderr) =self.client.exec_command(f'cd {current_dir} \n ls')
            output = stdout.read().decode('utf-8')
            output = list(map(str.strip,output.split("\n")))
            return(output)
        except:
            try:
                (stdin, stdout, stderr) = self.client.exec_command('ls')
                output = stdout.read().decode('utf-8')
                output = list(map(str.strip,output.split("\n")))
                return(output)
            except:
                "ERROR"

    def swap_path(self):
        self.swap = True


def get_ips(): # gets a list of IP addresses available to current device 
    ip_list = None
    ip_list = subprocess.check_output("arp -a")
    ip_list = ip_list.decode("utf-8")
    ip_list = ip_list.splitlines()
    ip_addresses = []
    for x in ip_list:
        x = x.lstrip()
        x = x.split()
        try: # first few lines are not available 
            x = x[0]
            ip_addresses.append(x)
        except:
            'do nothing if data not present'
    ip_addresses.pop(0)
    ip_addresses.pop(0)
    # first 2 items are headers that are returned, rest are just IP addresses 
    return(ip_addresses)

def get_PC_dirs(startdir): # gets a list of IP addresses available to current device 
    try:
        dir_list = subprocess.check_output(f"cmd /r dir {startdir} /b")
        dir_list = dir_list.decode("utf-8")
        dir_list = dir_list.splitlines()
    except:
        dir_list = subprocess.check_output(f"cmd /r dir C:\ /b")
        dir_list = dir_list.decode("utf-8")
        dir_list = dir_list.splitlines()
    return(dir_list)
