# Requisitos:
# pip install flask

from flask import Flask, render_template_string
import unittest
import sys

app = Flask("manu")

# =============================
# HTML das páginas
# =============================

home_html = '''
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manu</title>
    <style>
        body {
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            background: linear-gradient(135deg, #ff9a9e, #fad0c4);
            font-family: Arial, sans-serif;
        }
        a {
            text-decoration: none;
            background: white;
            padding: 20px 40px;
            border-radius: 15px;
            font-size: 28px;
            color: #ff4b5c;
            transition: 0.3s ease;
        }
        a:hover {
            transform: scale(1.1);
            background: #ffe6ea;
        }
    </style>
</head>
<body>
    <a href="/amor">clique aqui</a>
</body>
</html>
'''

love_html = '''
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manu</title>
    <style>
        body {
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            background: linear-gradient(135deg, #ff758c, #ff7eb3);
            font-family: Arial, sans-serif;
            color: white;
            text-align: center;
        }
        h1 {
            font-size: 60px;
            animation: pulse 1.5s infinite;
        }
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); }
        }
    </style>
</head>
<body>
    <h1>eu te amo meu amor ❤️</h1>
</body>
</html>
'''

# =============================
# Rotas
# =============================

@app.route('/')
def home():
    return render_template_string(home_html)

@app.route('/amor')
def amor():
    return render_template_string(love_html)


# =============================
# Testes automatizados
# =============================

class FlaskAppTestCase(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('clique aqui', response.get_data(as_text=True))

    def test_love_page(self):
        response = self.app.get('/amor')
        self.assertEqual(response.status_code, 200)
        self.assertIn('eu te amo meu amor', response.get_data(as_text=True))


# =============================
# Execução
# =============================

if __name__ == '__main__':
    if 'test' in sys.argv:
        unittest.main(argv=['first-arg-is-ignored'])
    else:
        # Rodar servidor de forma segura (sem debug e sem reloader)
        app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)
