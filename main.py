import json
import os
from src.llm_client import LLMClient
from src.tasks import TAREFAS
import src.techniques as tech
from src.evaluator import contar_tokens, medir_acuracia, medir_consistencia
import src.report as report

def carregar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    print("=== Iniciando FIAP Prompt Toolkit (gpt-oss:120b) ===")
    
    inputs_dados = carregar_json("data/inputs.json")
    exemplos_dados = carregar_json("data/examples.json")
    personas = carregar_json("prompts/system_prompts.json")
    
    client = LLMClient()
    resultados_finais = []
    
    for nome_tarefa, config_tarefa in TAREFAS.items():
        print(f"\nProcessando Tarefa: {nome_tarefa}")
        massa_teste = inputs_dados.get(nome_tarefa, [])
        exemplos_few = exemplos_dados.get(nome_tarefa, [])
        
        for item in massa_teste:
            texto_input = item["input"]
            saida_esperada = item["esperado"]
            
            tecnicas_exec = ["Zero-Shot", "Few-Shot", "Chain-of-Thought", "Role-Prompting"]
            for t in tecnicas_exec:
                system_prompt = None
                
                if t == "Zero-Shot":
                    prompt_final = tech.zero_shot(config_tarefa, texto_input)
                elif t == "Few-Shot":
                    prompt_final = tech.few_shot(config_tarefa, texto_input, exemplos_few)
                elif t == "Chain-of-Thought":
                    prompt_final = tech.chain_of_thought(config_tarefa, texto_input, config_tarefa["passos_cot"])
                elif t == "Role-Prompting":
                    persona_cfg = personas.get(config_tarefa["persona"], {})
                    system_prompt, prompt_final = tech.role_prompting(config_tarefa, texto_input, persona_cfg)
                
                res_api = client.chat(prompt=prompt_final, system=system_prompt, temp=0.1)
                
                tokens_p = contar_tokens(prompt_final) + (contar_tokens(system_prompt) if system_prompt else 0)
                tokens_r = contar_tokens(res_api["resposta"])
                acuracia = medir_acuracia(res_api["resposta"], saida_esperada)
                
                resultados_finais.append({
                    "tarefa": nome_tarefa,
                    "tecnica": t,
                    "input": texto_input[:30] + "...",
                    "resposta": res_api["resposta"],
                    "acuracia": acuracia,
                    "tokens_prompt": tokens_p,
                    "tokens_resposta": tokens_r,
                    "tokens_total": tokens_p + tokens_r,
                    "tempo_ms": res_api["tempo_ms"]
                })

    df_resultados = report.gerar_tabela(resultados_finais)
    report.gerar_graficos(df_resultados)
    
    print("\n=== Relatório Consolidado ===")
    print(df_resultados.groupby(["tarefa", "tecnica"])[["acuracia", "tempo_ms", "tokens_total"]].mean())
    
    recomenda_dict = report.recomendar(df_resultados)
    print("\n=== Recomendações ===")
    for tar, rec in recomenda_dict.items():
        print(f"Tarefa: {tar} | Melhor: {rec['melhor_tecnica']}")

    print("\n=== Teste de Temperatura ===")
    resultados_temp = []
    tarefa_teste = list(TAREFAS.keys())[0]
    config_teste = TAREFAS[tarefa_teste]
    input_fixo = inputs_dados[tarefa_teste][0]["input"]
    prompt_teste = tech.zero_shot(config_teste, input_fixo)
    
    for t in [0.1, 0.5, 1.0]:
        respostas_temp = []
        for _ in range(3):
            res_api = client.chat(prompt=prompt_teste, temp=t)
            respostas_temp.append(res_api["resposta"])
        
        consistencia = medir_consistencia(respostas_temp)
        resultados_temp.append({"temperatura": t, "consistencia": consistencia})
        
    report.gerar_grafico_temperatura(resultados_temp)
    print("Concluído! Verifique a pasta 'output/'.")

if __name__ == "__main__":
    main()
