# Coffee Polls Web Application

## Introduction 
Coffee polls is a web application I developed using Python and the django web development framework as part of my Advanced Programing and Web Development coursework at Belfast Met

The application is heavily based on the official Django polls tutorial and has been extended using skills I have learned in class to include additional features such as user registration, authentication and commenting.

The purpose of this application is to allow the users to vote on polls with various questions related to coffee or coffee shops. they can view voting results and add comments. Admin can create, edir or delete new or existing polls through the django admin interface.

## Application Features 

### User Authentication
Users can resister, login and out
Users must be logged in to vote or leave comments 
The navigation bar displays the users login status 

### Polls and voting 
Homepage displays the coffee polls 
Users can select a poll and see its choices
Registered users can vote and view results 
Vote counts are stored within the database 

### Comments 
Users that are logged in can leave comments 
Comments show the username and a timestamp 
Empty comments are not allowed

### Admin 
Admin can create,delete or edit polls 
Admin can manage the polls and user accounts through the Django admin interface

### Form Validation 
Errors displayed when users attempt a vote without a selection
Users that are not logged in or registered cannot vote or comment

## Technologies used 
Python 
Django 
SQLite
HTML
CSS
Pycharm

## Project Structure 
the application is divided up and organized into two main folders called and polls 

### mysite
Settings.py: contains the project config, database settings and installed applications 
Urls.py: manages the main URL routing for this specific project 

## Polls 
models.py: defines the question, choice and comment database models 

views.py: Handles user requests, voting, comments, registration and displaying poll results. 

urls.py: Defines the URL patterns for the polls application

forms.py: Contains the registration and comment forms

admin.py: Configures the django admin interface 

tests.py: Contains automated tests for the application

templates: Contains the HTML pages displayed to users 

migrations: Records changes to database structure

### Main project files 
manage.py: used to run the development server and execute django management commands 
db.sqlite3: stores the applications database
README.md: provides the project documentation and any set up instructions 
requirements.txt: Lists the dependencies required to run the application 

## User authentication and Security 
The application uses django's built in authentication system to allow users to register as well as log in and out. 

Passwords are stored securely as hashtags. 

Users must be logged in to vote or leave comments. Only admin can create, edit or delete polls.

CSRF tokens are used to protect forms from security attacks. 

Form validation prevents users from submitting empty comments or voting without selecting an option. Error messages are displayed when valid info is submitted.

## Installation and Setup

1. Extract the project ZIP file.
2. Open the project folder in a terminal.
3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Install the required dependencies:

   ```bash
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

5. Apply the database migrations:

   ```bash
   .\.venv\Scripts\python.exe manage.py migrate
   ```

6. Start the development server:

   ```bash
   .\.venv\Scripts\python.exe manage.py runserver
   ```

7. Open the website in a browser:

   http://127.0.0.1:8000/

### Admin Access

To create an administrator account, run:

   ```bash
   .\.venv\Scripts\python.exe manage.py createsuperuser
   ```

The admin page can be accessed at:

http://127.0.0.1:8000/admin/

## Testing and Debugging

I carried out a series of tests to ensure the application was working as expected

The following features were tested:

| Test | Expected Result | Status |
|---|---|---|
| Registration | Account created successfully | Pass |
| Login | User logs in successfully | Pass |
| Logout | User logs out successfully | Pass |
| Voting | Vote is recorded | Pass |
| Results | Correct vote counts displayed | Pass |
| No choice selected | Error message displayed | Pass |
| Comments | Comment posted successfully | Pass |
| Empty comment | Comment rejected | Pass |
| User permissions | Restricted access enforced | Pass |
| Admin controls | Polls created, edited and deleted | Pass |

Screenshots were taken during testing to provide
evidence that the application works correctly.

## GitHub

[GitHub Repository](https://github.com/Madison1406/APWD-Coffee-Polls)