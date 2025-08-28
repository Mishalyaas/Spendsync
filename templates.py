STYLE = """
<style>
    body { font-family: 'Inter', sans-serif; background-color: #f9f9f9; color: #333; margin: 0; padding: 40px; display: flex; justify-content: center; }
    .container { max-width: 800px; width: 100%; }
    h1, h2, h3 { font-weight: 500; }
    h1 { font-size: 2.5rem; }
    h2 { font-size: 1.8rem; border-bottom: 1px solid #eee; padding-bottom: 10px; margin-top: 40px; }
    a { color: #007bff; text-decoration: none; }
    a:hover { text-decoration: underline; }
    .btn { display: inline-block; background-color: #007bff; color: white; padding: 10px 15px; border-radius: 5px; text-decoration: none; border: none; cursor: pointer; }
    .btn-outline { background-color: transparent; border: 1px solid #007bff; color: #007bff; }
    .nav { display: flex; justify-content: space-between; align-items: center; margin-bottom: 40px; }
    .card { background: white; border: 1px solid #eee; border-radius: 8px; padding: 20px; margin-bottom: 20px; }
    .card h3 { margin-top: 0; }
    .form-group { margin-bottom: 15px; }
    .form-group label { display: block; margin-bottom: 5px; }
    .form-group input { width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; }
    .group-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 20px; }
    .expense-item, .settlement-item { display: flex; justify-content: space-between; padding: 10px; border-bottom: 1px solid #eee; }
    .expense-item:last-child, .settlement-item:last-child { border-bottom: none; }
    code { background-color: #eee; padding: 3px 6px; border-radius: 4px; }
</style>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
"""

def base_html(title, content, user_email=None):
    nav = f"""
    <nav class="nav">
        <a href="/"><h2>SpendSync</h2></a>
        <div>
            {f'<span>{user_email}</span> | <a href="/logout">Logout</a>' if user_email else '<a href="/login" class="btn">Login</a>'}
        </div>
    </nav>
    """
    return f"<!DOCTYPE html><html><head><title>{title}</title>{STYLE}</head><body><div class='container'>{nav}{content}</div></body></html>"
