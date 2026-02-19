
# datos iniciales
repartidores = ["ana", "luis", "betto"]
pedidos = []

def procesar_logistica(cliente, km):
    tarifa_base = float(input("Ingresa la tarifa base: "))
    costo_por_km = float(input("Ingresa el costo por km: "))
    minutos_por_km = float(input("Ingresa los minutos por km: "))
    
    tarifa = tarifa_base + (km * costo_por_km)
    tiempo = km * minutos_por_km
    
    repartidor = repartidores.pop(0) if repartidores else "No disponible"
    
    pedido = {
        "cliente": cliente,
        "pago": tarifa,
        "envio": repartidor,
        "min": tiempo
    }
    
    pedidos.append(pedido)
    return pedido

# Prueba
cliente = input("Nombre del cliente: ")
km = float(input("Kilómetros del envío: "))

resultado = procesar_logistica(cliente, km)
print("Pedido:", resultado)
