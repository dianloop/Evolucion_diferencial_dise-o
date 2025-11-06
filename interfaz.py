import flet as ft

try:
    from logica import ejecutar_generacion
except ImportError:
    def ejecutar_generacion(poblacion, mu, minimizar):
        return poblacion, "Simulación de texto de generación...\n"

def construir_interfaz(page: ft.Page):
    page.title = "Algoritmo Genético - Mutación Diferencial"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0f111a" 
    page.padding = 20

    PRIMARY = ft.Colors.BLUE_400
    SECONDARY = ft.Colors.CYAN_200
    BG_CARD = "#1a1d29"
    BG_TERMINAL = "#090b10"
    TEXT_MUTED = ft.Colors.GREY_400

    # parametros
    poblacion_inicial = [(-1, 2, -3), (8, 0, 2), (8, -4, -2), (10, 1, -3)]
    mu = 0.5
    max_gen = 4


    header = ft.Container(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.POLYMER, color=PRIMARY, size=40),
                ft.Column(
                    [
                        ft.Text("Mutación Diferencial", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                        ft.Text("Simulación de mecanismos evolutivos", size=14, color=TEXT_MUTED),
                    ],
                    spacing=2
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER
        ),
        margin=ft.margin.only(bottom=20)
    )


    info_card = ft.Card(
        elevation=10,
        surface_tint_color=BG_CARD,
        content=ft.Container(
            bgcolor=BG_CARD,
            border_radius=12,
            padding=20,
            content=ft.Column(
                [
                    ft.Row([ft.Icon(ft.Icons.INFO_OUTLINE, color=SECONDARY), ft.Text("Parámetros del problema", weight=ft.FontWeight.BOLD, size=16)], spacing=10),
                    ft.Divider(color=ft.Colors.WHITE10),
                    ft.ResponsiveRow([
                        ft.Column([ft.Text("Función objetivo", color=TEXT_MUTED, size=12), ft.Text("F(x, y, z) = x² + y³ + z⁴", weight=ft.FontWeight.W_500)], col={"sm": 6, "md": 3}),
                        ft.Column([ft.Text("Espacio de búsqueda", color=TEXT_MUTED, size=12), ft.Text("(-10, 10)", weight=ft.FontWeight.W_500)], col={"sm": 6, "md": 3}),
                        ft.Column([ft.Text("Constantes", color=TEXT_MUTED, size=12), ft.Text(f"μ: {mu} | Cr: 0.5", weight=ft.FontWeight.W_500)], col={"sm": 6, "md": 3}),
                        ft.Column([ft.Text("Población inicial", color=TEXT_MUTED, size=12), ft.Text(f"{len(poblacion_inicial)} individuos", weight=ft.FontWeight.W_500)], col={"sm": 6, "md": 3}),
                    ])
                ],
                spacing=10
            )
        )
    )

    modo_selector = ft.Dropdown(
        label="Objetivo",
        prefix_icon=ft.Icons.TUNE,
        options=[ft.dropdown.Option("Minimizar"), ft.dropdown.Option("Maximizar")],
        value="Minimizar",
        width=200,
        border_color=PRIMARY,
        focused_border_color=SECONDARY,
    )

    generaciones_input = ft.TextField(
        label="Generaciones (1-4)",
        prefix_icon=ft.Icons.NUMBERS,
        value="4",
        width=200,
        text_align=ft.TextAlign.CENTER,
        keyboard_type=ft.KeyboardType.NUMBER,
        border_color=PRIMARY,
        focused_border_color=SECONDARY,
    )


    terminal_status = ft.Text("Listo para iniciar...", size=12, color=TEXT_MUTED, italic=True)
    
    salida_terminal = ft.TextField(
        value="",
        multiline=True,
        read_only=True, 
        min_lines=15,
        max_lines=25,
        text_style=ft.TextStyle(font_family="Consolas", size=13, color=ft.Colors.GREEN_50),
        bgcolor=BG_TERMINAL,
        border_color=ft.Colors.TRANSPARENT,
        cursor_color=SECONDARY,
        expand=True
    )

    terminal_container = ft.Container(
        bgcolor=BG_TERMINAL,
        border_radius=10,
        border=ft.border.all(1, ft.Colors.WHITE10),
        padding=15,
        content=ft.Column([
            ft.Row([
                ft.Icon(ft.Icons.TERMINAL, color=ft.Colors.GREEN_400, size=16),
                ft.Text("Consola de Procesos", color=ft.Colors.GREEN_400, weight=ft.FontWeight.BOLD, size=14),
                ft.Container(expand=True), # Spacer
                terminal_status
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Divider(color=ft.Colors.WHITE10, height=10),
            salida_terminal
        ])
    )

    def animar_terminal(texto_estado, color_estado=TEXT_MUTED):
        terminal_status.value = texto_estado
        terminal_status.color = color_estado
        page.update()

    def ejecutar_algoritmo(e):
        animar_terminal("Ejecutando simulación...", ft.Colors.YELLOW_400)
        
        try:
            num_gen = int(generaciones_input.value)
            if not (1 <= num_gen <= max_gen):
                salida_terminal.value = "ERROR: El número de generaciones debe estar entre 1 y 4."
                animar_terminal("Error en parámetros", ft.Colors.RED_400)
                page.update()
                return
        except ValueError:
            salida_terminal.value = "ERROR: Ingresa un número válido."
            animar_terminal("Error de formato", ft.Colors.RED_400)
            page.update()
            return

        minimizar = (modo_selector.value == "Minimizar")
        
        buffer = "──────────────────────────────────────────────\n"
        buffer += f"INICIO DEL PROCESO [{modo_selector.value.upper()}]\n"
        buffer += f"Población inicial:\n   {poblacion_inicial}\n"

        poblacion = poblacion_inicial
        for gen in range(num_gen):
            buffer += f"\n╔══ GENERACIÓN {gen+1} {'═'*30}\n"
            poblacion, texto = ejecutar_generacion(poblacion, mu, minimizar)
            buffer += texto
            buffer += "\nNueva población:\n"
            for i, ind in enumerate(poblacion):
                buffer += f"   ➜ Ind {i+1}: {ind}\n"
            buffer += "──────────────────────────────────────────────\n"

        buffer += "\nPROCESO FINALIZADO CON ÉXITO.\n"
        buffer += f"Población final: {poblacion}\n"
        
        salida_terminal.value = buffer
        animar_terminal("Proceso finalizado", ft.Colors.GREEN_400)
        page.update()

    boton_run = ft.ElevatedButton(
        text="INICIAR SIMULACIÓN",
        icon=ft.Icons.ROCKET_LAUNCH,
        style=ft.ButtonStyle(
            bgcolor={"": PRIMARY, "hovered": SECONDARY},
            color={"": ft.Colors.WHITE, "hovered": BG_TERMINAL},
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
        on_click=ejecutar_algoritmo
    )


    page.add(
        ft.ListView(
            controls=[
                header,
                info_card,
                ft.Container(height=20), 
                
                ft.Container(
                    content=ft.Row(
                        [modo_selector, generaciones_input, boton_run],
                        alignment=ft.MainAxisAlignment.CENTER,
                        wrap=True, # Permite que los controles bajen si no hay espacio
                        spacing=20,
                        run_spacing=20
                    ),
                    padding=10
                ),
                ft.Container(height=10), 

                terminal_container,
            ],
            expand=True,
            padding=ft.padding.symmetric(horizontal=10, vertical=20)
        )
    )
