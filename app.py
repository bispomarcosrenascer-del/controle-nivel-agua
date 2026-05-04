# --- SISTEMA DE MONITORAMENTO DE RESERVATÓRIO ---
# Desenvolvedor: Marcos Scagnolato
# Disciplina: Desenvolvimento de Sistemas I (Agenda 11)

# Importando os módulos necessários da biblioteca instalada
from colorama import Fore, Style

def monitorar_nivel(nivel):
    """
    Recebe o nível do reservatório (1 a 5) e retorna a cor 
    e a mensagem correspondente.
    """
    if nivel == 1:
        return Fore.RED, "Nível 1: Muito baixo (crítico)"
    elif nivel == 2:
        return Fore.YELLOW, "Nível 2: Baixo"
    elif nivel == 3:
        return Fore.GREEN, "Nível 3: Médio"
    elif nivel == 4:
        return Fore.CYAN, "Nível 4: Alto"
    elif nivel == 5:
        return Fore.BLUE, "Nível 5: Muito alto (alerta)"
    else:
        return Fore.WHITE, "Nível Inválido"

# Lista de níveis do reservatório para simulação
niveis_simulados = [1, 2, 3, 4, 5]

print("=" * 45)
print("  PAINEL DE MONITORAMENTO DE ÁGUA  ")
print("=" * 45)

# Exibindo a situação com a cor correspondente e aplicando o reset
for nivel in niveis_simulados:
    cor, situacao = monitorar_nivel(nivel)
    # O Style.RESET_ALL garante que a cor não passe para a próxima linha
    print(cor + situacao + Style.RESET_ALL)

print("=" * 45)
print("Fim do monitoramento.")