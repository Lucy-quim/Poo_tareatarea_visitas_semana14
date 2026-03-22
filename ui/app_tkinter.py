import tkinter as tk
from tkinter import ttk, messagebox
from modelos.visitante import Visitante

class AppTkinter(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self.title("Gestión de Visitas")
        self.config(bg="light blue")
        self.geometry("600x450")
        self._crear_componentes()
        

    def _crear_componentes(self):
        # Contenedor Formulario
        frame = tk.LabelFrame(self, text="Datos del Visitante:",font=("Arial", 10, "bold"), padx=10, pady=10)
        frame.pack(fill="x", padx=20, pady=10)

        tk.Label(frame, text="Cédula:").grid(row=0, column=0, sticky="w")
        self.txt_cedula = tk.Entry(frame)
        self.txt_cedula.grid(row=0, column=1, pady=5)

        tk.Label(frame, text="Nombre:").grid(row=1, column=0, sticky="w")
        self.txt_nombre = tk.Entry(frame)
        self.txt_nombre.grid(row=1, column=1, pady=5)

        tk.Label(frame, text="Motivo:").grid(row=2, column=0, sticky="w")
        self.txt_motivo = tk.Entry(frame)
        self.txt_motivo.grid(row=2, column=1, pady=5)

        # Botones
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Registrar", command=self.registrar,font=("Arial", 10, "bold"), bg="green", fg="white").pack(side="left", padx=5)
        tk.Button(btn_frame, text="Limpiar", command=self.limpiar_campos,font=("Arial", 10, "bold")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Eliminar Seleccionado", command=self.eliminar,font=("Arial", 10, "bold"), bg="red", fg="white").pack(side="left", padx=5)

        # Tabla
        self.tabla = ttk.Treeview(self, columns=("ID", "Nombre", "Motivo"), show="headings")
        self.tabla.heading("ID", text="Cédula")
        self.tabla.heading("Nombre", text="Nombre Completo")
        self.tabla.heading("Motivo", text="Motivo")
        self.tabla.pack(fill="both", expand=True, padx=20, pady=10)

    def registrar(self):
        c, n, m = self.txt_cedula.get(), self.txt_nombre.get(), self.txt_motivo.get()
        if not all([c, n, m]):
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        nuevo = Visitante(c, n, m)
        if self.servicio.registrar_visitante(nuevo):
            self.actualizar_tabla()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Visitante registrado")
        else:
            messagebox.showerror("Error", "La cédula ya existe")

    def eliminar(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Seleccione un registro de la tabla")
            return
        
        cedula = self.tabla.item(seleccion)['values'][0]
        self.servicio.eliminar_visitante(str(cedula))
        self.actualizar_tabla()
        messagebox.showinfo("Eliminado", "Registro borrado")

    def actualizar_tabla(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        for v in self.servicio.obtener_visitantes():
            self.tabla.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

    def limpiar_campos(self):
        self.txt_cedula.delete(0, tk.END)
        self.txt_nombre.delete(0, tk.END)
        self.txt_motivo.delete(0, tk.END)