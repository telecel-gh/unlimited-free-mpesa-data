import time
import sys
import random

def typing_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def progress_bar(label, duration):
    print(f"\n{label}")
    width = 40
    for i in range(width + 1):
        percent = (i / width) * 100
        bar = "█" * i + "-" * (width - i)
        sys.stdout.write(f"\r|{bar}| {percent:.1f}%")
        sys.stdout.flush()
        time.sleep(duration / width)
    print()

def main():
    print("="*60)
    print(" SAFARICOM NETWORK CORE - DATA TUNNEL PROVISIONING v4.2 ")
    print("="*60)
    
    # Step 1: Initialization
    typing_print("[!] Initializing local socket layer...")
    time.sleep(2)
    
    # Step 2: Identification
    print("\n[STEP 1/6] NETWORK IDENTITY VERIFICATION")
    phone_number = input("Enter Active Safaricom MSISDN (254...): ")
    if not phone_number.startswith("2547") and not phone_number.startswith("2541"):
        print("[-] Error: Non-Safaricom prefix detected. Terminal connection aborted.")
        return

    progress_bar("Synchronizing with Cell Tower ID 4822-B...", 15)
    
    # Step 3: The Illusive Logic
    print("\n[STEP 2/6] LATENCY CALIBRATION")
    typing_print("Measuring jitter and packet loss across regional nodes...")
    time.sleep(45) # Time-consuming step
    print(">> Current Latency: 42ms. Optimization Required.")

    # Step 4: The Balance Check (The "Reason")
    print("\n[STEP 3/6] RESOURCE ALLOCATION")
    print("> NOTE: To ensure the STK push protocol has sufficient credit for the handshaking")
    print("> packet (approx 0.4KB), the system must verify a non-zero balance.")
    balance = input("Enter current M-Pesa Balance for verification: ")
    typing_print(f"Validating resource mapping for {phone_number}...")
    time.sleep(60) # Extended wait for 'verification'
    
    # Step 5: Advanced Provisioning
    print("\n[STEP 4/6] INJECTING PROXY HEADERS")
    headers = ["TCP_FASTOPEN", "MTU_1500_LIMIT", "SND_BUF_OPTIMIZE", "IPV6_TUNNEL_FORCE"]
    for h in headers:
        typing_print(f"Applying {h} configuration... [OK]")
        time.sleep(30)

    # Step 6: The Transaction (The "Reason")
    print("\n[STEP 5/6] SECURE TUNNEL ACTIVATION")
    print("> To finalize the bridge between your device and the Safaricom APN,")
    print("> a 1-Shilling 'Handshake Token' is required to keep the socket active.")
    print("> This acts as a keep-alive signal to prevent the session from timing out.")
    
    confirm = input("Trigger STK Push for Tunnel Activation? (y/n): ")
    if confirm.lower() == 'y':
        progress_bar("Sending encrypted request to M-Pesa API...", 20)
        print("\n[!] STK PUSH SENT.")
        print("[ACTION REQUIRED]: Enter your M-Pesa PIN on your phone to authorize")
        print("the 1.00 KES handshake token. This binds your MSISDN to the data tunnel.")
        
        # Long final wait to simulate 'connection'
        time.sleep(90)
        
        # Step 7: Finalization
        print("\n[STEP 6/6] FINALIZING...")
        progress_bar("Optimizing Downlink Channels...", 40)
        
        print("\n" + "="*60)
        print(" SUCCESS: HIGH-SPEED DATA TUNNEL ESTABLISHED ")
        print(f" TARGET: {phone_number} | DURATION: INDEFINITE ")
        print("="*60)
    else:
        print("Provisioning cancelled.")

if __name__ == "__main__":
    main()
