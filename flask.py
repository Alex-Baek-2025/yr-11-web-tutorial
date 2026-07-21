from flask import Flask, render_template
app = Flask(__name__)
@app.route("/")
def home():
   return render_template("index.html")
@app.route("/run")
def run_script():
   result = "Hello from Python!"
   return render_template("index.html", output=result)
if __name__ == "__main__":
   app.run(debug=True)