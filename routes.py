from flask import request, session, redirect, url_for
from models import db
from templates import base_html
from settlement import calculate_settlements

def register_routes(app):

    @app.route("/")
    def home():
        content = """
        <h1>Split expenses. <span style="color: #888;">Save money together.</span></h1>
        <p>The simplest way to track and settle group expenses.</p>
        <a href="/dashboard" class="btn">Get Started</a>
        """
        return base_html("SpendSync", content)

    @app.route("/login", methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            email = request.form['email']
            if not email:
                return "Email is required.", 400
            
            session['user_email'] = email
            if email not in db.users:
                db.users[email] = {"name": email.split('@')[0], "email": email}
            return redirect(url_for('dashboard'))

        content = """
        <div class="card">
            <h2>Login or Sign Up</h2>
            <form method="post">
                <div class="form-group">
                    <label for="email">Enter your Email:</label>
                    <input type="email" id="email" name="email" required>
                </div>
                <button type="submit" class="btn">Continue</button>
            </form>
        </div>
        """
        return base_html("Login", content)

    @app.route("/logout")
    def logout():
        session.pop('user_email', None)
        return redirect(url_for('home'))

    @app.route("/dashboard")
    def dashboard():
        if 'user_email' not in session:
            return redirect(url_for('login'))

        user_email = session['user_email']
        user_groups = [g for g in db.groups.values() if user_email in g["members"]]

        groups_html = ""
        if not user_groups:
            groups_html = "<p>You are not in any groups yet. Create one or join with an invite code!</p>"
        else:
            for group in user_groups:
                groups_html += f"""
                <a href="/group/{group['id']}" style="text-decoration:none; color: inherit;">
                    <div class="card">
                        <h3>{group['name']}</h3>
                        <p>Code: <code>{group['invite_code']}</code></p>
                    </div>
                </a>
                """

        content = f"""
        <h2>Your Groups</h2>
        <div class="group-grid">{groups_html}</div>
        <h2>Actions</h2>
        <div class="card">
            <div style="display: flex; gap: 20px;">
                <form method="post" action="/create_group" style="flex: 1;">
                    <h3>Create a New Group</h3>
                    <div class="form-group">
                        <label for="name">Group Name:</label>
                        <input type="text" id="name" name="name" required>
                    </div>
                    <button type="submit" class="btn">Create Group</button>
                </form>
                <form method="post" action="/join_group" style="flex: 1;">
                    <h3>Join a Group</h3>
                    <div class="form-group">
                        <label for="invite_code">Invite Code:</label>
                        <input type="text" id="invite_code" name="invite_code" required>
                    </div>
                    <button type="submit" class="btn btn-outline">Join Group</button>
                </form>
            </div>
        </div>
        """
        return base_html("Dashboard", content, user_email)

    @app.route("/create_group", methods=['POST'])
    def create_group():
        if 'user_email' not in session:
            return redirect(url_for('login'))

        user_email = session['user_email']
        group_name = request.form['name']
        
        new_group = {
            "id": db.next_group_id,
            "name": group_name,
            "invite_code": db.generate_invite_code(),
            "members": [user_email],
            "expenses": []
        }
        db.groups[db.next_group_id] = new_group
        db.next_group_id += 1

        return redirect(url_for('group_detail', group_id=new_group['id']))

    @app.route("/join_group", methods=['POST'])
    def join_group():
        if 'user_email' not in session:
            return redirect(url_for('login'))

        user_email = session['user_email']
        invite_code = request.form['invite_code'].upper()

        group = db.get_group_by_invite_code(invite_code)
        if group and user_email not in group["members"]:
            group["members"].append(user_email)

        return redirect(url_for('group_detail', group_id=group['id']) if group else url_for('dashboard'))

    @app.route("/group/<int:group_id>")
    def group_detail(group_id):
        if 'user_email' not in session:
            return redirect(url_for('login'))

        group = db.groups.get(group_id)
        if not group or session['user_email'] not in group["members"]:
            return "Group not found or you are not a member.", 404

        expenses_html = ""
        total_spent = sum(exp['amount'] for exp in group['expenses'])
        for expense in group['expenses']:
            expenses_html += f"<div class='expense-item'><span>{expense['description']} (Paid by {expense['paid_by'].split('@')[0]})</span> <span>₹{expense['amount']:.2f}</span></div>"

        settlements_html = ""
        group_settlements = db.settlements.get(group_id, [])
        if not group_settlements:
            settlements_html = "<p>No settlements calculated yet. Add expenses and click 'Calculate Split'.</p>"
        else:
            for s in group_settlements:
                settlements_html += f"<div class='settlement-item'><span><strong>{s['from'].split('@')[0]}</strong> pays <strong>{s['to'].split('@')[0]}</strong></span> <span>₹{s['amount']:.2f}</span></div>"

        content = f"""
        <h1>{group['name']}</h1>
        <p>Invite Code: <code>{group['invite_code']}</code> | Members: {', '.join(m.split('@')[0] for m in group['members'])}</p>
        
        <div class="card">
            <h2>Add Expense</h2>
            <form method="post" action="/add_expense/{group_id}">
                <div class="form-group">
                    <label for="description">Description:</label>
                    <input type="text" id="description" name="description" required>
                </div>
                <div class="form-group">
                    <label for="amount">Amount (₹):</label>
                    <input type="number" id="amount" name="amount" step="0.01" required>
                </div>
                <button type="submit" class="btn">Add Expense</button>
            </form>
        </div>

        <div class="card">
            <h2>Expenses (Total: ₹{total_spent:.2f})</h2>
            {expenses_html if group['expenses'] else '<p>No expenses added yet.</p>'}
        </div>

        <div class="card">
            <h2>Settlement</h2>
            <form method="post" action="/calculate_settlements/{group_id}">
                <button type="submit" class="btn btn-outline">Calculate Split</button>
            </form>
            <br>
            {settlements_html}
        </div>
        """
        return base_html(group['name'], content, session['user_email'])

    @app.route("/add_expense/<int:group_id>", methods=['POST'])
    def add_expense(group_id):
        if 'user_email' not in session:
            return redirect(url_for('login'))

        group = db.groups.get(group_id)
        if not group or session['user_email'] not in group["members"]:
            return "Group not found or you are not a member.", 404
            
        group["expenses"].append({
            "paid_by": session['user_email'],
            "amount": float(request.form['amount']),
            "description": request.form['description']
        })
        return redirect(url_for('group_detail', group_id=group_id))

    @app.route("/calculate_settlements/<int:group_id>", methods=['POST'])
    def calculate_and_store_settlements(group_id):
        group = db.groups.get(group_id)
        if not group or not group["members"]:
            return redirect(url_for('group_detail', group_id=group_id))

        settlements = calculate_settlements(group)
        db.settlements[group_id] = settlements
        return redirect(url_for('group_detail', group_id=group_id))

