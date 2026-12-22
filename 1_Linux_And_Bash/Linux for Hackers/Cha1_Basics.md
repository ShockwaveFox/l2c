#### Starting with the Basics
- Binaries - are files that can be executed
    - usually located in /usr/bin directories
- Case sensitivty - Linux is case sensitive - E.G. /Desktop and /desktop are 2 different things
- Directory - a folder that contains files (dir for short)
- Home - every user will have their own /home dir that their files will be saved in
- Distro - there are lots of different distros or versions of Linux - Ubuntu, Fedora, CachyOS etc
- root - this is the master account that has access to everything and everywhere on the system
- Script - a file that contains lines of code to be run - can be used in bash, python or other languages to do things on the system
- Shell - an interactive interpreter screen to input commands, most common is bash
- Terminal - a command line interface
- File system - Linux uses a logical file system - a tree based system
    - / or root folder - the top of the file system and home dir of the root user
    - /etc - contains config files for how and when apps can start up
    - /home - a users home dir
    - /mnt - for other drives mounted or attached to the system
    - /media - for CD or USB devices that are mounted to the system
    - /bin - where application binaries (like exe files) are stored
    - /lib - where libraries are kept - shared programs

#### Basic Commands
- pwd - present working directory - shows where you currently are in the system directories
- whoami - shows who you are logged in as - root user or normal user
- cd - change directory - moves you to different locations in the system - E.G. cd /Downloads
    - cd .. - moves you one step back from where you are
    - can add more double dots to move up more dirs - 
        - cd .. .. = 2 steps back 
        - cd .. .. .. = 3 steps back etc
    - cd / - moves you back up into the root dir
- ls - list - displays files and dirs in the current directory
    - can be used to show other dir contents not just the current location - 
        - E.G ls /Downloads if in /Documents folder
    - ls -l - long listing - shows more details such as if contents are files or dirs, size, owners and last modified time
        - ls -a / ls -la shows hidden files
- --help /-h - can be used with all commands to get more info and guidance on a command
       - E.G. - ls --help / ls -h
- man - shows a detailed manual page decsription of the command with more details then help 
       - E.G. - man ls
       - can scroll through the manual with "enter" or "page up / down" keys
- locate - will search through the entire filesystem to find all occurences of the word searched for
    - E.G. - locate <doc name>
    - uses a database that may not have been created yet
    - Database is only updated once a day as well so may miss recently created files
- whereis - searches for binary files on the system
    - E.G. - whereis bash
- which - searches for binaries in the PATH variable
    - E.G. - which bash
- find - can search across any dirs for different types of files / dirs and specific names
    - syntax is - find _directory_ _options_ _expression_
    - E.G. - find / (1) -type f (2) -name change (3)
        - (1) - the directory in which to search - / is root
        - (2) - what type of file to search for - f is a normal file
        - (3) - the name of the file to search for - change
    - NOTE - sometimes search terms need to be in quotation marks to find results -
        - E.G. - find /Users/ada00211/Downloads -type f -name "Acronis*"
    - Wildcards - there are 3 types of wildcards that can be added to searches -
        - ? - represents one character of a word - E.G. - ?at would find bat, cat and hat
            - "?at" would not find what as there are 2 letters (wh) before at
        - [] - matches the characters that are put inside the brackets
            - E.G. - [b,c]at would find bat and cat - would not find hat or what
        - \* - will match any character after it no matter the length
            - E.G. - *at would find cat, bat, hat and what
- grep - can search through a commands output for specific key words
    - output of a command needs to be piped into grep - pipe symbol |
    - E.G. ps aux | grep Fireforx (shows all running processes on a system and grep filters the output to show only Firefox processes)
- realpath - can be used to show the full path of a directory or file in a directory

#### Creating files
- cat - cat uses the redirect (>) followed by a name for the file to create it
       - E.G. cat > New file
    - It will then go into interactive mode waiting for text to be entered
    - Enter your text, press enter and then control + D to return to the terminal
    - cat can also show the contents of the file - E.G. cat __file-name__
    - to add extra lines to the file use 2 redirect symbols - 
        - E.G. cat >> __extra lines to be added into file__
    - To overwrite the original text in the file just use a single redirect symbol again
        - E.G. cat > __Overwrite orignal file__
    - touch - creates a new file with no redirect symbols needed
        - E.G. - touch newfile

#### Creating a directory
 - mkdir - makes a new directory
    - E.G. mkdir __new directory__
    - use cd to move into the new directory - cd __new directory__

#### Copying files
- cp - this copies the file to a new location and leaves the original in the same place
    - cp can also rename the copied file by adding a new name to it on the end of the new location directory path
    - E.G. - create a new file - touch oldfile
        - copy the new file to new location - cp oldfile /Users/Adam/Documents
        - to rename and copy the file - cp oldfile /Users/Adam/Documents/newfile

#### Renaming files
- mv - can be used to move files to new directorys but ca also rename files in the same location
    - E.G. - mv newfile newfile2
    - The old newfile will not exist anymore

#### Removing a file
- rm - deletes a file
    - E.G. - rm newfile2

#### Removing a directory
- rmdir - deletes a directory
    - E.G. - rmdir old-directory
    - rmdir will only remove empty directories - it will give an error if the directory has files inside it
    - to remove a directory with files inside it the -r flag needs to be used
    - E.G. - rmdir -r old-directory
    - This will delete the directory and ALL files inside it

#### Exercises
1. [x] Use ls in the root directory to see the layout of the Linux directory structure
2. [x] Use whoami to verify which user you are logged in as
3. [] Use locate to find wordlists that can be used for password cracking
    - database cannot be created on work laptop as I am not admin
4. [x] Use cat to create a new file with text and then append extra text to that file.
5. [] Create a new directory called hackerdirectory and create a new file called hackedfile. Copy that file to the root directory and rename it secretfile.
    - Cannot copy to root dir on work laptop