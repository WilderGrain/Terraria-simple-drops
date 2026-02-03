import pandas as pd
import numpy as np

# Loop infinito para permitir múltiplas simulações
while True:
    # Função para simular um drop de um inimigo
    def drop_enemy(enemy_name):
        # Normaliza o nome do inimigo (minúsculas, sem espaços ou underscores)
        enemy_name = enemy_name.lower().replace(" ", "").replace("_", "")

        # Verifica se o inimigo existe na tabela de loot
        if enemy_name not in loot_tables:
            print("Enemy not found.")
            return None

        # Obtém a tabela de loot do inimigo
        loot_table = loot_tables[enemy_name]

        # Simula um drop aleatório baseado nas probabilidades (drop_rate)
        drop = np.random.choice(
            loot_table["item"],
            p=loot_table["drop_rate"]
        )

        return drop

    # Dicionário com as tabelas de loot de cada inimigo
    loot_tables = {
            "slime": pd.DataFrame({
            "item": ["Gel", "Pocao Pequena", "Nada"],
            "drop_rate": [0.6, 0.25, 0.15]
        }),
        "zumbi": pd.DataFrame({
            "item": ["Poção Pequena", "Braço de Zumbi", "Nada"],
            "drop_rate": [0.5, 0.3, 0.2]
        }),
        "reislime": pd.DataFrame({
            "item": ["Gel Supremo", "Coroa do Rei Slime", "Panacéia", "Gel Comum"],
            "drop_rate": [0.4, 0.4, 0.0001, 0.1999]
        }),
        "olhodecthulhu": pd.DataFrame({
            "item": ["Lente", "Òculos de Sol", "Verdadeiro Olho de Cthulhu", "Dentes de Cthulhu"],
            "drop_rate": [0.5, 0.3, 0.000000000000000000000001, 0.199999999999999999999999]
        })
    }

    # Função que simula múltiplos drops e conta as ocorrências
    def loot_counts(enemy_name: str, trials: int = 1000) -> pd.Series:
        # Verifica se o inimigo existe
        if enemy_name not in loot_tables:
            print(f"Enemy '{enemy_name}' not found.")
            return pd.Series(dtype=int)

        # Obtém a tabela de loot do inimigo
        loot_table = loot_tables[enemy_name]
        
        # Simula múltiplos drops baseado no número de tentativas
        results = np.random.choice(
            loot_table["item"],
            size=trials,
            p=loot_table["drop_rate"]
        )
        
        # Conta quantas vezes cada item foi dropado
        return pd.Series(results).value_counts()

    # Solicita o nome do inimigo ao usuário
    enemy = input("Enter enemy name (slime/zumbi/Rei Slime/Olho de Cthulhu): ")
    # Normaliza o nome do inimigo
    enemy = enemy.lower().replace(" ", "").replace("_", "")
    
    # Solicita o número de tentativas de loot
    loot_try = int(input("Enter number of loot attempts: "))
    
    # Executa os drops (nota: o resultado não é armazenado)
    for _ in range(loot_try):
        dropped_item = drop_enemy(enemy)

    # Calcula e exibe a contagem de cada item obtido
    counts = loot_counts(enemy, trials=loot_try)
    print(f"\nLoot counts for {enemy}:")
    print(counts)
    
    # Pergunta ao usuário se deseja simular novamente
    cont = input("\nDo you want to simulate again? (yes/no): ").strip().lower()
    # Se a resposta não for "yes" ou "y", encerra o loop
    if cont != 'yes' and cont != 'y':
        print("\nExiting the loot simulation.")
        break