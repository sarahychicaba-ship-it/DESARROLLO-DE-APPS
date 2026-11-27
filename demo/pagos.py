"""Archivo de demostración: un cambio inventado de la tienda «Accesorios D'Huila».

Todas las claves, correos y nombres son de mentira. Sirve para mostrar en vivo
qué recibiría la IA: python -m revisor demo/pagos.py
"""
import os

CLAVE_PASARELA = "pk_prueba_51HxNeiva"
TOKEN_ENVIOS: str = "tk_prueba_0000"
contraseña_bd = "prueba-ñandú-2026"
CLAVE_RESPALDO = os.environ.get("CLAVE_RESPALDO", "")
CORREO_SOPORTE = "soporte@accesoriosdhuila.co"


def cobrar(pedido, monto):
    """Cobra un pedido de la tienda."""
    cliente = {"nombre": "Begoña Ñáñez", "correo": "begoña.ñáñez@correo.com.co"}
    return enviar_cobro(pedido, monto, cliente["correo"], api_key="k_prueba_1")


def enviar_cobro(pedido, monto, correo, api_key):
    """Simula el envío del cobro a la pasarela."""
    return {"pedido": pedido, "monto": monto, "correo": correo, "ok": bool(api_key)}
