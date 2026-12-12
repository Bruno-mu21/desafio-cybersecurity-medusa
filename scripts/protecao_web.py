from pathlib import Path

senha_laboratorio = "LabTeste003"
limite = 2
falhas = 0

senhas = Path(
	"wordlists/senhas.txt"
).read_text().splitlines()

print("=== AUTENTICACAO COM PROTECAO ===")

for senha in senhas:

	if falhas >= limite:
		print("BLOQUEIO: limite de tentativas atingido. ")
		break
	if senha == senha_laboratorio:
		print("ACESSO AUTORIZADO")
		break

	falhas += 1
	print(f"ACESSO NEGADO - Falhas:{falhas}")
