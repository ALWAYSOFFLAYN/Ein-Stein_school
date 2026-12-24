# Hack The Box · Tier 0

## 01 · [Meow](https://app.hackthebox.com/machines/Meow)

**Linux · Telnet**

A remote terminal lets a user type commands on another computer. Meow explores how a Telnet login controls access to a Linux session.

### How to approach it

Use the guided questions to separate two ideas. Can someone reach the login screen, and what proof of identity is required before a session opens? Explain how to protect that boundary.

## 02 · [Fawn](https://app.hackthebox.com/machines/Fawn)

**Linux · FTP**

FTP is a service for transferring files. Fawn explores the difference between public downloads and files reserved for signed-in users.

### How to approach it

Decide what a guest should be allowed to read. Compare that rule with the file permissions described in the lab. Explain which permission would keep private material out of public downloads.

## 03 · [Dancing](https://app.hackthebox.com/machines/Dancing)

**Windows · SMB**

SMB lets people share folders over a network. This Windows machine explores which files a user can actually read in a shared folder.

### How to approach it

Think of three separate permissions. Can a user see a share, open the folder and read a file in it? Use the lab questions to identify which permission is too broad.

## 04 · [Redeemer](https://app.hackthebox.com/machines/Redeemer)

**Linux · Redis**

Redis stores information as keys and values. Redeemer explores who is allowed to read the data kept by a service on Linux.

### How to approach it

Picture a dictionary. A key names an entry and the value is its content. Use the guided tasks to explain which client should be allowed to read that content and which access check is missing.
