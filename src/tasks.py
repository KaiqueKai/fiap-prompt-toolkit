TAREFAS = {
    "classificacao_sentimento": {
        "nome": "classificacao_sentimento",
        "tipo": "classificacao",
        "instrucao": "Classifique a review em POSITIVO, NEGATIVO ou MISTO.",
        "formato_output": "Responda APENAS com a palavra.",
        "passos_cot": ["Busque palavras felizes", "Busque reclamações", "Pondere e classifique"],
        "persona": "analista_cx"
    },
    "extracao_dados": {
        "nome": "extracao_dados",
        "tipo": "extracao",
        "instrucao": "Extraia o produto, preço e defeito em JSON.",
        "formato_output": "JSON válido com chaves: produto, preco, defeito.",
        "passos_cot": ["Ache o produto", "Ache o preço", "Ache o defeito"],
        "persona": "engenheiro_dados"
    }
}
