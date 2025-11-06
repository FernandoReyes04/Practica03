import re

def validar_contrasena(password, username):
    """
    Valida una contraseña según las reglas de negocio.
    Devuelve una lista de errores. Lista vacía si es válida.
    """
    errors = []
    
    # No nulo
    if not password:
        errors.append("La contraseña no puede ser nula.")
        # Si es nula, no podemos hacer más validaciones
        return errors

    # Mínimo 8 caracteres
    if len(password) < 8:
        errors.append("Debe tener un mínimo de 8 caracteres.")

    # Minúscula y Mayúscula
    if not re.search(r"[a-z]", password):
        errors.append("Debe contener al menos una minúscula.")
    if not re.search(r"[A-Z]", password):
        errors.append("Debe contener al menos una mayúscula.")

    # Un número
    if not re.search(r"[0-9]", password):
        errors.append("Debe contener al menos un número.")

    # Un carácter especial
    if not re.search(r"[!@#$%^&*()\-+=]", password):
        errors.append("Debe contener al menos un carácter especial (!@#$%^&*()-+=).")

    # No contener el usuario
    # Comprobamos si el usuario existe antes de buscarlo
    if username and username.lower() in password.lower():
        errors.append("No debe contener el nombre de usuario.")

    return errors

def validar_correo(email):
    """
    Valida un correo según las reglas de negocio.
    Devuelve una lista de errores. Lista vacía si es válido.
    """
    errors = []

    #  No nulo
    if not email:
        errors.append("El correo no puede ser nulo.")
        return errors

    # Que tenga arroba
    if '@' not in email:
        errors.append("Debe contener un '@'.")
        # Si no tiene @, no podemos separar usuario y dominio
        return errors

    usuario, dominio = email.split('@', 1)

    # Usuario mayor a 5 caracteres
    if len(usuario) <= 5:
        errors.append("El nombre de usuario del correo debe ser mayor a 5 caracteres.")

    # Que tenga dominio válido
    if '.' not in dominio or len(dominio) < 3:
        errors.append("Debe tener un dominio válido (ej: dominio.com).")

    return errors