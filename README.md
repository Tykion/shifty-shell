# shifty-shell

## Overview

This is a polymorphic reverse shell that self-modifies itself after each session.

## Prerequisites

* Windows or Linux
* Python version 3.13+
* Public IPV4 (If not ran on the same local network)

## Features

* Polymorphic code
* Communication secured with AES-256-CBC
* Secure Diffie Hellman initial key exchange

## Installation

1. Clone the repository
```bash
git clone https://gitea.kood.tech/andreskozelkov/shifty-shell.git

cd shifty-shell/revshell
```

2. Create and run a virtual environment
```bash
python -m venv .venv

source .venv/bin/activate
```

3. Install dependencies into the virtual environment
```bash
pip install -r requirements.txt
```

4. Find out your local ip for testing on linux
```bash
ifconfig
```
or Windows
```bash
ipconfig
```

5. Input your local ip into revshell/helper/ip-obfuscation.py and run it to get your ip

![Alt text](mdpictures/python-screenshot.png "helper")

```bash
cd helper
python ip-obfuscation.py
cd ..
```

6. Put the output inside client.py, line 92

![Alt text](mdpictures/python-screenshot2.png "helper")

7. Now the reverse shell is 'loaded'

## Usage

### Client

From ../shifty-shell/revshell activate virtual environment
```bash
source .venv/bin/activate
python client.py
```

or install the requirements globally on victim machine

```bash
pip install -r requirements.txt
python client.py
```

Note: you can run client.py without the server to modify the code before usage.

### Server

Run the server.py from another terminal using virtual environment

From ../shifty-shell/revshell activate virtual environment
```bash
source .venv/bin/activate
python server.py
```
The server will wait for the connection from the client. When the victim runs the client.py the server will print out the "Connection established..." message and begin the key exchange so both can communicate securely. Note: The key exchnage may take a couple of seconds because of complex computations.

When you see a "Key ready" message you can start sending commands, for example "ls". You will see a current working directory of the victim machine.

When you're finished, sever the connection with:
```bash
quit
```

After each session the client.py will modify it's source code.

## Analysis

### Static/virustotal

Unmodified client.py:

![Alt text](mdpictures/virustotal-before.png "helper")

After running client.py some times

![Alt text](mdpictures/virustotal-after.png "helper")

### Wireshark screenshots/Network

Before encryption with barebones reverse shell, we can clearly see that we send data "ls" and client sends us back the contents of the directory.

![Alt text](mdpictures/Unencrypted-communication.png "helper")

With encrypted communication all we see are public dh parameters for the key exchange and after that encrypted request and response.

![Alt text](mdpictures/Key-exchange.png "helper")

Same "ls" and response on encrypted reverse shell

![Alt text](mdpictures/Encrypted-communication.png "helper")

### Resource usage

Resource usage spiked during initial key exchange and python process stayed at the top for a brief moment, but when executing commands stayed normal.

![Alt text](mdpictures/exchange-spike.png "helper")

Htop showed no notable spikes or anything suspicious during command execution.

![Alt text](mdpictures/htop.png "helper")

## Legal / Ethical Use

This repository is provided for educational and research purposes only.
Use of this code on systems without explicit authorization may be illegal.
The author is not responsible for misuse of the materials contained in this repository.

