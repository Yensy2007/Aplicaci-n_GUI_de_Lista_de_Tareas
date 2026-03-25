import json
import os
import tkinter as tk
from tkinter import messagebox


class AplicacionListaTareas:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("700x620")
        self.root.configure(bg="#f4f6f8")
        self.root.resizable(False, False)

        self.archivo_json = "tareas.json"
        self.tareas = []

        self.crear_interfaz()
        self.cargar_tareas()

        self.root.protocol("WM_DELETE_WINDOW", self.al_cerrar)

    def crear_interfaz(self):
        self.label_titulo = tk.Label(
            self.root,
            text="Aplicación GUI de Lista de Tareas",
            font=("Segoe UI", 20, "bold"),
            bg="#f4f6f8",
            fg="#1f3c88"
        )
        self.label_titulo.pack(pady=(18, 5))

        self.label_subtitulo = tk.Label(
            self.root,
            text="Organiza tus tareas, márcalas como completadas y elimínalas fácilmente",
            font=("Segoe UI", 10),
            bg="#f4f6f8",
            fg="#555555"
        )
        self.label_subtitulo.pack(pady=(0, 15))

        self.frame_entrada = tk.Frame(self.root, bg="#f4f6f8")
        self.frame_entrada.pack(pady=5)

        self.entry_tarea = tk.Entry(
            self.frame_entrada,
            width=38,
            font=("Segoe UI", 12),
            relief="solid",
            bd=1
        )
        self.entry_tarea.grid(row=0, column=0, padx=8, ipady=4)

        self.boton_agregar = tk.Button(
            self.frame_entrada,
            text="Añadir Tarea",
            font=("Segoe UI", 11, "bold"),
            bg="#2c7be5",
            fg="white",
            activebackground="#1f63be",
            activeforeground="white",
            width=16,
            relief="flat",
            command=self.agregar_tarea
        )
        self.boton_agregar.grid(row=0, column=1, padx=8, ipady=4)

        self.frame_lista = tk.Frame(self.root, bg="#f4f6f8")
        self.frame_lista.pack(pady=15)

        self.scrollbar = tk.Scrollbar(self.frame_lista)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox_tareas = tk.Listbox(
            self.frame_lista,
            width=68,
            height=14,
            font=("Segoe UI", 12),
            selectbackground="#cfe3ff",
            selectforeground="#000000",
            yscrollcommand=self.scrollbar.set,
            bd=1,
            relief="solid"
        )
        self.listbox_tareas.pack(side=tk.LEFT)

        self.scrollbar.config(command=self.listbox_tareas.yview)

        self.frame_botones = tk.Frame(self.root, bg="#f4f6f8")
        self.frame_botones.pack(pady=10)

        self.boton_completar = tk.Button(
            self.frame_botones,
            text="Marcar como Completada",
            font=("Segoe UI", 10, "bold"),
            bg="#28a745",
            fg="white",
            activebackground="#1f7d34",
            activeforeground="white",
            width=22,
            relief="flat",
            command=self.marcar_completada
        )
        self.boton_completar.grid(row=0, column=0, padx=6, pady=5, ipady=3)

        self.boton_eliminar = tk.Button(
            self.frame_botones,
            text="Eliminar Tarea",
            font=("Segoe UI", 10, "bold"),
            bg="#dc3545",
            fg="white",
            activebackground="#b72837",
            activeforeground="white",
            width=16,
            relief="flat",
            command=self.eliminar_tarea
        )
        self.boton_eliminar.grid(row=0, column=1, padx=6, pady=5, ipady=3)

        self.boton_limpiar = tk.Button(
            self.frame_botones,
            text="Limpiar Todo",
            font=("Segoe UI", 10, "bold"),
            bg="#6c757d",
            fg="white",
            activebackground="#565d63",
            activeforeground="white",
            width=16,
            relief="flat",
            command=self.limpiar_todo
        )
        self.boton_limpiar.grid(row=0, column=2, padx=6, pady=5, ipady=3)

        self.label_estado = tk.Label(
            self.root,
            text="Total: 0 | Pendientes: 0 | Completadas: 0",
            font=("Segoe UI", 11, "bold"),
            bg="#f4f6f8",
            fg="#333333"
        )
        self.label_estado.pack(pady=12)

        self.label_ayuda = tk.Label(
            self.root,
            text="Enter: añadir tarea | Doble clic: marcar como completada",
            font=("Segoe UI", 9),
            bg="#f4f6f8",
            fg="#666666"
        )
        self.label_ayuda.pack(pady=(0, 10))

        self.entry_tarea.bind("<Return>", self.agregar_tarea_evento)
        self.listbox_tareas.bind("<Double-Button-1>", self.marcar_completada_evento)

    def guardar_tareas(self):
        try:
            with open(self.archivo_json, "w", encoding="utf-8") as archivo:
                json.dump(self.tareas, archivo, ensure_ascii=False, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron guardar las tareas.\n{e}")

    def cargar_tareas(self):
        if os.path.exists(self.archivo_json):
            try:
                with open(self.archivo_json, "r", encoding="utf-8") as archivo:
                    self.tareas = json.load(archivo)

                if not isinstance(self.tareas, list):
                    self.tareas = []

            except Exception:
                self.tareas = []

        self.actualizar_listbox()

    def actualizar_listbox(self):
        self.listbox_tareas.delete(0, tk.END)

        for tarea in self.tareas:
            texto = tarea.get("texto", "")
            completada = tarea.get("completada", False)

            if completada:
                texto_mostrado = f"✔ {texto}"
            else:
                texto_mostrado = f"○ {texto}"

            self.listbox_tareas.insert(tk.END, texto_mostrado)

        self.actualizar_contador()

    def actualizar_contador(self):
        total = len(self.tareas)
        completadas = sum(1 for tarea in self.tareas if tarea.get("completada", False))
        pendientes = total - completadas

        self.label_estado.config(
            text=f"Total: {total} | Pendientes: {pendientes} | Completadas: {completadas}"
        )

    def agregar_tarea(self):
        texto = self.entry_tarea.get().strip()

        if texto == "":
            messagebox.showwarning("Campo vacío", "Debes escribir una tarea antes de agregarla.")
            return

        self.tareas.append({
            "texto": texto,
            "completada": False
        })

        self.entry_tarea.delete(0, tk.END)
        self.actualizar_listbox()
        self.guardar_tareas()

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def marcar_completada(self):
        seleccion = self.listbox_tareas.curselection()

        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona una tarea para marcarla.")
            return

        indice = seleccion[0]
        self.tareas[indice]["completada"] = not self.tareas[indice]["completada"]

        self.actualizar_listbox()
        self.guardar_tareas()

    def marcar_completada_evento(self, event):
        self.marcar_completada()

    def eliminar_tarea(self):
        seleccion = self.listbox_tareas.curselection()

        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona una tarea para eliminarla.")
            return

        indice = seleccion[0]
        del self.tareas[indice]

        self.actualizar_listbox()
        self.guardar_tareas()

    def limpiar_todo(self):
        if not self.tareas:
            messagebox.showinfo("Lista vacía", "No hay tareas para eliminar.")
            return

        confirmar = messagebox.askyesno(
            "Confirmar",
            "¿Estás seguro de que deseas eliminar todas las tareas?"
        )

        if confirmar:
            self.tareas.clear()
            self.actualizar_listbox()
            self.guardar_tareas()

    def al_cerrar(self):
        self.guardar_tareas()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionListaTareas(root)
    root.mainloop()