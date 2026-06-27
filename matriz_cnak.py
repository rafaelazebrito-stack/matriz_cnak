import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

# ==========================================
# 1. DATASET CNAK EXPANDIDO (COM FLUXO E VAGAS)
# ==========================================
# Simulando o cenário real do documento: perfis, alertas e contagens numéricas discretas
data = {
    "id": [101, 102, 103, 104, 105],
    "perfil_acesso": ["Visitante", "Lojista", "Suspeito", "VIP", "Normal"],  # Passo 1
    "alerta_seguranca": ["BAIXO", "MODERADO", "LOTADO", "CHEIO", "BAIXO"], # Passo 2
    "vagas_ocupadas": [12, 55, 198, 4, 150],  # Dados Discretos (Estacionamento)
    "pessoas_presentes": [25, 80, 310, 15, 120]  # Contagens reais simultâneas
}

df = pd.DataFrame(data)
print("--- [CNAK] Dataset Bruto Integrado ---")
print(df)
print("\n" + "="*60 + "\n")


# ==========================================
# PASSO 1: One-Hot Encoding (Perfis de Acesso)
# ==========================================
# Transforma os perfis de texto em matriz binária pura [0, 1, 0]
ohe = OneHotEncoder(sparse_output=False)
perfil_encoded = ohe.fit_transform(df[["perfil_acesso"]])
colunas_ohe = ohe.get_feature_names_out(["perfil_acesso"])
df_ohe = pd.DataFrame(perfil_encoded, columns=colunas_ohe)


# ==========================================
# PASSO 2: Label Encoding (Alertas de Segurança)
# ==========================================
# Transforma a escala de alertas em representação hierárquica numérica [1, 2, 3]
le = LabelEncoder()
df["alerta_seguranca_encoded"] = le.fit_transform(df["alerta_seguranca"])


# ==========================================
# PASSO FINAL: O Motor Matemático da IA
# Concatenando transformações e variáveis discretas reais
# ==========================================
df_final = pd.concat([df, df_ohe], axis=1)

# Isolando as colunas que farão parte da matriz numérica pura final
# Inclui os encodings estruturados e as contagens reais de fluxo extraídas do PDF
colunas_matriz_pura = (
    colunas_ohe.tolist() + 
    ["alerta_seguranca_encoded", "vagas_ocupadas", "pessoas_presentes"]
)

# Gerando o array NumPy puro (Pronto para o processamento da IA)
matriz_transformacao_pura = df_final[colunas_matriz_pura].to_numpy()

print("--- [CNAK] Dataset Pronto e Mapeado ---")
print(df_final[colunas_matriz_pura])
print("\n" + "="*60 + "\n")

print("--- [CNAK] Matriz Numérica Pura Final (Motor Matemático) ---")
print(matriz_transformacao_pura)