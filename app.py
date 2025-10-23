from flask import Flask, render_template_string
from pymongo import MongoClient

app = Flask(__name__)

# Configuración de la conexión a MongoDB
client = MongoClient('mongodb://root:root@mongo:27017/CETI?authSource=admin')
db = client['CETI']
collection = db['Ingenieria']

def render_html(title, description, resultados):
    """Genera una tabla HTML para mostrar los resultados."""
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>{{ title }}</title>
        <style>
            table {
                width: 100%;
                border-collapse: collapse;
            }
            th, td {
                border: 1px solid black;
                padding: 8px;
                text-align: left;
            }
            th {
                background-color: #f2f2f2;
            }
        </style>
    </head>
    <body>
        <h1>{{ title }}</h1>
        <p>{{ description }}</p>
        <p><strong>Total de documentos encontrados:</strong> {{ resultados|length }}</p>
        <table>
            <thead>
                <tr>
                    {% if resultados and resultados[0] %}
                        {% for key in resultados[0].keys() %}
                            <th>{{ key }}</th>
                        {% endfor %}
                    {% endif %}
                </tr>
            </thead>
            <tbody>
                {% for resultado in resultados %}
                    <tr>
                        {% for value in resultado.values() %}
                            <td>{{ value }}</td>
                        {% endfor %}
                    </tr>
                {% endfor %}
            </tbody>
        </table>
    </body>
    </html>
    """
    return render_template_string(html_template, title=title, description=description, resultados=resultados)

@app.route('/')
def home():
    return "Welcome to the Flask MongoDB API!"

@app.route('/consulta_or', methods=['GET'])
def consulta_or():
    resultados = list(collection.find({"$or": [{"NOMINA PROF ": 2534}, {"NOMINA PROF ": 723}]}, {"_id": 0}))
    description = "Busca documentos donde el campo NOMINA PROF sea igual a 2534 o 723."
    return render_html("Consulta OR", description, resultados)

@app.route('/consulta_and', methods=['GET'])
def consulta_and():
    resultados = list(collection.find({"$and": [{"NOMINA PROF ": {"$gte": 2000}}, {"NOMINA PROF ": {"$lte": 3000}}]}, {"_id": 0}))
    description = "Busca documentos donde el campo NOMINA PROF esté entre 2000 y 3000."
    return render_html("Consulta AND", description, resultados)

@app.route('/consulta_not', methods=['GET'])
def consulta_not():
    resultados = list(collection.find({"NOMINA PROF ": {"$not": {"$eq": 269}}}, {"_id": 0}))
    description = "Excluye documentos donde el campo NOMINA PROF sea igual a 269."
    return render_html("Consulta NOT", description, resultados)

@app.route('/consulta_subdocumento_1', methods=['GET'])
def consulta_subdocumento_1():
    resultados = list(collection.find({"ACTAS.FALTAS 1° PARC": {"$gte": 10}}, {"_id": 0}))
    description = "Busca documentos donde el subdocumento ACTAS tenga el campo FALTAS 1° PARC con un valor mayor o igual a 10."
    return render_html("Consulta Subdocumento 1", description, resultados)

@app.route('/consulta_subdocumento_2', methods=['GET'])
def consulta_subdocumento_2():
    resultados = list(collection.find({"$or": [{"ACTAS.CALIF 1° PARC": {"$gte": 90}}, {"ACTAS.CALIF 2° PARC": {"$gte": 90}}]}, {"_id": 0}))
    description = "Busca documentos donde la calificación del primer o segundo parcial sea mayor o igual a 90."
    return render_html("Consulta Subdocumento 2", description, resultados)

@app.route('/consulta_subdocumento_3', methods=['GET'])
def consulta_subdocumento_3():
    resultados = list(collection.find({"ACTAS.TOTAL FALTAS": {"$gte": 2, "$lte": 5}}, {"_id": 0}))
    description = "Busca documentos donde el total de faltas esté entre 2 y 5."
    return render_html("Consulta Subdocumento 3", description, resultados)

@app.route('/consulta_in', methods=['GET'])
def consulta_in():
    resultados = list(collection.find({"CARRERA": {"$in": ["ING ELECTRÓNICA EN COMP", "ING MECATRÓNICA"]}}, {"_id": 0}))
    description = "Busca documentos donde el campo CARRERA sea igual a ING ELECTRÓNICA EN COMP o ING MECATRÓNICA."
    return render_html("Consulta IN", description, resultados)

@app.route('/consulta_exists', methods=['GET'])
def consulta_exists():
    resultados = list(collection.find({"ACTAS.FALTAS 3° PARC": {"$exists": True}}, {"_id": 0}))
    description = "Busca documentos donde el campo FALTAS 3° PARC dentro del subdocumento ACTAS exista."
    return render_html("Consulta EXISTS", description, resultados)

@app.route('/consulta_ne', methods=['GET'])
def consulta_ne():
    resultados = list(collection.find({"SITUACION": {"$ne": "ORDINARIO"}}, {"_id": 0}))
    description = "Busca documentos donde el campo SITUACION no sea igual a ORDINARIO."
    return render_html("Consulta NE", description, resultados)

@app.route('/consulta_regex', methods=['GET'])
def consulta_regex():
    resultados = list(collection.find({"NOMBRE MATERIA": {"$regex": "ELECTRÓNICA", "$options": "i"}}, {"_id": 0}))
    description = "Busca documentos donde el campo NOMBRE MATERIA contenga la palabra ELECTRÓNICA."
    return render_html("Consulta REGEX", description, resultados)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
