email = "ubg17mobile@gmail.com"
senha = 123456789

email = str(input("Digite o seu Email: "))
senha = int(input("Digite a senha: "))
if email == email and senha == senha:
    print("Login realizado com sucesso")    
else:
     print("Email ou senha incorretos!")