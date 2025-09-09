import os
import pandas as pd
from datetime import datetime

ARQUIVO = "C:\\PROJETO PYTHON\\meu-sistema-chamados\\data\\chamados.xlsx"

def carregar_chamados():
    """Carrega os chamados existentes, se houver arquivo"""
    if os.path.exists(ARQUIVO):
        return pd.read_excel(ARQUIVO)
    else:
        colunas = ["Numero", "Cliente", "Empresa", "Entrada", "Saida", "Horas", "KM_ida", "KM_volta", "KM_total"]
        return pd.DataFrame(columns=colunas)

def gerar_numero_chamado(df):
    """Gera número automático baseado no total de registros"""
    return len(df) + 1

def registrar_chamado():
    df = carregar_chamados()

    numero = gerar_numero_chamado(df)
    cliente = input("Nome do cliente: ").strip().title()
    empresa = input("Empresa: ").strip().title()
    entrada = input("Horário de entrada (HH:MM): ")
    saida = input("Horário de saída (HH:MM): ")
    km_ida = float(input("KM de ida: "))
    km_volta = float(input("KM de volta: "))

    # Calcular total de horas
    formato = "%H:%M"
    t1 = datetime.strptime(entrada, formato)
    t2 = datetime.strptime(saida, formato)
    horas_total = (t2 - t1).seconds / 3600

    km_total = km_ida + km_volta

    # Novo chamado como DataFrame
    novo_chamado = pd.DataFrame([{
        "Numero": numero,
        "Cliente": cliente,
        "Empresa": empresa,
        "Entrada": entrada,
        "Saida": saida,
        "Horas": horas_total,
        "KM_ida": km_ida,
        "KM_volta": km_volta,
        "KM_total": km_total
    }])

    # Concatenar com o DataFrame existente
    df = pd.concat([df, novo_chamado], ignore_index=True)

    # Salvar no Excel
    df.to_excel(ARQUIVO, index=False)

    print(f"✅ Chamado {numero} registrado com sucesso no Excel!")

if __name__ == "__main__":
    registrar_chamado()

# meu-sistema-chamados
# Sistema simples para registrar chamados técnicos
