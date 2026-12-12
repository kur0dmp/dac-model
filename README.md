# dac-model

Discretionary Access Control Model

Independent Work No. 1 for the course Information Security Risk Management and Compliance, Astana IT University.

What it does

The program is a simple model of discretionary access control (DAC). It builds an access matrix with 5 users and 5 objects (variant 1). The user Admin has full access to everything, and the other users get random rights.

After logging in, a user sees his rights and can type a command. The commands read and write try an operation on an object, grant gives one of your rights to another user, and quit ends the session so you can log in as someone else.

To give a right, a user must have the grant right and also the right he wants to give.

How rights are stored

Each cell of the matrix is a number from 0 to 7. Read is 4, write is 2 and grant is 1, and the number is the sum of the rights. For example, 5 means read and grant.

How to run

You need Python 3. To start the program type:

python dac.py

To get the same random matrix every time, add a number (a seed) after the file name:

python dac.py 7

Type a user name such as Ivanov to log in, or exit to stop the program.
