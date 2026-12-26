import threading
import socket
import argparse
import os
import sys
import tkinter as tk



class Send(threading.Thread):

    #listen for user input from command line

    #sock the connected sock object
    #name (str) : the user name provided by the user

    def __init__(self , sock , name):
        super().__init__()
        self.sock = sock
        self.name = name

    def run(self):
        #listen for user input from command line
        #typing "quit" will close the connection and exit the program

        while True:
            print('{}: '.format(self.name) , end = '')
            sys.stdout.flush()
            message = sys.stdin.readline()[:-1]


            # if we wright quit then close the connection and exit the program
            if message == 'quit':
                self.sock.sendall("Server: {} has left the chat".format(self.name).encode('ascii'))
                break


            #send message to the server for broadcasting to other client


            else:
                self.sock.sendall("{}: {}".format(self.name , message).encode('ascii'))

        print("\nQuitting...")
        self.sock.close()
        os._exit(0)

class Receive(threading.Thread):
    #listen for messages from the server 
    def __init__(self , sock , name):
        super().__init__()
        self.sock = sock
        self.name = name
        self.messages = None

    def run(self):
        while True:
            message = self.sock.recv(1024).decode('ascii')
            if message:
                if self.messages:
                    self.messages.insert(tk.END , message)
                    print('\r{}\n{}: '.format(message , self.name) , end = '')
                else:
                    print('\r{}\n{}: '.format(message , self.name) , end = '')

            else:
                print('\n No. we have lost connection to the server')
                print("\nQuitting...")
                self.sock.close()
                os._exit(0)

class Client:
    # Management of client-server connection and integration of Gui
    def __init__(self , host , port):
        self.host = host
        self.port = port
        self.sock = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
        self.name = None
        self.messages = None


    def start(self):
        print("Trying to connect {}:{}...".format(self.host , self.port))

        self.sock.connect((self.host , self.port))

        print("Connected to {}:{}".format(self.host , self.port))

        print()

        self.name = input("Enter your name: ")
        print()

        print('Welcome, {}! Getting ready to send and receive messages...'.format(self.name))

        #create send and receive threads

        send = Send(self.sock , self.name)

        receive = Receive(self.sock , self.name)

        # start send and receive threads
        send.start()
        receive.start()

        self.sock.sendall('Server: {} has joined the chat. say hello!'.format(self.name).encode('ascii'))
        print('\rReady ! Leave the chatroom anytime by typing "quit" and pressing enter\n{}: '.format(self.name) , end = '')

        return receive  

    def send(self , textInput):
        # send text input data from the gui
        message = textInput.get()
        textInput.delete(0 , tk.END)
        self.messages.insert(tk.END , '{}: {}'.format(self.name , message))

        #type quit to leave the chatroom
        if message == 'quit':
            self.sock.sendall("Server: {} has left the chat".format(self.name).encode('ascii'))
            print("\nQuitting...")
            self.sock.close()
            os._exit(0)


        # send message to the server for broadcasting to other clients
        else:
            self.sock.sendall("{}: {}".format(self.name , message).encode('ascii'))

def main(host , port):
    #initialize and run our gui app

    client = Client(host , port)
    receive = client.start()

    window = tk.Tk()
    window.title("GUI Chat Application")

    fromMessage = tk.Frame(master=window)
    scrollbar = tk.Scrollbar(master=fromMessage)
    messages = tk.Listbox(master=fromMessage, yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y,expand=False)
    messages.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    client.messages = messages
    receive.messages = messages

    fromMessage.grid(row=0, column=0, columnspan=2, sticky="nsew")
    fromEntry = tk.Frame(master=window)
    textInput = tk.Entry(master=fromEntry)

    textInput.pack(fill=tk.BOTH, expand=True)
    textInput.bind("<Return>", lambda x : client.send(textInput))
    textInput.insert(0 , "Type.")

    btnSend = tk.Button(
        master=window,
        text="Send",
        command=lambda : client.send(textInput)

    )

    fromEntry.grid(row=1, column=0, padx= 10, sticky="ew")
    btnSend.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

    window.rowconfigure(0, minsize=500, weight=1)
    window.rowconfigure(1, minsize=50, weight=0)
    window.columnconfigure(0, minsize=500, weight=1)
    window.columnconfigure(1, minsize=200, weight=0)

    window.mainloop()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Chatroom Server")
    parser.add_argument("host" , help="interface the server listens at")
    parser.add_argument("-p" , metavar="PORT" , type=int , default=1060 , help="TCP port (default 1060)")
    args = parser.parse_args()

    main(args.host , args.p)



               


