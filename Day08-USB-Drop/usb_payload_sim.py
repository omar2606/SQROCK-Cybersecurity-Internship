import platform     #tell the OS information    
import os           #provide information about the OS
import datetime     #tell the time simulation started
import socket       #get the hostname


#Simulates a USB payload collecting system information
def usb_payload_sim(output_file="usb_payload_output.txt"):
    # Get system information
    info={
        "timestamp": str(datetime.datetime.now()),
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "version": platform.release(),
        "user": os.getenv("USERNAME") or os.getenv("USER"),
        "cwd": os.getcwd()
    }

    with open(output_file, "w") as f:
        for key, value in info.items():
            f.write(f"{key}: {value}\n")

    print(f"System information collected and saved to {output_file}")

usb_payload_sim()   