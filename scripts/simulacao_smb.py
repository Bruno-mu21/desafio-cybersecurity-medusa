usuarios = {
	"lab_rh": "Exemplo001",
	"lab_financeiro": "LabTeste003",
	"lab_ti": "Exemplo002"
}

senha_teste = "LabTeste003"

sucessos = 0
falhas = 0

print("=== SIMULACAO PASSWORD SPRAYING ===")

for usuario, senha in usuarios.items():
	if senha == senha_teste:
		print(f"{usuario}: SUCESSO")
		sucessos += 1

	else:
		print(f"{usuario}: ACESSO NEGADO")
		falhas += 1

print(f"Sucessos: {sucessos}")
print(f"Falhas: {falhas}")
