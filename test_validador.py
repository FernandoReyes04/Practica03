import pytest
from validador import validar_contrasena, validar_correo

# --- Pruebas para validar_contrasena ---

def test_contrasena_valida():
    """Prueba la "clase válida" (Happy Path)"""
    assert validar_contrasena("Segura123!", "usuario") == []

# Usamos parametrize para Partición de Equivalencia (clases inválidas)
@pytest.mark.parametrize("password, username, error_esperado", [
    (None, "usuario", "La contraseña no puede ser nula."),
    ("corta", "usuario", "Debe tener un mínimo de 8 caracteres."),
    ("SEGURA123!", "usuario", "Debe contener al menos una minúscula."),
    ("segura123!", "usuario", "Debe contener al menos una mayúscula."),
    ("Segura!", "usuario", "Debe contener al menos un número."),
    ("Segura123", "usuario", "Debe contener al menos un carácter especial (!@#$%^&*()-+=)."),
    ("Segura123!usuario", "usuario", "No debe contener el nombre de usuario."),
])
def test_contrasenas_invalidas(password, username, error_esperado):
    """Prueba las "clases inválidas" (una por cada regla)"""
    errores = validar_contrasena(password, username)
    assert error_esperado in errores

def test_contrasena_valor_limite_minimo():
    """Prueba de Valores Límite (longitud 7 vs 8)"""
    # Límite inválido (7)
    assert "Debe tener un mínimo de 8 caracteres." in validar_contrasena("Segur1!", "user")
    # Límite válido (8)
    assert "Debe tener un mínimo de 8 caracteres." not in validar_contrasena("Segura1!", "user")

# --- Pruebas para validar_correo ---

def test_correo_valido():
    """Prueba la "clase válida" (Happy Path)"""
    assert validar_correo("usuario.largo@dominio.com") == []

# Usamos parametrize para Partición de Equivalencia (clases inválidas)
@pytest.mark.parametrize("email, error_esperado", [
    (None, "El correo no puede ser nulo."),
    ("sin.arroba.com", "Debe contener un '@'."),
    ("corto@dom.com", "El nombre de usuario del correo debe ser mayor a 5 caracteres."),
    ("usuario.largo@sindominio", "Debe tener un dominio válido (ej: dominio.com)."),
    ("usuario.largo@d.", "Debe tener un dominio válido (ej: dominio.com)."),
])
def test_correos_invalidos(email, error_esperado):
    """Prueba las "clases inválidas" (una por cada regla)"""
    errores = validar_correo(email)
    assert error_esperado in errores

def test_correo_valor_limite_usuario():
    """Prueba de Valores Límite (usuario de 5 vs 6 caracteres)"""
    # Límite inválido (5)
    assert "El nombre de usuario del correo debe ser mayor a 5 caracteres." in validar_correo("user5@dom.com")
    # Límite válido (6)
    assert "El nombre de usuario del correo debe ser mayor a 5 caracteres." not in validar_correo("user_6@dom.com")