# Flask Contact Book

A simple and modern web-based Contact Book built with Flask and SQLite. Easily add, view, edit, and delete your contacts with a beautiful UI.

## Features
- Add, view, edit, and delete contacts
- SQLite database for persistent storage
- Modern, responsive UI with Bootstrap and Font Awesome

## Requirements
- Python 3.7+
- Flask
- Flask-SQLAlchemy

## Installation

1. **Clone or download this repository.**
2. **Install dependencies:**
   ```bash
   pip install flask flask_sqlalchemy
   ```
3. **Run the app:**
   ```bash
   python app.py
   ```
4. **Open your browser and go to:**
   [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

## Project Structure
```
Month4/
├── app.py
├── templates/
│   ├── index.html
│   └── form.html
└── contacts.db (auto-created)
```

## Screenshots
![<img width="1920" height="941" alt="image" src="https://github.com/user-attachments/assets/e6f6d5c8-974f-4657-b9b4-ca6b7c2c4d24" />](screenshot.png)

## Customization
- You can further style the UI by editing the CSS in the HTML templates.
- To reset the database, simply delete the `contacts.db` file and restart the app.

## License
This project is open source and free to use for any purpose.

