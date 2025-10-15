import csv
def estudiantes():
 aprendizes = []
 print("Bienvenido porfavor seleccione alguna de las opciones: ")
 while True:
        menu = input(f"1:crear \n2:actualizar \n3:leer \n4:salir\n")
        match menu:
            case "1":
                with open('aprendizes.csv', 'w', newline="", encoding="utf-8") as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(["Nombre", "Apellido", "Direccion", "Telefono", "Ficha"])
                    while True:
                        nombre = input("Nombre: ").capitalize()
                        apellido = input("Apellido: ").capitalize()
                        direccion = input("Direccion: ").capitalize()
                        telefono = input("Telefono: ")
                        ficha = input("Ficha: ")
                        aprendizes.append(nombre)
                        aprendizes.append(apellido)
                        aprendizes.append(direccion)
                        aprendizes.append(telefono)
                        aprendizes.append(ficha)
                        writer.writerow([nombre, apellido, direccion, telefono, ficha])
                        salir = input("quieres ingresar mas estudiantes o salir :\n 1.continuar \n 2.salir ")
                        if salir == "2":
                            break
            case "2":

                with open("aprendizes.csv", "r", encoding="utf-8") as csvfile:
                    reader = list(csv.DictReader(csvfile))

                if not reader:
                    print("No hay informacion para actualizar.")
                    continue

                informacion = input(
                    "Ingrese el nombre del dato a actualizar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                buscar = input(f"Ingrese la informacion para modificar '{informacion}': ").capitalize()
                nuevo_valor = input(f"Ingresa la informacion nueva'{informacion}': ").capitalize()

                actualizado = False
                for fila in reader:
                    if fila[informacion] == buscar:
                        fila[informacion] = nuevo_valor
                        actualizado = True

                if actualizado:
                    with open("aprendizes.csv", "w", newline="", encoding="utf-8") as csvfile:
                        writer = csv.DictWriter(csvfile,
                                                fieldnames=["Nombre", "Apellido", "Direccion", "Telefono", "Ficha"])
                        writer.writeheader()
                        writer.writerows(reader)
                    print("Registro actualizado correctamente.")
                else:
                    print("No se  encuentra ningun caracter con ese valor.")

            case "3":
                with open("aprendizes.csv", "r", encoding="utf-8") as csvfile:
                    reader = csv.DictReader(csvfile)
                    for linea in csvfile:
                        print(linea.strip())
            case "4":
                break
            case _:
                print("no se puede estar en el archivo ")

def main():
    estudiantes()
if __name__ == '__main__':
    main()