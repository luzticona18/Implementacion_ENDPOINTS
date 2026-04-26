from flask import Flask, jsonify, render_template
from flask_mysqldb import MySQL

app = Flask(__name__)
mysql = MySQL(app)

# conexion a la BD tienda_db
app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB'] = "tienda_db"

@app.route('/')
def inicio():
    return render_template("index.html")

@app.route('/test')
def test():
    cursor = mysql.connection.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    cursor.close()
    return "conexion exitosa!"

# endpoint categorias
@app.route('/categorias', methods=['GET'])
def listar_categorias():
    cursor = mysql.connection.cursor()
    sql = "select id, nombre from categoria"
    cursor.execute(sql)
    datos = cursor.fetchall()

    categorias = []

    for fila in datos:
        categorias.append({
            "id": fila[0],
            "nombre": fila[1]
        })

    cursor.close()
    return jsonify(categorias)

# endpoint productos
@app.route('/productos', methods=['GET'])
def lista_productos():
    cursor = mysql.connection.cursor()
    sql = "select id, nombre, precio, stock, categoria_id from producto"
    cursor.execute(sql)
    datos = cursor.fetchall()

    productos = []

    for fila in datos:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": fila[2],
            "stock": fila[3],
            "categoria_id": fila[4]
        })

    cursor.close()
    return jsonify(productos)

# producto mas caro
@app.route('/producto_mas_caro', methods=['GET'])
def producto_mas_caro():
    cursor = mysql.connection.cursor()

    sql = """
    SELECT id, nombre, precio, stock
    FROM producto
    ORDER BY precio DESC
    LIMIT 1
    """

    cursor.execute(sql)
    dato = cursor.fetchone()

    producto = {
        "id": dato[0],
        "nombre": dato[1],
        "precio": float(dato[2]),
        "stock": dato[3]
    }

    cursor.close()
    return jsonify(producto)

# producto con poco stock
@app.route('/producto_poco_stock', methods=['GET'])
def producto_poco_stock():
    cursor = mysql.connection.cursor()

    sql = """
    SELECT id, nombre, precio, stock
    FROM producto
    WHERE stock <= 5
    """

    cursor.execute(sql)
    datos = cursor.fetchall()

    productos = []

    for fila in datos:
        productos.append({
            "id": fila[0],
            "nombre": fila[1],
            "precio": float(fila[2]),
            "stock": fila[3]
        })

    cursor.close()
    return jsonify(productos)

# cantidad de productos por categoria
@app.route('/cantidad_productos_categoria', methods=['GET'])
def cantidad_productos_categoria():
    cursor = mysql.connection.cursor()

    sql = """
    SELECT c.nombre, COUNT(p.id)
    FROM categoria c
    LEFT JOIN producto p ON c.id = p.categoria_id
    GROUP BY c.nombre
    """

    cursor.execute(sql)
    datos = cursor.fetchall()

    categorias = []

    for fila in datos:
        categorias.append({
            "categoria": fila[0],
            "cantidad_productos": fila[1]
        })

    cursor.close()
    return jsonify(categorias)

if __name__ == "__main__":
    app.run(debug=True)