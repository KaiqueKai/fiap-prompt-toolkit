import tiktoken

def contar_tokens(texto: str) -> int:
    try:
        encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(texto))
    except:
        return len(texto.split())

def medir_acuracia(resposta: str, esperado: str | dict) -> float:
    resp_clean = resposta.strip().lower()
    if isinstance(esperado, dict):
        acertos = sum(1 for k, v in esperado.items() if str(v).lower() in resp_clean)
        return float(acertos / len(esperado)) if esperado else 0.0
    return 1.0 if str(esperado).strip().lower() in resp_clean else 0.0

def medir_consistencia(respostas: list) -> float:
    if not respostas: return 0.0
    contagem = {}
    for r in respostas:
        limpo = r.strip().lower()
        contagem[limpo] = contagem.get(limpo, 0) + 1
    return float(max(contagem.values()) / len(respostas))
