from flask import Flask, jsonify, request, render_template, redirect, url_for
import dados
import json

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/api/biblioteca', methods=['GET', 'POST'])
@app.route('/api/biblioteca/<isbn>', methods=['GET', 'DELETE', 'PUT'])
def manipular_livro(isbn=None):
    if request.method == 'GET':
        if not isbn:
            return jsonify(biblioteca)
        else:
            for livro in biblioteca:
                if livro['isbn'] == isbn:
                    return jsonify(livro)
            return jsonify("Livro não encontrado"), 404
            
    elif request.method == 'POST':
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return jsonify("Livro criado com sucesso"), 201
        
    elif request.method == 'DELETE':
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                biblioteca.remove(livro)
                dados.salvar_no_arquivo(biblioteca)
                return jsonify("Livro deletado com sucesso"), 200
                
    elif request.method == 'PUT':
        novo_livro = request.get_json()
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                for key, values in novo_livro.items():
                    livro[key] = values
                dados.salvar_no_arquivo(biblioteca)
                return jsonify("Livro alterado com sucesso"), 200
        return "Estamos trabalhando nisso"
        
    else:
        return "Alguma coisa deu errado"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/biblioteca')
def biblio():
    return render_template('biblioteca.html', variavel1=biblioteca)

@app.route('/biblioteca/criar', methods=['GET', 'POST'])
def interface_criar():
    biblioteca = dados.carregar_do_arquivo()
    if request.method == 'POST':
        novo_livro = {
            "isbn": request.form.get('isbn'),
            "titulo": request.form.get('titulo'),
            "autor": request.form.get('autor'),
            "genero": request.form.get('genero'),
            "ano_publicacao": request.form.get('ano_publicacao'),
            "editora": request.form.get('editora'),
            "paginas": request.form.get('paginas'),
            "status": request.form.get('status'),
            "localizacao": request.form.get('localizacao')
        }
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return redirect(url_for('biblio'))
    else:
        return render_template('criar_livro.html')

@app.route('/biblioteca/atualizar', methods=['POST'])
@app.route('/biblioteca/atualizar/<isbn>', methods=['GET'])
def interface_atualizar(isbn=None):
    biblioteca = dados.carregar_do_arquivo()
   
    livro_selecionado = None
    for livro in biblioteca:
        if livro['isbn'] == isbn:
            livro_selecionado = livro
            break
    print(livro_selecionado)

    if not livro_selecionado:
        return redirect(url_for('biblio'))

    if request.method == 'POST':
        livro_selecionado["titulo"] = request.form.get('titulo')
        livro_selecionado["autor"] = request.form.get('autor')
        livro_selecionado["genero"] = request.form.get('genero')
        livro_selecionado["ano_publicacao"] = request.form.get('ano_publicacao')
        livro_selecionado["editora"] = request.form.get('editora')
        livro_selecionado["paginas"] = request.form.get('paginas')
        livro_selecionado["status"] = request.form.get('status')
        livro_selecionado["localizacao"] = request.form.get('localizacao')
        
        dados.salvar_no_arquivo(biblioteca)
        return redirect(url_for('biblio'))
    
    return render_template('atualizar.html', livro=livro_selecionado)


if __name__ == '__main__':
    app.run(debug=True)
