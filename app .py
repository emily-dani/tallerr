from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

conexion = psycopg2.connect(
    host="localhost",
    database="inventario",
    user="postgres",
    password="12345",
    port="5432"
)

print("Conexión exitosa")

@app.route('/productos', methods=['GET'])
def obtener_productos():

    cursor = conexion.cursor()

    cursor.execute(
        "SELECT id, nombre,precio,activo,proveedor FROM productos"
    )

    datos = cursor.fetchall()

    productos = []

    for producto in datos:
        productos.append({
            "id": producto[0],
            "nombre": producto[1],
            "precio": float (producto[2]),
            "activo": producto[3],
            "proveedor": producto[4]
        })

    cursor.close()

    return jsonify(productos)


@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):

    cursor = conexion.cursor()

    cursor.execute(
        "SELECT id, nombre, precio, activo,proveedor FROM productos WHERE id=%s",
        (id,)
    )

    producto = cursor.fetchone()

    cursor.close()

    if producto:
        return jsonify({
            "id": producto[0],
            "nombre": producto[1],
            "precio": float (producto[2]),
            "activo": producto[3],
            "proveedor": producto[4]
        })

    return jsonify({
        "error": "producto no encontrado"
    }), 404


@app.route('/productos', methods=['POST'])
def crear_productos():

    datos = request.get_json()

    cursor = conexion.cursor()

    cursor.execute(
        'INSERT INTO productos(nombre,precio,activo,proveedor) VALUES(%s, %s, %s, %s) RETURNING id',
        (datos['nombre'],datos['precio'],datos['activo'],datos['proveedor'], )
    )

    nuevo_id = cursor.fetchone()[0]

    conexion.commit()

    cursor.close()

    return jsonify({
        'id': nuevo_id,
        'nombre': datos['nombre'],
        'precio': datos['precio'],
        'activo': datos['activo'],
        'proveedor': datos['proveedor']
    }), 201


@app.route('/productos/<int:id>', methods=['PUT'])
def actualizar_productos(id):

    datos = request.get_json()

    cursor = conexion.cursor()

    cursor.execute(
        'UPDATE productos SET nombre=%s, precio = %s, activo = %s, proveedor = %s WHERE id=%s',
        (datos['nombre'], datos["precio"],datos["activo"], datos["proveedor"], id)
    )

    conexion.commit()

    cursor.close()

    return jsonify({
        'mensaje': 'producto actualizado correctamente'
    })


@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_productos(id):

    cursor = conexion.cursor()

    cursor.execute(
        'DELETE FROM productos WHERE id=%s',
        (id,)
    )

    conexion.commit()

    cursor.close()

    return jsonify({
        'mensaje': 'producto eliminado correctamente'
    })


if __name__ == '__main__':
    app.run(debug=True)