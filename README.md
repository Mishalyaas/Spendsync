SpendSync:

SpendSync is a simple web application built with Flask that helps groups of friends or roommates easily track, split, and settle shared expenses. It provides an intuitive interface for creating groups, adding expenses, and calculating who owes whom to keep spending fair and transparent.

Features
User login with email (no password, simple session management)

Create or join groups using invite codes

Add expenses with descriptions and amount paid

View all group expenses and total spent

Calculate simplified settlements to balance who owes money to whom

Clean, responsive web interface with embedded CSS styling

Project Structure
app.py — Application setup and run script

models.py — In-memory database and helper functions (user, groups, invite codes)

templates.py — CSS and base HTML layout used across pages

settlement.py — Logic to calculate expense settlements

routes.py — All Flask routes and corresponding page logic

Getting Started
Prerequisites
Python 3.7 or above installed

Flask package installed (install via pip install flask)

Installation & Running
Clone or download this repository.

Install Flask if not already installed:

bash
pip install flask
Run the application:

bash
python app.py
Open your browser and go to http://127.0.0.1:5000.

How to Use
Go to the Login page and enter your email to start.

Create a new group by providing a group name or join an existing group with an invite code.

Inside a group, add expenses by entering description and amount.

View all group expenses and run "Calculate Split" to see settlements.

Settlements show who should pay whom and how much to balance the expenses fairly.

Notes
This project uses an in-memory database for simplicity. Data will be lost when the app stops.

For production use, add persistent storage (e.g., SQLite or PostgreSQL).

The app currently uses minimal authentication via email; no passwords or user accounts.

The UI uses embedded CSS and basic HTML for ease of demonstration.

Contributing
Contributions and improvements are welcome! Feel free to fork the repo and open pull requests.

