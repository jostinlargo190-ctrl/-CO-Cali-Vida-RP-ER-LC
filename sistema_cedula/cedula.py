import json
import os

ARCHIVO = "datos.json"

def cargar_datos():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_datos(datos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def registrar(datos):
    cedula = input("Número de cédula: ").strip()
    if cedula in datos:
        print("❌ Ya existe una persona con esa cédula.")
        return
    print("Ingresa los datos:")
    datos[cedula] = {
        "nombres": input("  Nombres: ").strip(),
        "apellidos": input("  Apellidos: ").strip(),
        "fecha_nacimiento": input("  Fecha de nacimiento (DD/MM/AAAA): ").strip(),
        "lugar": input("  Lugar de nacimiento: ").strip(),
        "usuario_roblox": input("  Usuario de Roblox: ").strip(),
        "genero": input("  Género (M/F/Otro): ").strip(),
        "tipo_sangre": input("  Tipo de sangre (ej: O+): ").strip(),
        "nacionalidad": input("  Nacionalidad: ").strip(),
    }
    guardar_datos(datos)
    print("✅ Persona registrada correctamente.")

def buscar(datos):
    cedula = input("Número de cédula a buscar: ").strip()
    if cedula not in datos:
        print("❌ No se encontró ninguna persona con esa cédula.")
        return
    p = datos[cedula]
    print(f"""
╔══════════════════════════════════════╗
  CÉDULA: {cedula}
  Nombres:          {p['nombres']}
  Apellidos:        {p['apellidos']}
  Fecha nacimiento: {p['fecha_nacimiento']}
  Lugar:            {p['lugar']}
  Usuario Roblox:   {p['usuario_roblox']}
  Género:           {p['genero']}
  Tipo de sangre:   {p['tipo_sangre']}
  Nacionalidad:     {p['nacionalidad']}
╚══════════════════════════════════════╝""")

def editar(datos):
    cedula = input("Número de cédula a editar: ").strip()
    if cedula not in datos:
        print("❌ No se encontró ninguna persona con esa cédula.")
        return
    p = datos[cedula]
    campos = list(p.keys())
    print("¿Qué campo deseas editar?")
    for i, campo in enumerate(campos, 1):
        print(f"  {i}. {campo}: {p[campo]}")
    try:
        opcion = int(input("Número de campo: ")) - 1
        campo = campos[opcion]
        nuevo_valor = input(f"Nuevo valor para '{campo}': ").strip()
        datos[cedula][campo] = nuevo_valor
        guardar_datos(datos)
        print("✅ Campo actualizado.")
    except (ValueError, IndexError):
        print("❌ Opción inválida.")

def eliminar(datos):
    cedula = input("Número de cédula a eliminar: ").strip()
    if cedula not in datos:
        print("❌ No se encontró ninguna persona con esa cédula.")
        return
    confirmar = input(f"¿Seguro que deseas eliminar la cédula {cedula}? (s/n): ").strip().lower()
    if confirmar == "s":
        del datos[cedula]
        guardar_datos(datos)
        print("✅ Registro eliminado.")

def listar(datos):
    if not datos:
        print("No hay registros.")
        return
    print(f"\n{'CÉDULA':<15} {'NOMBRES':<20} {'APELLIDOS':<20} {'USUARIO ROBLOX'}")
    print("-" * 70)
    for cedula, p in datos.items():
        print(f"{cedula:<15} {p['nombres']:<20} {p['apellidos']:<20} {p['usuario_roblox']}")

def menu():
    datos = cargar_datos()
    while True:
        print("""
╔══════════════════════════════╗
       SISTEMA DE CÉDULAS
╠══════════════════════════════╣
  1. Registrar persona
  2. Buscar por cédula
  3. Editar registro
  4. Eliminar registro
  5. Listar todos
  6. Salir
╚══════════════════════════════╝""")
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            registrar(datos)
        elif opcion == "2":
            buscar(datos)
        elif opcion == "3":
            editar(datos)
        elif opcion == "4":
            eliminar(datos)
        elif opcion == "5":
            listar(datos)
        elif opcion == "6":
            print("Hasta luego.")
            break
        else:
            print("❌ Opción inválida.")

if __name__ == "__main__":
    menu()
