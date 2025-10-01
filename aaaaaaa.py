from flask import Flask

app = Flask(__name__)

@app.route("/")
def main():
    return "Ciao sono Pippo"

@app.route("/gatti")
def gatti():
    gatti =[
        {
            "id": 1,
            "nome": "Misiano",
            "razza": "Siberiano",
            "età": 3,
            "colore": "Grigio",
            "caratteristiche": ["affettuoso", "giocherellone", "curioso"]
        },
        {
            "id": 2,
            "nome": "Luna",
            "razza": "Persiano",
            "età": 5,
            "colore": "Bianco",
            "caratteristiche": ["tranquillo", "pigro", "gentile"]
        },
        {
            "id": 3,
            "nome": "Simba",
            "razza": "Maine Coon",
            "età": 2,
            "colore": "Marrone striato",
            "caratteristiche": ["intelligente", "giocoso", "protettivo"]
        }
    ]

    return gatti

if __name__ == "__main__":
    app.run(debug=True)

    