from flask import Flask, render_template, request

# Inicializamos la aplicación Flask
app = Flask(__name__)


# --- RUTA PRINCIPAL (MENÚ) ---
@app.route('/')
def index():
    # Renderiza la página de inicio con los botones
    return render_template('index.html')


# --- EJERCICIO 1: CÁLCULO DE NOTAS ---
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Capturamos los datos del formulario
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])

            # Lógica de cálculo
            promedio = (nota1 + nota2 + nota3) / 3

            # Condición: Promedio >= 40 Y Asistencia >= 75%
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            # Enviamos los resultados a la vista (HTML)
            return render_template('ejercicio1.html',
                                   calculo_realizado=True,
                                   promedio=round(promedio, 1),
                                   estado=estado,
                                   nota1=nota1, nota2=nota2, nota3=nota3, asistencia=asistencia)
        except ValueError:
            # Manejo simple de errores si no ingresan números
            return render_template('ejercicio1.html', error="Por favor ingresa valores numéricos.")

    return render_template('ejercicio1.html')


# --- EJERCICIO 2: NOMBRES Y LONGITUD ---
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # Capturamos los tres nombres
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        # Los guardamos en una lista para facilitar la búsqueda
        nombres = [nombre1, nombre2, nombre3]

        # Encontramos el nombre más largo usando la función max() con key=len
        nombre_mas_largo = max(nombres, key=len)
        longitud = len(nombre_mas_largo)

        # Enviamos el resultado a la vista
        return render_template('ejercicio2.html',
                               calculo_realizado=True,
                               nombre_mayor=nombre_mas_largo,
                               longitud=longitud,
                               nombre1=nombre1, nombre2=nombre2, nombre3=nombre3)

    return render_template('ejercicio2.html')


# --- EJECUCIÓN ---
if __name__ == '__main__':
    app.run(debug=True)