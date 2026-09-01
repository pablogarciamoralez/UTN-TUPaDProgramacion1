# Ejercicio 1: Caja del Kiosco

# 1. Validar nombre
nombre = ""
while not nombre.isalpha() or nombre == "":
    nombre = input("Ingrese el nombre del cliente (solo letras): ")
    if not nombre.isalpha() or nombre == "":
        print("Error: Ingrese un nombre válido.")

# 2. Validar cantidad de productos
cantidad_str = ""
cantidad = 0
while not cantidad_str.isdigit() or cantidad <= 0:
    cantidad_str = input("Ingrese la cantidad de productos a comprar: ")
    if cantidad_str.isdigit():
        cantidad = int(cantidad_str)
        if cantidad <= 0:
            print("Error: La cantidad debe ser mayor a 0.")
    else:
        print("Error: Ingrese un número entero positivo.")

total_sin_desc = 0
total_con_desc = 0.0

# 3. Iterar por cada producto
for i in range(cantidad):
    print(f"\nProducto {i + 1}")
    
    # Validar precio
    precio_str = ""
    while not precio_str.isdigit():
        precio_str = input("Precio: ")
        if not precio_str.isdigit():
            print("Error: Ingrese un precio válido (número entero).")
    precio = int(precio_str)
    
    # Validar descuento
    descuento = ""
    while descuento.lower() != 's' and descuento.lower() != 'n':
        descuento = input("Descuento (S/N): ")
        if descuento.lower() != 's' and descuento.lower() != 'n':
            print("Error: Ingrese 'S' o 'N'.")
            
    # Cálculos
    total_sin_desc += precio
    if descuento.lower() == 's':
        total_con_desc += precio * 0.90 # Aplica 10% de descuento
    else:
        total_con_desc += precio

# 4. Mostrar resultados
ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print(f"\nCliente: {nombre.capitalize()}")
print(f"Cantidad de productos: {cantidad}")
print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#--------------------------------------------------------------------------------------------#

# Ejercicio 2: Acceso al Campus y Menú Seguro

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0
acceso_concedido = False

# Login
while intentos < 3:
    print(f"\nIntento {intentos + 1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")
    
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso_concedido = True
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso_concedido:
    print("Cuenta bloqueada.")
else:
    # Menú
    opcion = ""
    while opcion != "4":
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opción: ")
        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        else:
            if opcion == "1":
                print("Estado: Inscripto")
            elif opcion == "2":
                nueva_clave = input("Nueva clave: ")
                if len(nueva_clave) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirma_clave = input("Confirme nueva clave: ")
                    if nueva_clave == confirma_clave:
                        clave_correcta = nueva_clave
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
            elif opcion == "3":
                print("¡Sigue practicando, Python es increíble!")
            elif opcion == "4":
                print("Saliendo del sistema...")

#----------------------------------------------------------------------------------------------------

# Ejercicio 3: Agenda de Turnos (Sin Listas)

# Variables iniciales (espacios vacíos)
l1, l2, l3, l4 = "", "", "", ""  # 4 turnos Lunes
m1, m2, m3 = "", "", ""          # 3 turnos Martes

operador = ""
while not operador.isalpha() or operador == "":
    operador = input("Ingrese el nombre del operador: ")

opcion = ""
while opcion != "5":
    print("\n--- MENÚ ---")
    print("1. Reservar turno")
    print("2. Cancelar turno (por nombre)")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion = input("Opción: ")
    
    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        if dia == "1" or dia == "2":
            paciente = ""
            while not paciente.isalpha() or paciente == "":
                paciente = input("Nombre del paciente: ")
            
            repetido = False
            # Verificar repetidos según el día
            if dia == "1":
                if paciente == l1 or paciente == l2 or paciente == l3 or paciente == l4:
                    repetido = True
            elif dia == "2":
                if paciente == m1 or paciente == m2 or paciente == m3:
                    repetido = True
            
            if repetido:
                print("Error: El paciente ya tiene turno ese día.")
            else:
                # Asignar primer lugar libre
                if dia == "1":
                    if l1 == "": l1 = paciente; print("Turno asignado.") 
                    elif l2 == "": l2 = paciente; print("Turno asignado.") 
                    elif l3 == "": l3 = paciente; print("Turno asignado.")
                    elif l4 == "": l4 = paciente; print("Turno asignado.")
                    else: print("No hay cupos el Lunes.")
                elif dia == "2":
                    if m1 == "": m1 = paciente; print("Turno asignado.")
                    elif m2 == "": m2 = paciente; print("Turno asignado.")
                    elif m3 == "": m3 = paciente; print("Turno asignado.")
                    else: print("No hay cupos el Martes.")
        else:
            print("Día inválido.")
            
    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        if dia == "1" or dia == "2":
            paciente = ""
            while not paciente.isalpha() or paciente == "":
                paciente = input("Nombre del paciente a cancelar: ")
                
            cancelado = False
            if dia == "1":
                if l1 == paciente: l1 = ""; cancelado = True
                elif l2 == paciente: l2 = ""; cancelado = True
                elif l3 == paciente: l3 = ""; cancelado = True
                elif l4 == paciente: l4 = ""; cancelado = True
            elif dia == "2":
                if m1 == paciente: m1 = ""; cancelado = True
                elif m2 == paciente: m2 = ""; cancelado = True
                elif m3 == paciente: m3 = ""; cancelado = True
                
            if cancelado: print("Turno cancelado exitosamente.")
            else: print("Paciente no encontrado.")
        else:
            print("Día inválido.")
            
    elif opcion == "3":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"Turno 1: {l1 if l1 != '' else '(libre)'}")
            print(f"Turno 2: {l2 if l2 != '' else '(libre)'}")
            print(f"Turno 3: {l3 if l3 != '' else '(libre)'}")
            print(f"Turno 4: {l4 if l4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {m1 if m1 != '' else '(libre)'}")
            print(f"Turno 2: {m2 if m2 != '' else '(libre)'}")
            print(f"Turno 3: {m3 if m3 != '' else '(libre)'}")
        else:
            print("Día inválido.")
            
    elif opcion == "4":
        ocupados_lunes = 0
        if l1 != "": ocupados_lunes += 1
        if l2 != "": ocupados_lunes += 1
        if l3 != "": ocupados_lunes += 1
        if l4 != "": ocupados_lunes += 1
        libres_lunes = 4 - ocupados_lunes
        
        ocupados_martes = 0
        if m1 != "": ocupados_martes += 1
        if m2 != "": ocupados_martes += 1
        if m3 != "": ocupados_martes += 1
        libres_martes = 3 - ocupados_martes
        
        print("\n--- RESUMEN ---")
        print(f"Lunes: {ocupados_lunes} ocupados, {libres_lunes} disponibles.")
        print(f"Martes: {ocupados_martes} ocupados, {libres_martes} disponibles.")
        
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos.")
            
    elif opcion == "5":
        print("Cerrando sistema...")
    else:
        print("Opción inválida.")

