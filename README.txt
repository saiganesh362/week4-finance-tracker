# Week 3 Contact Manager

A Python-based Contact Management System with CRUD operations, JSON persistence, and a simple command-line interface.

-----------------------------------
## Features
-----------------------------------
- Add new contacts with validation (phone, email)
- Search contacts by name (partial match supported)
- Update existing contact details
- Delete contacts with confirmation
- Display all contacts in a formatted list
- Save and load contacts from JSON file
- Backup functionality
- User-friendly menu interface

Optional advanced features:
- Contact groups/categories
- Search by phone number
- Export contacts to CSV
- Statistics (total contacts, etc.)

-----------------------------------
## Project Structure
-----------------------------------
week3-contact-manager/
│── contacts_manager.py   # Main program  
│── contacts_data.json    # Data file (auto-created)  
│── test_contacts.py      # Unit tests  
│── README.txt            # Project documentation  
│── requirements.txt      # Dependencies (currently none, json is built-in)  
│── .gitignore            # Ignore cache/temp files  

-----------------------------------
## How to Run
-----------------------------------
1. Clone the repository:
   git clone https://github.com/yourusername/week3-contact-manager.git

2. Navigate into the folder:
   cd week3-contact-manager

3. Run the program:
   python contacts_manager.py

-----------------------------------
## Testing
-----------------------------------
- Run test_contacts.py to validate functions.
- Test edge cases: duplicate names, invalid phone numbers, partial searches.
- Verify file save/load operations.

-----------------------------------
## Requirements
-----------------------------------
- Python 3.x
- No external libraries required (uses built-in json module)

-----------------------------------
## Author
-----------------------------------
Sai — DS & AI Student, Semester 6
