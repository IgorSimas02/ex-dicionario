vendas_do_mes = [7, 0, 20, 4, 9, 15, 3, 22, 10, 6, 18, 5, 13, 8, 11, 16, 21, 14, 19, 12, 17, 10, 9, 8, 5, 3, 20, 15, 4, 7]

# 1
def total_vendas_mensal(vendas):
    total = 0
    for venda in vendas:
        total += venda
    return total

resultado_analise = {}
resultado_analise["total_vendas"] = total_vendas_mensal(vendas_do_mes)
print("Total de vendas no mês:", resultado_analise["total_vendas"])

# 2
def dia_mais_e_menos_vendas(vendas):
    max_vendas = vendas[0]
    min_vendas = vendas[0]
    dia_max = 1
    dia_min = 1
    for i in range(1, len(vendas)):
        if vendas[i] > max_vendas:
            max_vendas = vendas[i]
            dia_max = i + 1
        if vendas[i] < min_vendas:
            min_vendas = vendas[i]
            dia_min = i + 1
    return dia_max, max_vendas, dia_min, min_vendas

dia_max, max_vendas, dia_min, min_vendas = dia_mais_e_menos_vendas(vendas_do_mes)
resultado_analise["dia_mais_vendas"] = {"dia": dia_max, "vendas": max_vendas}
resultado_analise["dia_menos_vendas"] = {"dia": dia_min, "vendas": min_vendas}

print(f"Dia com mais vendas: {resultado_analise['dia_mais_vendas']['dia']} Vendas: {resultado_analise['dia_mais_vendas']['vendas']}")
print(f"Dia com menos vendas: {resultado_analise['dia_menos_vendas']['dia']} Vendas: {resultado_analise['dia_menos_vendas']['vendas']}")
# 3
def media_vendas_por_dia(vendas):
    total = 0
    contador = 0
    for venda in vendas:
        total += venda
        contador += 1
    if contador > 0:
        media = total / contador
    else:
        media = 0
    return media

resultado_analise["media_vendas"] = media_vendas_por_dia(vendas_do_mes)
print(f"Média de vendas por dia: {resultado_analise['media_vendas']:.2f}")
# 4
def dias_acima_da_media(vendas):
    total = 0
    contador = 0
    for venda in vendas:
        total += venda
        contador += 1
    if contador > 0:
        media = total / contador
    else:
        media = 0
    dias = []
    for i in range(contador):
        if vendas[i] > media:
            dias.append(i + 1)
    return dias

resultado_analise["dias_acima_da_media"] = dias_acima_da_media(vendas_do_mes)
print("Dias com vendas acima da média:", resultado_analise["dias_acima_da_media"])