# coding: utf-8

import cgi

print("Content-type: text/html; charset=utf-8\n")


html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Mon programme index</title>
</head>
<body>

    <h1> Page web avec python CGI </h1>

    <form method="post" action="result.py">

        <p>
            <input type ="text" name="username">
            <input type="submit" value="nom utilisateur">
        </p>
    </form>
</body>
</html>
"""
print(html)