# Importação
from flask import Flask, render_template, request, send_from_directory


app = Flask(__name__)

# Resultados do formulário
@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # obtendo a imagem selecionada
        selected_image = request.form.get('image-selector')

        # Tarefa #2. Recebendo o texto
        superior = request.form.get('TextTop')
        inferior = request.form.get('TextBottom')
        superiorY = request.form.get('TextTop_y')
        inferiorY = request.form.get('TextBottom_y')

        # Tarefa #3. Recebendo o posicionamento do texto
        

        # Tarefa #3. Recebendo a cor do texto
        color = request.form.get('color-selector')

        return render_template('index.html', 
                               # exibindo a imagem selecionada
                               selected_image=selected_image, 

                               # Tarefa #2. exibindo o texto
                               superior = superior,
                               inferior = inferior,
                               superiorY = superiorY,
                               inferiorY = inferiorY,
                               # Tarefa #3. exibindo a cor 
                               color = color,
                               # Tarefa #3. exibindo o posicionamento do texto

                               )
    else:
        # exibindo a primeira imagem por padrão
        return render_template('index.html', selected_image='logo.svg')


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True)