#------------------------------------------------------------------------------------------------------

# Ejercicio 4: Escape Room: La Bóveda

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

agente = ""
while not agente.isalpha() or agente == "":
    agente = input("Nombre del agente: ")

# Bucle principal del juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    if alarma and tiempo <= 3:
        break # Sistema bloqueado
        
    print(f"\n--- ESTADO ---")
    print(f"Agente: {agente} | Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3 | Alarma: {'ON' if alarma else 'OFF'}")
    
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")
    
    opcion = ""
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Elegir acción: ")
    opcion = int(opcion)
    
    if opcion == 1:
        racha_forzar += 1
        energia -= 20
        tiempo -= 2
        
        if racha_forzar == 3:
            print("¡Cerradura trabada por forzar demasiado! ALARMA ACTIVADA.")
            alarma = True
        else:
            riesgo = False
            if energia < 40:
                print("Riesgo de alarma. Ingrese un número del 1 al 3:")
                num_riesgo = ""
                while not num_riesgo.isdigit() or int(num_riesgo) < 1 or int(num_riesgo) > 3:
                    num_riesgo = input("> ")
                if num_riesgo == "3":
                    alarma = True
                    print("¡Hiciste ruido! ALARMA ACTIVADA.")
                    riesgo = True
                    
            if not alarma or (alarma and not riesgo and racha_forzar != 3):
                if not riesgo:
                    cerraduras_abiertas += 1
                    print("¡Cerradura forzada con éxito!")
                    
    elif opcion == 2:
        racha_forzar = 0
        energia -= 10
        tiempo -= 3
        print("Hackeando...")
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso código: {codigo_parcial}")
            
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Hackeo completado! Cerradura abierta.")
            codigo_parcial = ""
            
    elif opcion == 3:
        racha_forzar = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
            print("Descanso tenso por la alarma (-10 energía extra).")
        print("Recuperando energía...")

# Evaluar fin del juego
print("\n--- RESULTADO FINAL ---")
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! El agente {agente} abrió la bóveda.")
elif alarma and tiempo <= 3 and cerraduras_abiertas < 3:
    print("DERROTA. El sistema se bloqueó permanentemente por la alarma.")
else:
    print("DERROTA. Te quedaste sin energía o sin tiempo.")

#------------------------------------------------------------------------------------------------

# --- Ejercicio 5: La Arena del Gladiador ---

print("BIENVENIDO A LA ARENA")

# 1. Configuración
nombre = ""
while not nombre.isalpha() or nombre == "":
    nombre = input("Nombre del Gladiador: ")
    if not nombre.isalpha() or nombre == "":
        print("Error: Solo se permiten letras.")

# 2. Inicialización
vida_gladiador = 100
vida_enemigo = 100
pociones = 3
dmg_pesado = 15
dmg_enemigo = 12

print("\n=== INICIO DEL COMBATE ===")

# 3. Ciclo de Combate
while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    opcion_str = ""
    while not opcion_str.isdigit() or int(opcion_str) < 1 or int(opcion_str) > 3:
        opcion_str = input("Opción: ")
        if not opcion_str.isdigit() or int(opcion_str) < 1 or int(opcion_str) > 3:
            print("Error: Ingrese un número válido (1, 2 o 3).")
            
    opcion = int(opcion_str)
    
    # Acción del jugador
    if opcion == 1:
        if vida_enemigo < 20:
            dmg_final = float(dmg_pesado * 1.5)
            print(f"¡GOLPE CRÍTICO! Atacaste al enemigo por {dmg_final} puntos de daño!")
        else:
            dmg_final = dmg_pesado
            print(f"¡Atacaste al enemigo por {dmg_final} puntos de daño!")
        vida_enemigo -= int(dmg_final)
        
    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")
            
    elif opcion == 3:
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print("Te has curado 30 puntos de vida.")
        else:
            print("¡No quedan pociones! Pierdes el turno.")
            
    # Acción del enemigo
    if vida_enemigo > 0:
        vida_gladiador -= dmg_enemigo
        print(f">> ¡El enemigo contraataca por {dmg_enemigo} puntos!")
        print("=== NUEVO TURNO ===")

# 4. Fin del Juego
print("\n--- FIN DE LA BATALLA ---")
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")