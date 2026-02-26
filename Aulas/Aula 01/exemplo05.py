import time

status = "pendente"
while status == "pendente":
    print("Aguandando aprovação...")
    time.sleep(6) #espera 6 seg
    status = "foi"#simulando mudança

print("processo finalizado")
