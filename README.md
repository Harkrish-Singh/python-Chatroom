# Python Chatroom

A multi-user chat application built in Python using TCP sockets, threading and a Tkinter window. One server passes messages between all connected clients.

## Features

- Several users can chat at the same time
- Simple desktop chat window
- Join and leave notices
- Works over a local network

## Requirements

- Python 3 with Tkinter (included in the standard Windows installer)
- No extra packages

## How to run

Replace `server.py` and `client.py` with your file names if they differ.

1. Start the server:

       python server.py 127.0.0.1

2. Open a new terminal and start a client:

       python client.py 127.0.0.1

3. Enter your name in the terminal. The chat window will open.

Repeat step 2 for each extra user.

To chat between two computers on the same network, start the server with `0.0.0.0`, and connect each client to the server computer's IP address.

The default port is `1060`. To change it, add `-p 5000` (or another port) to both commands.

## Exiting

- Client: type `quit` in the chat window and press Enter
- Server: type `q` in its terminal and press Enter

## Limitations

- Messages are **not encrypted**
- There is no login or password
- Only ASCII text is supported (no emoji or Hindi/Punjabi script)

## Planned improvements

- End-to-end encryption
- Unicode message support
