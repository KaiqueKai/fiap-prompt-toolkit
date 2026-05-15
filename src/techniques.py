from src.prompt_builder import montar_prompt, adicionar_exemplos, adicionar_cot

def zero_shot(tarefa: dict, input_texto: str) -> str:
    return montar_prompt(tarefa["instrucao"], "", input_texto, tarefa["formato_output"])

def few_shot(tarefa: dict, input_texto: str, exemplos: list) -> str:
    return adicionar_exemplos(zero_shot(tarefa, input_texto), exemplos)

def chain_of_thought(tarefa: dict, input_texto: str, passos: list) -> str:
    return adicionar_cot(zero_shot(tarefa, input_texto), passos)

def role_prompting(tarefa: dict, input_texto: str, persona_dict: dict) -> tuple:
    system_content = f"Persona: {persona_dict.get('especialidade')}. Tom: {persona_dict.get('tom_de_voz')}."
    return system_content, zero_shot(tarefa, input_texto)
