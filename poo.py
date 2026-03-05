class Esporte:
    def __init__(self, nome, tipo_bola):
        self.nome = nome
        self.tipo_bola = tipo_bola

    def exibir_dados(self):
        print(f"\nEsporte: {self.nome}")
        print(f"Equipamento: {self.tipo_bola}")

class Basquete(Esporte):
    def regra_especifica(self):
        return "Diferença: Jogo dividido em 4 quartos; a bola deve ser quicada."

class Volei(Esporte):
    def regra_especifica(self):
        return "Diferença: Jogo dividido em sets; a bola não pode tocar o chão."

# Instâncias
basquete = Basquete("Basquete", "Bola Laranja")
volei = Volei("Vôlei", "Bola de Couro")

# Execução
basquete.exibir_dados()
print(basquete.regra_especifica())

volei.exibir_dados()
print(volei.regra_especifica())