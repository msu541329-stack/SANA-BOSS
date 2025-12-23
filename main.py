import os
import time
import sys
import random

# রং (Colors) এর কোড
RED = "\033[1;31m"
BLUE = "\033[1;34m"
YELLOW = "\033[1;33m"
GREEN = "\033[1;32m"
WHITE = "\033[0m"
BOLD = "\033[1m"

def clear_screen():
    os.system('clear')

def banner():
    clear_screen()
    # বড় করে লাল কালারের SANA লেখা (ASCII Art)
    print(f"{RED}{BOLD}")
    print("  ____    _    _   _    _    ")
    print(" / ___|  / \\  | \\ | |  / \\   ")
    print(" \\___ \\ / _ \\ |  \\| | / _ \\  ")
    print("  ___) / ___ \\| |\\  |/ ___ \\ ")
    print(" |____/_/   \\_\\_| \\_/_/   \\_\\")
    print(f"{WHITE}")
    
    # দুই লাইন নিচে
    print("\n")
    print("work only rooted device")
    print("\n\n") # দুই তিন লাইন গ্যাপ

def loading_animation(package_name):
    clear_screen()
    
    # এনিমেশনের জন্য কিছু ফেক টেক্সট
    log_texts = [
        "Connecting to server...",
        "Bypassing firewall...",
        "Root access granted...",
        "Finding user ID...",
        "Injecting packet...",
        "Sending request...",
        "Verifying token...",
        "Updating database...",
        "Success..."
    ]
    
    # ১ মিনিট (৬০ সেকেন্ড) বা আপনার ইচ্ছামতো সময় সেট করুন
    # দ্রুত গতির জন্য sleep টাইম কম দেওয়া হয়েছে
    end_time = time.time() + 60  # এখানে 60 মানে ৬০ সেকেন্ড চলবে
    
    try:
        while time.time() < end_time:
            text = random.choice(log_texts)
            # র‍্যান্ডম কোড জেনারেট করে দ্রুত উপরে ওঠার ইফেক্ট
            code = random.randint(10000, 99999)
            print(f"{GREEN}[+] {text} {code} -> {package_name}")
            time.sleep(0.02) # টেক্সট দ্রুত ওঠার গতি
            
    except KeyboardInterrupt:
        pass

def main():
    banner()
    
    # ইউজারনেম ইনপুট
    username = input(f"your tik Tok username: {WHITE}")
    
    # অপশনগুলো শো করা (নীল কালার)
    print("\n")
    options = [
        "real 5000 views sent",
        "10000 real views sent",
        "send a real 500 followers",
        "send real 1000 followers",
        "send real 1000 like",
        "send real 5000 like"
    ]
    
    for i, opt in enumerate(options, 1):
        print(f"{BLUE}{i} {opt}{WHITE}")
    
    print("\n\n")
    
    # হলুদ বর্ডার সহ বক্স
    print(f"{YELLOW}{BOLD}╔═══════════════════════╗")
    print(f"║   choose any option   ║")
    print(f"╚═══════════════════════╝{WHITE}")
    
    try:
        choice = int(input(f"\n{YELLOW}>> {WHITE}"))
        
        if 1 <= choice <= 6:
            selected_package = options[choice-1]
            
            # এনিমেশন শুরু (সব উধাও হয়ে যাবে এবং লেখা উঠবে)
            loading_animation(selected_package)
            
            # সাকসেস মেসেজ
            print("\n\n")
            print(f"{GREEN}{BOLD}{selected_package} your account successfully{WHITE}")
            print("\n")
        else:
            print(f"{RED}Invalid Option Selected!{WHITE}")
            
    except ValueError:
        print(f"{RED}Please enter a number!{WHITE}")

if __name__ == "__main__": main()