def validador_expressao(expressao: str) -> bool:
    # Lista de operadores que queremos verificar
    operadores = "+-/*"
    
    # Remover espaços da expressão
    expressao_sem_espacos = expressao.replace(" ", "")
    
    # Verificar caracteres adjacentes na expressão
    for i in range(len(expressao_sem_espacos) - 1):
        # Se o caractere atual é um operador
        if expressao_sem_espacos[i] in operadores:
            # E o próximo caractere também é um operador
            if expressao_sem_espacos[i + 1] in operadores:
                return False
    
    return True