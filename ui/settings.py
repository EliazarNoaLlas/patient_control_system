# =============================================================================
# Nombre del archivo : settings.py
# Propósito          : Módulo de configuración de tema para la aplicación clínica
# Empresa            : DiamondNetSolutions
# Autor              : Eliazar Noa Llascanoa
# Fecha de creación  : 01-05-2025
# =============================================================================

import customtkinter as ctk
from tkinter import messagebox


class SettingsModule:
    def __init__(self, parent, main_app, colors):
        """
        Inicializa el módulo de configuración de tema.

        Args:
            parent: Widget padre donde se colocará el módulo
            main_app: Referencia a la aplicación principal (MainWindow)
            colors: Diccionario de colores actuales
        """
        self.parent = parent
        self.main_app = main_app
        self.colors = colors

        # Crear el frame principal
        self.frame = ctk.CTkFrame(parent, fg_color=self.colors["light_bg"])
        self.frame.pack(fill="both", expand=True)

        # Crear la interfaz simplificada
        self._create_simple_interface()

    def _create_simple_interface(self):
        """Crea la interfaz simplificada solo para configuración de tema"""
        # Frame principal
        main_frame = ctk.CTkFrame(self.frame, fg_color=self.colors["light_bg"], corner_radius=15)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Título de sección
        title = ctk.CTkLabel(
            main_frame,
            text="Configuración de Tema",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=self.colors["text_dark"]
        )
        title.pack(pady=(10, 20))

        # Frame para las opciones de tema
        theme_frame = ctk.CTkFrame(main_frame, fg_color=self.colors["card_bg"], corner_radius=10)
        theme_frame.pack(fill="x", padx=30, pady=10)

        # Explicación
        explanation = ctk.CTkLabel(
            theme_frame,
            text="Seleccione el tema visual de la aplicación:",
            font=ctk.CTkFont(size=14),
            text_color=self.colors["text_dark"]
        )
        explanation.pack(pady=(15, 10))

        # Selector de tema con imágenes representativas
        self.theme_selector = ctk.CTkSegmentedButton(
            theme_frame,
            values=["Claro", "Oscuro"],
            selected_color=self.colors["primary"],
            unselected_color=self.colors["light_bg"],
            text_color=self.colors["text_dark"],
            selected_hover_color=self.colors["selected"],
            command=self._on_theme_change,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40
        )
        self.theme_selector.pack(pady=10, padx=30, fill="x")

        # Establecer valor actual
        current_value = "Claro" if self.main_app.current_theme == "light" else "Oscuro"
        self.theme_selector.set(current_value)

        # Descripción de los temas
        themes_desc = ctk.CTkLabel(
            theme_frame,
            text="• Tema Claro: Ideal para ambientes con buena iluminación\n"
                 "• Tema Oscuro: Reduce fatiga visual en condiciones de poca luz",
            font=ctk.CTkFont(size=12),
            text_color=self.colors["text_dark"],
            justify="left"
        )
        themes_desc.pack(pady=(5, 20), padx=20)

        # Botón de aplicar cambios
        apply_btn = ctk.CTkButton(
            main_frame,
            text="Aplicar Cambios",
            width=200,
            height=40,
            corner_radius=10,
            fg_color=self.colors["primary"],
            hover_color=self.colors["selected"],
            text_color=self.colors["text_light"],
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self._apply_changes
        )
        apply_btn.pack(pady=(20, 10))

    def _on_theme_change(self, value):
        """Maneja el cambio de selección de tema"""
        # Solo actualiza la selección, los cambios se aplican con el botón
        self.selected_theme = "light" if value == "Claro" else "dark"

    def _apply_changes(self):
        """Aplica los cambios de configuración"""
        if hasattr(self, 'selected_theme'):
            if messagebox.askyesno(
                    "Cambiar Tema",
                    f"¿Desea aplicar el tema {self.selected_theme}?\nLa interfaz se actualizará.",
                    icon="question"
            ):
                self.main_app.change_theme(self.selected_theme)
                messagebox.showinfo("Tema Cambiado", "El tema se ha cambiado exitosamente!")
        else:
            messagebox.showinfo("Sin cambios", "No se han seleccionado cambios para aplicar")