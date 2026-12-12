from pathlib import Path

senha_laboratorio = "LabTeste003"

arquivo = Path("wordlists/senhas.txt")
senhas = arquivo.read_text().splitlines()

print("===SIMULACAO DE AUTENTICACAO WEB===")

for numero, senha in enumerate(senhas, start=1):
	if senha == senha_laboratorio:
		print(f"Tentativa {numero}: SUCESSO")
		break
	else:
		print(f"Tentativa {numero}: NEGADO")
print("Simulacao Local encerrada.")

