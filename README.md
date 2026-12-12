DSA Tracker

Video Demo: <https://youtu.be/ZVOoqkRNvMY>

Description:
DSA tracker is a command-line application developed using Python to keep track of DSA progress while practising. The main objective of this project is to maintain a record of solved problems, track consistency and idetify the weak topics.

The application allows users to enter the name, topic and difficulty level of a solved problem. The date is automatically recorded using Python's datetime module.All the information is stored in a CSV file.

Project Files:

project.py
This is the main Python file that contains the logic and functionality of the application.
It contains five functions:

main() : It handles the command-line arguments and allows user to choose the option between adding a problem and viewing statistics.

load_problems() : It reads the CSV files using DictReader and returns stored records as a list of dictonaries. If a file does not exist, it returns empty list.

save_problems() : accepts the problem name, topic and difficulty as arguments and stores them in the CSV file with the current date. Also creates CSV header when required.

get_streak() : calculates the number of consecutive days on which user has solved atleast one problem. It uses set to ensure that multiple problems solved on same day are not counted as separate days.

weakest_topics() : counts the number of problems solved under each topic and returns the topics with lowest number of solved problems.

test_project.py
This file contains the test functions for the project. Pytest is used to check whether the individual functions work correctly. The tests cover reading and writing CSV files, handling missing values, calculating streaks and identifying the weak topics.

problems.csv
This file stores all the solved problems. It contains four columns: date, name, topic and difficulty. The file is automatically created when the user adds their first problem.

requiremnts.txt
The project does not need any additional libraries to run the application.
This file lists the Python's build-in modules used in the project(csv,sys and datetime). 

HOW TO USE:

To add a solved problem:
python project.py add

To view the current streak and weak topics:
python project.py stats

To test the project:
pytest test_project.py