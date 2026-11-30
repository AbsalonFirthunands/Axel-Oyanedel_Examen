from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/CalculoDeCompras', methods=['GET', 'POST'])
def calculodecompras():
    valortarro = 9000
    valorsindescuento = 0
    costototal = 0
    descuentoefectivo = 0
    if request.method == 'POST':
        nombrecliente = str(request.form['nombre']).strip()
        edad = int(request.form['edad'])
        tarros = int(request.form['tarros'])

        if edad >= 18 and edad <=30:
            valorsindescuento = valortarro * tarros
            descuentoefectivo = valorsindescuento * 0.15
            costototal = valorsindescuento* 0.85
        elif edad > 30 :
            valorsindescuento = valortarro * tarros
            descuentoefectivo = valorsindescuento * 0.25
            costototal = valorsindescuento* 0.75
        else:
            valorsindescuento = valortarro * tarros
            descuentoefectivo = 0
            costototal = valorsindescuento

        return render_template('CalculoDeCompras.html',nombrecliente=nombrecliente,valorsindescuento=valorsindescuento,descuentoefectivo=descuentoefectivo,costototal=costototal)
    return render_template('CalculoDeCompras.html')

@app.route('/InicioDeSesion', methods=['GET', 'POST'])
def iniciodesesion():
    nombreusuario1 = 'juan'
    contrasena1 = 'admin'
    nombreusuario2 = 'pepe'
    contrasena2 = 'user'
    error = ''
    exito = ''
    if request.method == 'POST':
        nombre = str(request.form['nombre']).strip()
        password = str(request.form['password']).strip()
        if not nombreusuario1 or not nombreusuario2:
            error = "El usuario consultado no existe"
        elif nombre == nombreusuario1 :
            if password == contrasena1 :
                exito = "Bienvenido Administrador juan"
            else:
                error = "Usuario o contraseña incorrectos"
        elif nombre == nombreusuario2 :
            if password == contrasena2 :
                exito = "Bienvenido Usuario pepe"
            else:
                error = "Usuario o contraseña incorrectos"
        else:
            error = "Usuario o contraseña incorrectos"
    return render_template('InicioDeSesion.html',error=error,exito=exito)

if __name__ == '__main__':
    app.run(debug=True)