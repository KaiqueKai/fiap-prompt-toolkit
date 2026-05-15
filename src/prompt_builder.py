def montar_prompt(instrucao: str, contexto: str, input_dados: str, formato_output: str) -> str:
    if not instrucao or not input_dados:
        raise ValueError("Instrução e Dados de Entrada são obrigatórios.")
    prompt = f"### INSTRUÇÃO ###\n{instrucao}\n\n"
    if contexto:
        prompt += f"### CONTEXTO ###\n{contexto}\n\n"
    prompt += f"### DADOS DE ENTRADA ###\n{input_dados}\n\n"
    if formato_output:
        prompt += f"### FORMATO DE SAÍDA ESPERADO ###\n{formato_output}\n"
    return prompt

def adicionar_exemplos(prompt_base: str, exemplos: list) -> str:
    bloco = "### EXEMPLOS DE REFERÊNCIA ###\n"
    for ex in exemplos:
        bloco += f"Input: {ex['input']}\nOutput: {ex['output']}\n---\n"
    return prompt_base + "\n" + bloco

def adicionar_cot(prompt_base: str, passos: list) -> str:
    bloco = "### PENSAMENTO PASSO A PASSO ###\n"
    for i, passo in enumerate(passos, 1):
        bloco += f"{i}. {passo}\n"
    return prompt_base + "\n" + bloco
