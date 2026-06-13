from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():

    productos = []

    try:
        with open("productos.txt", "r") as archivo:
            for linea in archivo:
                nombre, precio = linea.strip().split(",")

                productos.append({
                    "nombre": nombre,
                    "precio": precio
                })
    except:
        pass

    return render_template(
        "dashboard.html",
        productos=productos
    )

@app.route("/login", methods=["POST"])
def login():

    usuario = request.form["usuario"]
    password = request.form["password"]

    with open("usuarios.txt", "r") as archivo:
        for linea in archivo:
            u, p = linea.strip().split(",")

            if usuario == u and password == p:
                return redirect("/dashboard")

    return "Usuario o contraseña incorrectos"

@app.route("/agregar_producto", methods=["POST"])
def agregar_producto():

    nombre = request.form["nombre"]
    precio = request.form["precio"]

    with open("productos.txt", "a") as archivo:
        archivo.write(f"{nombre},{precio}\n")

    return redirect("/dashboard")


@app.route("/eliminar_producto/<int:id>")
def eliminar_producto(id):

    with open("productos.txt", "r") as archivo:
        lineas = archivo.readlines()

    lineas.pop(id)

    with open("productos.txt", "w") as archivo:
        archivo.writelines(lineas)

    return redirect("/dashboard")

@app.route("/actualizar_producto/<int:id>", methods=["POST"])
def actualizar_producto(id):

    nombre = request.form["nombre"]
    precio = request.form["precio"]

    with open("productos.txt", "r") as archivo:
        lineas = archivo.readlines()

    lineas[id] = f"{nombre},{precio}\n"

    with open("productos.txt", "w") as archivo:
        archivo.writelines(lineas)

    return redirect("/dashboard")

if __name__ == "__main__":
    app.run(debug=True)