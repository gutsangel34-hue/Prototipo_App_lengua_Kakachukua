import tkinter as tk
from tkinter import ttk

# Datos del vocabulario Kankuama
palabras_kankuama = [
    {"kakachukua": "Anchaye", "traduccion": "Hola"},
    {"kakachukua": "Yône", "traduccion": "Yerno"},
    {"kakachukua": "Yonkuro", "traduccion": "Topónimo"},
    {"kakachukua": "Yosagaka", "traduccion": "Comida, Forma de preparación"},
    {"kakachukua": "Yuanyará", "traduccion": "Topónimo"},
    {"kakachukua": "Yue", "traduccion": "Huella"},
    {"kakachukua": "Yuianichin", "traduccion": "Hoy"},
    {"kakachukua": "Yuianyisi", "traduccion": "Bulla"},
    {"kakachukua": "Yuikúmake", "traduccion": "Oro"},
    {"kakachukua": "Yuisimake", "traduccion": "Topónimo Lugar Sagrado"},
    {"kakachukua": "Yukuise", "traduccion": "Indeterminado"},
    {"kakachukua": "Yunankanâni", "traduccion": "Angosto"},
    {"kakachukua": "Yungúne", "traduccion": "Especie de avispero"},
    {"kakachukua": "Yunyuangue kuen", "traduccion": "Delgado"},
    {"kakachukua": "Yurichi", "traduccion": "Bajada"},
    {"kakachukua": "Yurihkána", "traduccion": "Perico"},
    {"kakachukua": "Yurikkane", "traduccion": "Flojo"},
    {"kakachukua": "Yuskunóke", "traduccion": "Aquel"},
    {"kakachukua": "Zarkáua", "traduccion": "Ciempiés"},
    {"kakachukua": "Zerukajéne", "traduccion": "Flaco"},
    {"kakachukua": "Zinzínkana", "traduccion": "Codo"},
    {"kakachukua": "Zuanyúne", "traduccion": "Sabroso"},
    {"kakachukua": "Zuino", "traduccion": "Adivino"},
    {"kakachukua": "Zukánka", "traduccion": "Bonito"},
    {"kakachukua": "Zula", "traduccion": "Variedad de árbol"},
    {"kakachukua": "Zuminjánu", "traduccion": "Buenos días"},
    {"kakachukua": "Zumizani", "traduccion": "Bueno"}
]


