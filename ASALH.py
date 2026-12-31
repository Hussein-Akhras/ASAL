import argparse
from ASAL import *

if __name__=="__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument('-a', '--address',type=str , required=True)
    parser.add_argument('-p', '--port' , type=int , required= True)
    parser.add_argument('-u', '--username' , type=str )
    parser.add_argument('-pw', '--password' , type=str)


    parser.add_argument('-s' , '--ssh' , action ="store_true")
    parser.add_argument('-w', '--http' , action ='store_true')

    args = parser.parse_args()

    try:
        if args.ssh:
            print("[-] Running SSH Honeypot...")
            
            if not args.username:
                username = None

            if not args.password:
                password = None

            honeypot(args.address, args.port ,args.username, args.password)

        elif args.http:
            print("[-] Running HTTP Honeypot...")
            pass
        else :
            print("[!] choose a honeypot type ")
            
    except:
        print("\n Exiting ASAL...\n")

