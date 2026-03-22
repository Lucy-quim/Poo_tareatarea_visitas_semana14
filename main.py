from servicios.visita_servicio import VisitaServicio
from ui.app_tkinter import AppTkinter

if __name__ == "__main__":
    # Instancia del servicio (Inyección)
    servicio_logica = VisitaServicio()
    # Inicio de la aplicación
    app = AppTkinter(servicio_logica)
    app.mainloop()