# ler a temperatura do sensor

temp = int(input("Informe a temperatura: "))

while temp < 80:
    print("Sistema estável.")

    temp = int(input("Informe a temperatura: "))
    
print(f"PERIGO!")
print(f"Temperatura crítica atingida.")
