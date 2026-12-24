"""Este modulo de test realiza los tests sobre la vista de account"""

from django.urls import reverse
from accounts.models import UserRetorna
import pytest

from accounts.services import create_UsuarioRetorna


@pytest.mark.django_db
def test_landing_page_carga_correctamente(client):
    """Test de carga de landing page"""
    url = reverse('home')
    response = client.get(url)
    
    assert response.status_code == 200
    assert "Retorna" in response.content.decode('utf-8')

@pytest.mark.django_db
def test_login_page_carga_correctamente(client):
    """Test de carga de login page"""
    url = reverse('login')
    response = client.get(url)
    
    assert response.status_code == 200
    assert "Acceso al Panel" in response.content.decode('utf-8')

@pytest.mark.django_db
def test_login_page_redirecciona_a_home(client):
    """Test de redireccionamiento de login page a home"""
    url = reverse('login')
    response = client.get(url)
    
    assert response.status_code == 200
    assert "retorna" in response.content.decode('utf-8')

@pytest.mark.django_db
def test_crear_usuarioRetorna():
    """Prueba la creación de un usuario de tipo UserRetorna"""

    user =create_UsuarioRetorna(
        email="marcelo.llanes@gmail.com",
        password="Exb02081903",
        razonsocial="botellita",
        cuit="11978811000"
    )

    print(f"\nUsuario creado: {user.email}")
    print(f"Razón social: {user.razonsocial}")
    print(f"CUIT: {user.cuit}")

    assert user.email == "marcelo.llanes@gmail.com"
    assert user.check_password("Exb02081903")
