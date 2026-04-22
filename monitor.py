import psutil
import time

def check_system():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    
    print(f"--- Sunucu Durumu ---")
    print(f"CPU Kullanımı: {cpu}%")
    print(f"RAM Kullanımı: {memory}%")
    print(f"Disk Kullanımı: {disk}%")
    
    if disk > 90:
        print("UYARI: Disk kullanımı kritik seviyede!")

if __name__ == "__main__":
    check_system()
