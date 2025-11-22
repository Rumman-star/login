from flask import Flask, request
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2> Login Form</h2>
    <form method="post" action="/login"
        <label> Username</label>
        <input type="text" name="username" required><br><br>
        <label>Password</label>
        <input type="password" name="password" required><br><br>

        <button type="submit">Login</button>
        </form>
 
        """
    
@app.route("/login", methods=["POST"])
def login():
        username = request.form.get("username")
        password = request.form.get("password")

        if username=="admin" and password=="rumman":
            return f"<h3>Welcome, [username] !</h3>"
        else :
            return "<h3>Invalid credentials <a href="/"  >Try again</a> </h3>"
if __name__== "__main__": 
     app.run(debug=True)