# 🌐 Language Translator App

## 🎯Project Title & Purpose:
A simple Django web application that allows users to:

- Register & Login securely
- Translate text from one language to another
- View translation history
- Delete individual history entries
- Logout securely
---
## 🖼️Screenshots:
| SCREEN                                                       | DESCRIPTION                                                                                   |
|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
 ![Login](translate_project/screenshots/login.png)            | User Login Screen : If you dont have an account You can register                              |
| ![Register](translate_project/screenshots/register.png)      | User Register Screen : You can login after registration                                       |
| ![Home](translate_project/screenshots/home.png)              | Homepage screen                                                                               |
| ![TextEntry](translate_project/screenshots/textenter.png)    | You can write text which you want to translate and select the desired language to translate   |
| ![Result](translate_project/screenshots/result.png)          | Displaying detected language and translated text in desired language when you click translate |
| ![History](translate_project/screenshots/history.png)        | Showing history of all translated texts including date and time with delete option|
---
## 🔐Key Features:
- **User Authentication:**
  - Register with username, email, and password
  - Login/Logout functionality
- **Translation:**
  - Translate text into any supported language
  - Auto-detects source language
- **History:**
  - Save translation history per user
  - View history in a table format
  - Delete a single history entry
- **Time Zone Support:**
  - History timestamps are shown in **Indian Standard Time (IST)**
---
## 🛠️ Tech Stack
- **Backend**: Django
- **Database**: SQLite3 (default)
- **Frontend**: HTML, CSS
- **API**: [googletrans](https://pypi.org/project/googletrans/) (Google Translate API wrapper)
---
## 📌Installation & Setup:
1. **Clone the repository:**
   git clone https://github.com/S-Jyoshna/LanguageTranslator.git

2. **Navigate into the project:**
   cd LanguageTranslator
   cd translate_project

3. **Create and activate virtual environment:**
   python -m venv env
   source env/bin/activate   # On Linux/Mac
   env\Scripts\activate      # On Windows

4. **Install dependencies:**
   pip install django
   pip install googletrans

6. **Apply migrations:**
   python manage.py migrate

7. **Run the development server:**
   python manage.py runserver

8. **Open in browser:**
   http://127.0.0.1:8000/
---
## 📜Usage:
1. Register a new account
2. Login with your credentials 
3. Enter text and select a target language 
4. Click Translate → see results instantly 
5. Check History for all past translations 
6. Delete any history entry you no longer need 
7. Logout when finished
---