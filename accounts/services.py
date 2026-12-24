"""Funcion para crear un ususario de tipo UserRetorna"""
from accounts.models import UserRetorna


def create_UsuarioRetorna( email, razonsocial, cuit,password):
    """Esta funcion crea un usuario de tipo UserRetorna y lo devuelve"""
    user = UserRetorna.objects.create_user(email=email, razonsocial=razonsocial, cuit=cuit, password=password)
    return user


def edit_UsuarioRetorna(user, email=None, razonsocial=None, cuit=None, password=None):
    """Esta funcion edita un usuario de tipo UserRetorna y lo devuelve"""
    if email:
        user.email = email
    if razonsocial:
        user.razonsocial = razonsocial
    if cuit:
        user.cuit = cuit
    if password:
        user.set_password(password)
    user.save()
    return user