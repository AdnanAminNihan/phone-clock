
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Phone Clock</title>
<style>
body {
    background: #101827;
    color: white;
    font-family: Arial;
    text-align: center;
    padding-top: 30vh;
}
#clock {
    font-size: 65px;
    font-weight: bold;
}
</style>
</head>
<body>
<h2>Current Phone Time</h2>
<div id="clock"></div>
<div id="date"></div>
<script>
function updateClock() {
    const now = new Date();
    document.getElementById("clock").innerText =
        now.toLocaleTimeString();
    document.getElementById("date").innerText =
        now.toLocaleDateString();
}
updateClock();
setInterval(updateClock, 1000);
</script>
</body>
</html>
""")

if __name__ == "__main__":
    app.run()
  
