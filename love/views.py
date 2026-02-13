from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <html>
    <head>
        <title>Valentine</title>
        <script>
            function moveButton() {
                const button = document.getElementById("noBtn");
                button.style.position = "absolute";
                button.style.left = Math.random() * 300 + "px";
                button.style.top = Math.random() * 300 + "px";
            }
        </script>
    </head>
    <body style="text-align:center; margin-top:100px;">
        <h1>Will you be my Valentine? ❤️</h1>
        <button onclick="alert('Yay! ❤️')">Yes</button>
        <button id="noBtn" onmouseover="moveButton()">No</button>
    </body>
    </html>
    """)
