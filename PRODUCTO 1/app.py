from flask import Flask, render_template, request, redirect, session
from models import Piloto, Vehiculo, Carrera, Autodromo

app = Flask(__name__)
app.secret_key = "f1secretkey"

pilotos = []
vehiculos = []
carreras = []
autodromos = [Autodromo("Autódromo Central", "Disponible")]

# ===== INICIO =====
@app.route("/")
def index():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html", rol=session.get("rol"))

# ===== LOGIN =====
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario")
        password = request.form.get("password")

        if usuario == "admin" and password == "1234":
            session["user"] = usuario
            session["rol"] = "admin"
            return redirect("/")

        elif usuario == "user" and password == "1234":
            session["user"] = usuario
            session["rol"] = "user"
            return redirect("/")

        else:
            return render_template("login.html", error="Datos incorrectos")

    return render_template("login.html")

# ===== LOGOUT =====
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# ===== PILOTOS =====
@app.route("/pilotos", methods=["GET", "POST"])
def pilotos_view():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST" and session.get("rol") == "admin":
        nombre = request.form["nombre"]
        edad = request.form["edad"]
        equipo = request.form["equipo"]
        categoria = request.form["categoria"]

        if nombre and edad.isdigit():
            pilotos.append(Piloto(nombre, edad, equipo, categoria))

    return render_template("pilotos.html", pilotos=pilotos, rol=session.get("rol"))

# ===== VEHÍCULOS =====
@app.route("/vehiculos", methods=["GET", "POST"])
def vehiculos_view():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST" and session.get("rol") == "admin":
        modelo = request.form["modelo"]
        numero = request.form["numero"]
        tipo = request.form["tipo"]
        estado = request.form["estado"]

        if modelo and numero.isdigit():
            vehiculos.append(Vehiculo(modelo, numero, tipo, estado))

    return render_template("vehiculos.html", vehiculos=vehiculos, rol=session.get("rol"))

# ===== CARRERAS =====
@app.route("/carreras", methods=["GET", "POST"])
def carreras_view():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST" and session.get("rol") == "admin":
        nombre = request.form["nombre"]
        fecha = request.form["fecha"]
        lugar = request.form["lugar"]
        estado = request.form.get("estado", "Programada")  # si no se ingresa, usa "Programada"

        if nombre and fecha and lugar:
            carreras.append(Carrera(nombre, fecha, lugar, estado))

    return render_template("carreras.html", carreras=carreras, rol=session.get("rol"))


# ===== AUTÓDROMO =====
@app.route("/autodromos", methods=["GET", "POST"])
def autodromos_view():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST" and session.get("rol") == "admin":
        nombre = request.form["nombre"]
        estado = request.form["estado"]

        for a in autodromos:
            if a.nombre == nombre:
                a.estado = estado

    return render_template("autodromos.html", autodromos=autodromos, rol=session.get("rol"))

if __name__ == "__main__":
    app.run(debug=True)
