# simple aes decryption brute forcer

import sys
import time
import pyAesCrypt

# helper function to safely load dictionary file lines
def load_dictionary(dict_path):
    try:
        with open(dict_path, 'rb') as f:
            lines = f.readlines()
    except OSError as e:
        print(f"Error: Could not read dictionary file '{dict_path}': {e}")
        sys.exit(1)
    # reject a dictionary with no entries before starting the run
    if not lines:
        print(f"Error: Dictionary file '{dict_path}' is empty")
        sys.exit(1)
    return lines

def main():
    if len(sys.argv) < 4:
        print("Usage: python pybrute.py <dictionary> <encrypted_file> <output_file>")
        sys.exit(1)

    dict_path = sys.argv[1]
    file_path = sys.argv[2]
    out_path = sys.argv[3]
    try:
        with open(file_path, 'rb') as f:
            if not f.read(1):
                print(f"Error: Encrypted file '{file_path}' is empty")
                sys.exit(1)
    except OSError as e:
        print(f"Error: Could not read encrypted file '{file_path}': {e}")
        sys.exit(1)
    buffer_size = 64 * 1024

    passwords = load_dictionary(dict_path)

    print("***brute forcing file...***")
    start_time = time.time()
    
    for n, password in enumerate(passwords):
        passf = password.rstrip(b'\r\n')
        try:
            password_str = passf.decode('utf-8', errors='ignore')
            pyAesCrypt.decryptFile(file_path, out_path, password_str, buffer_size)
            
            elapsed = time.time() - start_time
            print("  ***file decrypted***")
            print(f"password: {{{password_str}}}")
            print(f"time taken: {elapsed:.2f}s")
            
            if elapsed > 0:
                print(f"{n / elapsed:.2f} passwords per second")
            else:
                print("Completed instantly")
            return
        except ValueError:
            # pyAesCrypt raises ValueError on incorrect password
            continue
        except Exception as e:
            # catch other unexpected issues like missing files during decrypt
            print(f"Error during decryption: {e}")
            sys.exit(1)

    print("Password not found in dictionary.")
    sys.exit(1)

if __name__ == '__main__':
    main()