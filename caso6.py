emprestimos = [
    {"livro": "Dom Casmurro", "usuario": "Ana", "dias": 5},
    {"livro": "1984", "usuario": "Carlos", "dias": 12},
    {"livro": "O Hobbit", "usuario": "Marina", "dias": 3}
]

# 1
def livros_mais_de_7_dias(emprestimos):
    livros_acima_7 = []
    for emprestimo in emprestimos:
        if emprestimo["dias"] > 7:
            livros_acima_7.append(emprestimo)
    return livros_acima_7

resultado = livros_mais_de_7_dias(emprestimos)
print("Livros emprestados há mais de 7 dias:")
for livro in resultado:
    print(livro)

# 2
def livro_mais_tempo_emprestado(emprestimos):
    if not emprestimos:
        return {}
    livro_mais_tempo = emprestimos[0]
    for emprestimo in emprestimos:
        if emprestimo["dias"] > livro_mais_tempo["dias"]:
            livro_mais_tempo = emprestimo
    return livro_mais_tempo

resultado = livro_mais_tempo_emprestado(emprestimos)
print("Livro emprestado por mais tempo:", resultado)

# 3
def usuarios_com_emprestimos(emprestimos):
    usuarios = []
    for emprestimo in emprestimos:
        if emprestimo["usuario"] not in usuarios:
            usuarios.append(emprestimo["usuario"])
    return usuarios

resultado = usuarios_com_emprestimos(emprestimos)
print("Usuários com livros emprestados:", resultado)


# 4
def media_dias_emprestimo(emprestimos):
    if not emprestimos:
        return 0
    total_dias = 0
    for emprestimo in emprestimos:
        total_dias += emprestimo["dias"]
    media = total_dias / len(emprestimos)
    return media

resultado = media_dias_emprestimo(emprestimos)
print("Média de dias de empréstimo:", resultado)