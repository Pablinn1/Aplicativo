import flet as ft

# --- Configurações de Preço ---
PRECO_M = 19.90
PRECO_G = 27.90
PRECO_CREMOSO = 21.90
PRECO_REFRI_200ML = 3.99
PRECO_REFRI_1L_COCA = 10.99
PRECO_REFRI_1L = 8.99
PRECO_AGUA = 2.99


def main(page: ft.Page):
    page.title = "Controle de Pedidos"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.padding = 20
    page.scroll = "adaptive"
    page.theme_mode = ft.ThemeMode.DARK

    # --- CONFIGURAÇÃO DE ESTILO ---
    ESTILO_INPUTS = {
        "keyboard_type": ft.KeyboardType.NUMBER,
        "hint_text": "0",
        "label_style": ft.TextStyle(color="white"),
        "border_color": "orange",
        "cursor_color": "white"
    }

    # --- Elementos da Interface (Inputs) ---
    input_medio = ft.TextField(label="Qtd. Chapa Médio", **ESTILO_INPUTS)
    input_grande = ft.TextField(label="Qtd. Chapa Grande", **ESTILO_INPUTS)
    input_cremoso = ft.TextField(label="Qtd. Cremoso", **ESTILO_INPUTS)
    input_refri_1l_coca = ft.TextField(
        label="Refri (1L) Coca/S.Geraldo", **ESTILO_INPUTS)
    input_refri_1l = ft.TextField(label="Refri (1L) Outros", **ESTILO_INPUTS)
    input_refri_200ml = ft.TextField(
        label="Qtd. Refri (200ml)", **ESTILO_INPUTS)
    input_agua = ft.TextField(label="Qtd. Água S/Gás", **ESTILO_INPUTS)

    # --- Elementos de Resultado (AGORA É UMA COLUNA) ---
    # Mudamos de ft.Text para ft.Column para poder empilhar linhas organizadas
    texto_detalhes = ft.Column(spacing=5)

    texto_total_grande = ft.Text(
        value="R$ 0.00", size=40, weight="bold", color="green")

    # --- A Lógica ---
    def calcular_pedido(e):
        try:
            # 1. Captura os valores (com proteção contra campo vazio)
            qtd_m = int(input_medio.value) if input_medio.value else 0
            qtd_g = int(input_grande.value) if input_grande.value else 0
            qtd_c = int(input_cremoso.value) if input_cremoso.value else 0
            qtd_refri_200ml = int(
                input_refri_200ml.value) if input_refri_200ml.value else 0
            qtd_refri_1l_coca = int(
                input_refri_1l_coca.value) if input_refri_1l_coca.value else 0
            qtd_refri_1l = int(
                input_refri_1l.value) if input_refri_1l.value else 0
            qtd_agua = int(input_agua.value) if input_agua.value else 0

            # 2. Cálculos Matemáticos
            fat_medio = qtd_m * PRECO_M
            fat_grande = qtd_g * PRECO_G
            fat_cremoso = qtd_c * PRECO_CREMOSO
            fat_refri_200ml = qtd_refri_200ml * PRECO_REFRI_200ML
            fat_refri_1l_coca = qtd_refri_1l_coca * PRECO_REFRI_1L_COCA
            fat_refri_1l = qtd_refri_1l * PRECO_REFRI_1L
            fat_agua = qtd_agua * PRECO_AGUA

            total = fat_grande + fat_cremoso + fat_medio + \
                fat_refri_200ml + fat_refri_1l_coca + fat_refri_1l + fat_agua

            # 3. Atualiza a Lista Visual (O Pulo do Gato para alinhar)
            texto_detalhes.controls = []  # Limpa a lista anterior

            # Função auxiliar interna para criar uma linha bonitinha
            # ATUALIZAÇÃO: Agora aceita o 'preco_unit' para exibir
            def adicionar_linha(nome, preco_unit, valor_total, quantidade):
                if quantidade > 0:
                    texto_detalhes.controls.append(
                        ft.Row(
                            controls=[
                                # Nome com expand=True empurra o resto para a direita
                                # Exibe: Nome (R$ PreçoUnit)
                                ft.Text(f"{nome} (R$ {preco_unit:.2f})",
                                        expand=True, color="white"),
                                ft.Text(f"x{quantidade}", color="grey"),
                                ft.Text(f"R$ {valor_total:.2f}",
                                        weight="bold", color="white"),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        )
                    )

            # Adiciona apenas quem foi comprado (passando o preço unitário agora)
            adicionar_linha("M. na Chapa (M)", PRECO_M, fat_medio, qtd_m)
            adicionar_linha("M. na Chapa (G)",
                            PRECO_G, fat_grande, qtd_g)
            adicionar_linha("M. Cremoso",
                            PRECO_CREMOSO, fat_cremoso, qtd_c)
            adicionar_linha("Refri 1L (Coca/S.Geraldo)",
                            PRECO_REFRI_1L_COCA, fat_refri_1l_coca, qtd_refri_1l_coca)
            adicionar_linha("Refri 1L (Outros)",
                            PRECO_REFRI_1L, fat_refri_1l, qtd_refri_1l)
            adicionar_linha("Refri (200ml)", PRECO_REFRI_200ML,
                            fat_refri_200ml, qtd_refri_200ml)
            adicionar_linha("Água S/Gás", PRECO_AGUA, fat_agua, qtd_agua)

            # Se não comprou nada, mostra aviso
            if total == 0:
                texto_detalhes.controls.append(
                    ft.Text("Nenhum item selecionado", color="grey", italic=True))

            texto_total_grande.value = f"R$ {total:.2f}"
            page.update()

        except ValueError:
            # Tratamento de Erro simples
            texto_total_grande.value = "ERRO"
            page.update()

    def limpar_campos(e):
        input_medio.value = ""
        input_grande.value = ""
        input_cremoso.value = ""
        input_refri_1l_coca.value = ""
        input_refri_1l.value = ""
        input_refri_200ml.value = ""
        input_agua.value = ""

        texto_detalhes.controls = []  # Limpa a lista de linhas
        texto_total_grande.value = "R$ 0.00"

        input_medio.focus()
        page.update()

    # Botões
    btn_calcular = ft.ElevatedButton(
        text="CALCULAR",
        on_click=calcular_pedido,
        height=50,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10))
    )

    btn_limpar = ft.ElevatedButton(
        text="LIMPAR",
        on_click=limpar_campos,
        height=50,
        color="white",
        bgcolor="red",
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10))
    )

   # --- Disposição dos Botões ---
    botoes_row = ft.Row( 
        [
            ft.Container(btn_limpar, expand=True),
            ft.Container(btn_calcular, expand=True)

        ],
        spacing=10
    )

    # --- Montagem da Tela ---
    page.add(
        ft.Text("Novo Pedido", size=25, weight="bold", color="orange"),
        input_medio,
        input_grande,
        input_cremoso,
        input_refri_1l_coca,
        input_refri_1l,
        input_refri_200ml,
        input_agua,
        ft.Divider(),
        botoes_row,
        ft.Divider(),
        ft.Text("Detalhamento:", weight="bold", size=20),
        texto_detalhes,  # Agora aqui entra a Coluna Dinâmica
        ft.Divider(),
        ft.Text("TOTAL A PAGAR:", size=20),
        texto_total_grande,
        ft.Container(height=50)
    )


ft.app(target=main)
