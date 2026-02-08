import flet as ft

def main(page: ft.Page):
    texto = ft.Text("Probando Flet")
    boton = ft.ElevatedButton("yeaa")
    page.add(texto)

ft.app(target=main)