class AnchaYeKakachuaApp:
    """Aplicación principal para el prototipo de Anchaye Kakachukua"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Anchaye Kakachukua")
        self.root.geometry("360x640")
        self.root.resizable(False, False)
        
        # Paleta de colores
        self.bg_primary = "#2C5F4F"
        self.bg_secondary = "#F7E6D7"
        self.accent_color = "#D4813E"
        self.accent_hover = "#B86B2F"
        self.text_dark = "#1A1A1A"
        self.text_light = "#FFFFFF"
        self.card_bg = "#FFFFFF"
        
        self.root.configure(bg=self.bg_secondary)
        
        # Contenedor principal
        self.main_frame = tk.Frame(self.root, bg=self.bg_secondary)
        self.main_frame.pack(fill="both", expand=True)
        
        # Variable para scroll
        self.current_canvas = None
        
        # Mostrar pantalla principal
        self.show_main_screen()
    
    def clear_frame(self):
        """Limpia el contenido del frame principal"""
        # Desactivar bindings de mouse si existe canvas previo
        if self.current_canvas:
            try:
                self.root.unbind_all("<MouseWheel>")
                self.root.unbind_all("<Button-4>")
                self.root.unbind_all("<Button-5>")
            except:
                pass
        
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def bind_mouse_scroll(self, canvas):
        """Habilita scroll con mouse y trackpad"""
        self.current_canvas = canvas
        
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def on_mousewheel_linux_up(event):
            canvas.yview_scroll(-1, "units")
        
        def on_mousewheel_linux_down(event):
            canvas.yview_scroll(1, "units")
        
        # Windows y MacOS
        canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        # Linux
        canvas.bind_all("<Button-4>", on_mousewheel_linux_up)
        canvas.bind_all("<Button-5>", on_mousewheel_linux_down)
    
    def create_gradient_header(self, parent, text):
        """Crea un encabezado con estilo"""
        header_frame = tk.Frame(parent, bg=self.bg_primary, height=70)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title = tk.Label(
            header_frame,
            text=text,
            font=("Helvetica", 20, "bold"),
            bg=self.bg_primary,
            fg=self.text_light
        )
        title.place(relx=0.5, rely=0.5, anchor="center")
        
        return header_frame
    
    def create_modern_button(self, parent, text, command, icon=""):
        """Crea un botón moderno"""
        btn_frame = tk.Frame(parent, bg=self.bg_secondary)
        
        btn = tk.Button(
            btn_frame,
            text=f"{icon} {text}" if icon else text,
            command=command,
            font=("Helvetica", 13, "bold"),
            bg=self.accent_color,
            fg=self.text_light,
            activebackground=self.accent_hover,
            activeforeground=self.text_light,
            relief="flat",
            bd=0,
            padx=30,
            pady=15,
            cursor="hand2"
        )
        btn.pack(fill="x", padx=5, pady=5)
        
        btn.bind("<Enter>", lambda e: btn.config(bg=self.accent_hover))
        btn.bind("<Leave>", lambda e: btn.config(bg=self.accent_color))
        
        return btn_frame
    
    def show_main_screen(self):
        """Pantalla Principal"""
        self.clear_frame()
        
        # Header
        self.create_gradient_header(self.main_frame, "Anchaye Kakachukua")
        
        # Contenedor central
        content = tk.Frame(self.main_frame, bg=self.bg_secondary)
        content.pack(fill="both", expand=True, pady=30)
        
        # Logo
        logo_frame = tk.Frame(content, bg=self.bg_primary, width=120, height=120)
        logo_frame.pack(pady=(20, 10))
        logo_frame.pack_propagate(False)
        
        logo_text = tk.Label(
            logo_frame,
            text="📚",
            font=("Arial", 50),
            bg=self.bg_primary,
            fg=self.text_light
        )
        logo_text.place(relx=0.5, rely=0.5, anchor="center")
        
        # Subtítulo
        subtitle = tk.Label(
            content,
            text="Preservación de la Lengua Kankuama",
            font=("Helvetica", 11),
            bg=self.bg_secondary,
            fg=self.text_dark,
            wraplength=300
        )
        subtitle.pack(pady=(5, 30))
        
        # Botones
        button_container = tk.Frame(content, bg=self.bg_secondary)
        button_container.pack(pady=10)
        
        vocab_btn = self.create_modern_button(
            button_container,
            "Vocabulario",
            self.show_vocabulary_list,
            "📖"
        )
        vocab_btn.pack(pady=8)
        
        about_btn = self.create_modern_button(
            button_container,
            "Acerca de",
            self.show_about_screen,
            "ℹ️"
        )
        about_btn.pack(pady=8)
        
        # Botón salir
        exit_frame = tk.Frame(button_container, bg=self.bg_secondary)
        exit_btn = tk.Button(
            exit_frame,
            text="✕ Salir",
            command=self.root.quit,
            font=("Helvetica", 12),
            bg="#8B4545",
            fg=self.text_light,
            activebackground="#6B3535",
            activeforeground=self.text_light,
            relief="flat",
            bd=0,
            padx=30,
            pady=12,
            cursor="hand2"
        )
        exit_btn.pack(fill="x", padx=5, pady=5)
        exit_btn.bind("<Enter>", lambda e: exit_btn.config(bg="#6B3535"))
        exit_btn.bind("<Leave>", lambda e: exit_btn.config(bg="#8B4545"))
        exit_frame.pack(pady=8)
        
        # Footer
        footer = tk.Label(
            self.main_frame,
            text="Universidad De La Salle\nIngeniería de Software • 2025",
            font=("Helvetica", 9),
            bg=self.bg_secondary,
            fg="#666666",
            justify="center"
        )
        footer.pack(side="bottom", pady=15)
    
    def show_vocabulary_list(self):
        """Pantalla de Listado de Vocabulario"""
        self.clear_frame()
        
        # Header
        self.create_gradient_header(self.main_frame, "Vocabulario Kakachukua")
        
        # Barra de información
        info_bar = tk.Frame(self.main_frame, bg="#E8DCC9", height=40)
        info_bar.pack(fill="x")
        info_bar.pack_propagate(False)
        
        info_label = tk.Label(
            info_bar,
            text=f"📚 {len(palabras_kankuama)} palabras disponibles",
            font=("Helvetica", 11),
            bg="#E8DCC9",
            fg=self.text_dark
        )
        info_label.pack(pady=8)
        
        # Contenedor principal
        main_container = tk.Frame(self.main_frame, bg=self.bg_secondary)
        main_container.pack(fill="both", expand=True)
        
        # Canvas y scrollbar
        canvas = tk.Canvas(
            main_container,
            bg=self.bg_secondary,
            highlightthickness=0,
            bd=0
        )
        
        scrollbar = ttk.Scrollbar(
            main_container,
            orient="vertical",
            command=canvas.yview
        )
        
        scrollable_frame = tk.Frame(canvas, bg=self.bg_secondary)
        
        # Configurar scroll region
        def configure_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind("<Configure>", configure_scroll_region)
        
        # Crear ventana en canvas
        canvas_frame = canvas.create_window(
            (0, 0),
            window=scrollable_frame,
            anchor="nw",
            width=330
        )
        
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Crear tarjetas de palabras
        for palabra in palabras_kankuama:
            # Contenedor de tarjeta
            card = tk.Frame(
                scrollable_frame,
                bg=self.card_bg,
                relief="solid",
                bd=1,
                highlightthickness=0
            )
            card.pack(fill="x", padx=10, pady=4)
            
            # Borde decorativo
            border = tk.Frame(card, bg=self.accent_color, width=4)
            border.pack(side="left", fill="y")
            
            # Frame de contenido
            content_frame = tk.Frame(card, bg=self.card_bg)
            content_frame.pack(side="left", fill="both", expand=True)
            
            # Botón
            btn = tk.Button(
                content_frame,
                text=f"{palabra['kakachukua']}\n{palabra['traduccion']}",
                font=("Helvetica", 11),
                bg=self.card_bg,
                fg=self.text_dark,
                activebackground="#F5F5F5",
                relief="flat",
                bd=0,
                padx=15,
                pady=10,
                cursor="hand2",
                anchor="w",
                justify="left",
                command=lambda p=palabra: self.show_word_detail(p)
            )
            btn.pack(fill="both", expand=True)
            
            # Efectos hover
            def on_enter(e, c=card, b=btn):
                c.config(bg="#F5F5F5")
                b.config(bg="#F5F5F5")
            
            def on_leave(e, c=card, b=btn):
                c.config(bg=self.card_bg)
                b.config(bg=self.card_bg)
            
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
        
        # Empaquetar canvas y scrollbar
        canvas.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side="right", fill="y", pady=10, padx=(0, 10))
        
        # Habilitar scroll con mouse
        self.bind_mouse_scroll(canvas)
        
        # Actualizar scroll region después de crear todo
        self.root.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
        
        # Frame para botones de navegación y volver
        nav_frame = tk.Frame(self.main_frame, bg=self.bg_secondary)
        nav_frame.pack(fill="x", pady=10)
        
        # Botones de scroll manual
        scroll_buttons_frame = tk.Frame(nav_frame, bg=self.bg_secondary)
        scroll_buttons_frame.pack(pady=5)
        
        # Botón subir
        up_btn = tk.Button(
            scroll_buttons_frame,
            text="▲ Subir",
            command=lambda: canvas.yview_scroll(-3, "units"),
            font=("Helvetica", 10, "bold"),
            bg="#4A7C6B",
            fg=self.text_light,
            activebackground="#3A6C5B",
            relief="flat",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        up_btn.pack(side="left", padx=5)
        up_btn.bind("<Enter>", lambda e: up_btn.config(bg="#3A6C5B"))
        up_btn.bind("<Leave>", lambda e: up_btn.config(bg="#4A7C6B"))
        
        # Botón bajar
        down_btn = tk.Button(
            scroll_buttons_frame,
            text="▼ Bajar",
            command=lambda: canvas.yview_scroll(3, "units"),
            font=("Helvetica", 10, "bold"),
            bg="#4A7C6B",
            fg=self.text_light,
            activebackground="#3A6C5B",
            relief="flat",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        down_btn.pack(side="left", padx=5)
        down_btn.bind("<Enter>", lambda e: down_btn.config(bg="#3A6C5B"))
        down_btn.bind("<Leave>", lambda e: down_btn.config(bg="#4A7C6B"))
        
        # Botón volver
        back_btn = tk.Button(
            nav_frame,
            text="← Volver",
            command=self.show_main_screen,
            font=("Helvetica", 12, "bold"),
            bg=self.bg_primary,
            fg=self.text_light,
            activebackground="#1F4538",
            relief="flat",
            bd=0,
            padx=30,
            pady=12,
            cursor="hand2"
        )
        back_btn.pack(pady=5)
    
    def show_word_detail(self, palabra):
        """Pantalla de Detalle de Palabra"""
        self.clear_frame()
        
        # Header
        self.create_gradient_header(self.main_frame, "Detalle")
        
        # Contenedor con scroll
        main_container = tk.Frame(self.main_frame, bg=self.bg_secondary)
        main_container.pack(fill="both", expand=True)
        
        canvas = tk.Canvas(
            main_container,
            bg=self.bg_secondary,
            highlightthickness=0,
            bd=0
        )
        
        scrollbar = ttk.Scrollbar(
            main_container,
            orient="vertical",
            command=canvas.yview
        )
        
        content = tk.Frame(canvas, bg=self.bg_secondary)
        
        content.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=content, anchor="nw", width=340)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Tarjeta principal
        card = tk.Frame(content, bg=self.card_bg, relief="solid", bd=1)
        card.pack(fill="x", padx=20, pady=20)
        
        # Palabra en Kakachukua
        word_frame = tk.Frame(card, bg=self.bg_primary)
        word_frame.pack(fill="x")
        
        word_label = tk.Label(
            word_frame,
            text=palabra["kakachukua"],
            font=("Helvetica", 28, "bold"),
            bg=self.bg_primary,
            fg=self.text_light,
            pady=25
        )
        word_label.pack()
        
        # Traducción
        trans_frame = tk.Frame(card, bg=self.card_bg)
        trans_frame.pack(fill="x", padx=20, pady=20)
        
        trans_title = tk.Label(
            trans_frame,
            text="Traducción:",
            font=("Helvetica", 12, "bold"),
            bg=self.card_bg,
            fg=self.accent_color,
            anchor="w"
        )
        trans_title.pack(anchor="w", pady=(0, 5))
        
        trans_text = tk.Label(
            trans_frame,
            text=palabra["traduccion"],
            font=("Helvetica", 18),
            bg=self.card_bg,
            fg=self.text_dark,
            anchor="w",
            wraplength=280,
            justify="left"
        )
        trans_text.pack(anchor="w")
        
        # Mensaje de audio
        self.audio_label = tk.Label(
            content,
            text="",
            font=("Helvetica", 10, "italic"),
            bg=self.bg_secondary,
            fg=self.accent_color
        )
        self.audio_label.pack(pady=10)
        
        # Botón de audio
        audio_btn = tk.Button(
            content,
            text="🔊 Reproducir Audio",
            command=lambda: self.simulate_audio(palabra["kakachukua"]),
            font=("Helvetica", 13, "bold"),
            bg=self.accent_color,
            fg=self.text_light,
            activebackground=self.accent_hover,
            relief="flat",
            bd=0,
            padx=30,
            pady=15,
            cursor="hand2"
        )
        audio_btn.pack(padx=20, pady=10, fill="x")
        audio_btn.bind("<Enter>", lambda e: audio_btn.config(bg=self.accent_hover))
        audio_btn.bind("<Leave>", lambda e: audio_btn.config(bg=self.accent_color))
        
        # Botón volver
        back_btn = tk.Button(
            content,
            text="← Volver al Vocabulario",
            command=self.show_vocabulary_list,
            font=("Helvetica", 12, "bold"),
            bg=self.bg_primary,
            fg=self.text_light,
            activebackground="#1F4538",
            relief="flat",
            bd=0,
            padx=30,
            pady=12,
            cursor="hand2"
        )
        back_btn.pack(padx=20, pady=20, fill="x")
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Habilitar scroll con mouse
        self.bind_mouse_scroll(canvas)
        
        self.root.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
    
    def simulate_audio(self, palabra):
        """Simula reproducción de audio"""
        self.audio_label.config(text=f"♪ Reproduciendo: {palabra}")
        print(f"🔊 Audio: {palabra}")
        self.root.after(3000, lambda: self.audio_label.config(text=""))
    
    def show_about_screen(self):
        """Pantalla Acerca de"""
        self.clear_frame()
        
        # Header
        self.create_gradient_header(self.main_frame, "Acerca de")
        
        # Contenedor principal
        main_container = tk.Frame(self.main_frame, bg=self.bg_secondary)
        main_container.pack(fill="both", expand=True)
        
        canvas = tk.Canvas(
            main_container,
            bg=self.bg_secondary,
            highlightthickness=0,
            bd=0
        )
        
        scrollbar = ttk.Scrollbar(
            main_container,
            orient="vertical",
            command=canvas.yview
        )
        
        scrollable_frame = tk.Frame(canvas, bg=self.bg_secondary)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=340)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Contenido
        content_card = tk.Frame(scrollable_frame, bg=self.card_bg)
        content_card.pack(fill="both", padx=15, pady=15)
        
        sections = [
            ("📱 Anchaye Kakachukua", 
             "Aplicación móvil educativa para la preservación y enseñanza de la lengua indígena Kankuama (Kakachukua)."),
            
            ("🎯 Justificación",
             "La lengua Kakachukua enfrenta riesgo de desaparición. Esta aplicación integra tecnología con pedagogía innovadora para preservar la lengua ancestral."),
            
            ("✨ Objetivos",
             "• Preservar la lengua ancestral Kankuama\n• Facilitar aprendizaje intergeneracional\n• Integrar contenidos validados\n• Funcionalidades offline"),
            
            ("👨‍💻 Desarrollo",
             "Proyecto de grado\nIngeniería de Software\nUniversidad De La Salle\nBogotá, 2025\n\nDesarrollador:\nAngel Vasquez Sequeda"),
            
            ("🙏 Agradecimientos",
             "A la comunidad Kankuama y sus sabedores por compartir su conocimiento ancestral.")
        ]
        
        for title, text in sections:
            section_frame = tk.Frame(content_card, bg=self.card_bg)
            section_frame.pack(fill="x", padx=15, pady=12)
            
            title_label = tk.Label(
                section_frame,
                text=title,
                font=("Helvetica", 13, "bold"),
                bg=self.card_bg,
                fg=self.accent_color,
                anchor="w"
            )
            title_label.pack(anchor="w", pady=(0, 8))
            
            text_label = tk.Label(
                section_frame,
                text=text,
                font=("Helvetica", 10),
                bg=self.card_bg,
                fg=self.text_dark,
                anchor="w",
                justify="left",
                wraplength=280
            )
            text_label.pack(anchor="w")
            
            if title != sections[-1][0]:
                sep = tk.Frame(section_frame, height=1, bg="#E0E0E0")
                sep.pack(fill="x", pady=10)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Habilitar scroll con mouse
        self.bind_mouse_scroll(canvas)
        
        self.root.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox("all"))
        
        # Frame para botones de navegación y volver
        nav_frame = tk.Frame(self.main_frame, bg=self.bg_secondary)
        nav_frame.pack(fill="x", pady=10)
        
        # Botones de scroll manual
        scroll_buttons_frame = tk.Frame(nav_frame, bg=self.bg_secondary)
        scroll_buttons_frame.pack(pady=5)
        
        # Botón subir
        up_btn = tk.Button(
            scroll_buttons_frame,
            text="▲ Subir",
            command=lambda: canvas.yview_scroll(-3, "units"),
            font=("Helvetica", 10, "bold"),
            bg="#4A7C6B",
            fg=self.text_light,
            activebackground="#3A6C5B",
            relief="flat",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        up_btn.pack(side="left", padx=5)
        up_btn.bind("<Enter>", lambda e: up_btn.config(bg="#3A6C5B"))
        up_btn.bind("<Leave>", lambda e: up_btn.config(bg="#4A7C6B"))
        
        # Botón bajar
        down_btn = tk.Button(
            scroll_buttons_frame,
            text="▼ Bajar",
            command=lambda: canvas.yview_scroll(3, "units"),
            font=("Helvetica", 10, "bold"),
            bg="#4A7C6B",
            fg=self.text_light,
            activebackground="#3A6C5B",
            relief="flat",
            bd=0,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        down_btn.pack(side="left", padx=5)
        down_btn.bind("<Enter>", lambda e: down_btn.config(bg="#3A6C5B"))
        down_btn.bind("<Leave>", lambda e: down_btn.config(bg="#4A7C6B"))
        
        # Botón volver
        back_btn = tk.Button(
            nav_frame,
            text="← Volver",
            command=self.show_main_screen,
            font=("Helvetica", 12, "bold"),
            bg=self.bg_primary,
            fg=self.text_light,
            activebackground="#1F4538",
            relief="flat",
            bd=0,
            padx=30,
            pady=12,
            cursor="hand2"
        )
        back_btn.pack(pady=5)


def main():
    """Función principal"""
    root = tk.Tk()
    app = AnchaYeKakachuaApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()