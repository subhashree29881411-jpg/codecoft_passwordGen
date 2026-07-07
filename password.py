
from flask import Flask, request
import random
import string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Generator</title>
    <style>
        body{{
            font-family: Arial;
            background: #f4f4f4;
            display:flex;
            justify-content:center;
            align-items:center;
            height:100vh;
        }}

        .box{{
            width:350px;
            background:white;
            padding:20px;
            border-radius:10px;
            text-align:center;
            box-shadow:0px 0px 10px gray;
        }}

        input{{
            width:80%;
            padding:10px;
            margin:10px;
        }}

        button{{
            padding:10px 20px;
            background:green;
            color:white;
            border:none;
            cursor:pointer;
        }}

        .result{{
            margin-top:20px;
            font-size:18px;
            color:blue;
            word-wrap:break-word;
        }}
    </style>
</head>
<body>

<div class="box">
    <h2>Password Generator</h2>

    <form method="POST">
        <input type="number" name="length" placeholder="Enter password length" required>
        <br>
        <button type="submit">Generate</button>
    </form>

    <div class="result">{password}</div>
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    password = ""
    if request.method == "POST":
        length = int(request.form["length"])
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(chars) for i in range(length))

    return html.format(password=password)

if __name__ == "__main__":
    app.run(debug=True)