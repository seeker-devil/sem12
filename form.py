def validar_producto(nombre, precio, cantidad):
    errores = []

    if not nombre.strip():
        errores.append("El nombre es obligatorio.")

    try:
        precio = float(precio)
        if precio < 0:
            errores.append("El precio no puede ser negativo.")
    except ValueError:
        errores.append("El precio debe ser numérico.")

    try:
        cantidad = int(cantidad)
        if cantidad < 0:
            errores.append("La cantidad no puede ser negativa.")
    except ValueError:
        errores.append("La cantidad debe ser un número entero.")

    return errores