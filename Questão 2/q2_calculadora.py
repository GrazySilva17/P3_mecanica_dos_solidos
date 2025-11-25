import customtkinter as ctk


cor_fundo = "#0A2342"        
cor_quadro = "#1E3A5F"       
cor_titulo = "#FFD700"       
cor_texto = "#E0E0E0"        
cor_botao = "#8B2F2F"         
cor_hover = "#641E16"         


# Janela principal
janela = ctk.CTk()
janela.title("Calculadora de Deflexão")
janela.geometry('470x660')
janela.configure(fg_color=cor_fundo)

# Dividindo a janela 
quadro_superior = ctk.CTkFrame(janela, width=400, height=90, corner_radius=15, fg_color=cor_quadro)
quadro_superior.grid(row=0, column=0, sticky='nsew', padx=20, pady=20)

quadro_inferior = ctk.CTkFrame(janela, width=400, height=400, corner_radius=15, fg_color=cor_quadro)
quadro_inferior.grid(row=1, column=0, sticky='nsew', padx=20, pady=20)

# Configurando o quadro superior
nome_app = ctk.CTkLabel(quadro_superior, text='Calculadora de Deflexão', text_color=cor_titulo,
                        anchor='center', font=('Helvetica', 28, 'bold'))
nome_app.place(x=0, y=25, relwidth=1)

# Variáveis de unidade

unidade_P = ctk.StringVar(value="N")
unidade_L = ctk.StringVar(value="m")
unidade_A = ctk.StringVar(value="m")   
unidade_E = ctk.StringVar(value="Pa")
unidade_I = ctk.StringVar(value="m4")


# Função para calcular a deflexão no ponto C
def calcular():
    try:
        P = float(e_P.get())
        L = float(e_L.get())
        A = float(e_A.get()) 
        E = float(e_E.get())
        I = float(e_I.get())

        
        if unidade_P.get() == "kN":
            P *= 1000    

        
        if unidade_L.get() == "cm":
            L /= 100
        elif unidade_L.get() == "mm":
            L /= 1000

        
        if unidade_A.get() == "cm":
            A /= 100
        elif unidade_A.get() == "mm":
            A /= 1000


       
        if unidade_E.get() == "kPa":
            E *= 1e3
        elif unidade_E.get() == "MPa":
            E *= 1e6
        elif unidade_E.get() == "GPa":
            E *= 1e9

       
        if unidade_I.get() == "mm4":
            I *= 1e-12

        
        b = L - A

        # Fórmula da deflexão no ponto C
        y_C = (P * (b * A**3 + b**3 * A - (L**2) * A * b)) / (6 * E * I * L)

        
        y_C_mm = y_C * 1000

        l_resultado.configure(
            text=f"y_C = {y_C_mm:.4f} mm",
            font=("Consolas", 22, "bold"),
            text_color=cor_titulo
        )

    except ValueError:
        l_resultado.configure(text="Erro", text_color="red")
        l_texto_resultado.configure(text="Por favor, preencha todos os campos corretamente.")

# Configurando o quadro inferior

# Carga P
l_P = ctk.CTkLabel(quadro_inferior, text='Carga concentrada (P):', text_color=cor_texto, font=('Helvetica', 14))
l_P.grid(row=0, column=0, sticky='w', padx=15, pady=10)
e_P = ctk.CTkEntry(quadro_inferior, width=120, font=('Helvetica', 16), justify='center', corner_radius=12)
e_P.grid(row=0, column=1, padx=10)
menu_P = ctk.CTkOptionMenu(quadro_inferior, values=["N", "kN"], variable=unidade_P, width=60, font=('Helvetica', 14),
                           fg_color=cor_botao, button_color=cor_titulo, button_hover_color=cor_hover)
menu_P.grid(row=0, column=2, padx=10)

# Comprimento L
l_L = ctk.CTkLabel(quadro_inferior, text='Comprimento da viga (L):', text_color=cor_texto, font=('Helvetica', 14))
l_L.grid(row=1, column=0, sticky='w', padx=15, pady=10)
e_L = ctk.CTkEntry(quadro_inferior, width=120, font=('Helvetica', 16), justify='center', corner_radius=12)
e_L.grid(row=1, column=1, padx=10)
menu_L = ctk.CTkOptionMenu(quadro_inferior, values=["m", "cm", "mm"], variable=unidade_L, width=60, font=('Helvetica', 14),
                           fg_color=cor_botao, button_color=cor_titulo, button_hover_color=cor_hover)
menu_L.grid(row=1, column=2, padx=10)


# Posição a
l_A = ctk.CTkLabel(quadro_inferior, text='Posição a (a):', text_color=cor_texto, font=('Helvetica', 14))
l_A.grid(row=2, column=0, sticky='w', padx=15, pady=10)

e_A = ctk.CTkEntry(quadro_inferior, width=120, font=('Helvetica', 16), justify='center', corner_radius=12)
e_A.grid(row=2, column=1, padx=10)

menu_A = ctk.CTkOptionMenu(
    quadro_inferior,
    values=["m", "cm", "mm"],
    variable=unidade_A,
    width=60,
    font=('Helvetica', 14),
    fg_color=cor_botao,
    button_color=cor_titulo,
    button_hover_color=cor_hover
)
menu_A.grid(row=2, column=2, padx=10)


# Módulo de elasticidade E
l_E = ctk.CTkLabel(quadro_inferior, text='Módulo de elasticidade (E):', text_color=cor_texto, font=('Helvetica', 14))
l_E.grid(row=3, column=0, sticky='w', padx=15, pady=10)
e_E = ctk.CTkEntry(quadro_inferior, width=120, font=('Helvetica', 16), justify='center', corner_radius=12)
e_E.grid(row=3, column=1, padx=10)
menu_E = ctk.CTkOptionMenu(quadro_inferior, values=["Pa", "kPa", "MPa", "GPa"], variable=unidade_E, width=60, font=('Helvetica', 14),
                           fg_color=cor_botao, button_color=cor_titulo, button_hover_color=cor_hover)
menu_E.grid(row=3, column=2, padx=10)

# Momento de inércia I
l_I = ctk.CTkLabel(quadro_inferior, text='Momento de inércia (I):', text_color=cor_texto, font=('Helvetica', 14))
l_I.grid(row=4, column=0, sticky='w', padx=15, pady=10)
e_I = ctk.CTkEntry(quadro_inferior, width=120, font=('Helvetica', 16), justify='center', corner_radius=12)
e_I.grid(row=4, column=1, padx=10)
menu_I = ctk.CTkOptionMenu(quadro_inferior, values=["m4", "mm4"], variable=unidade_I, width=60, font=('Helvetica', 14),
                           fg_color=cor_botao, button_color=cor_titulo, button_hover_color=cor_hover)
menu_I.grid(row=4, column=2, padx=10)


# Frame do resultado
frame_resultado = ctk.CTkFrame(quadro_inferior, corner_radius=15, fg_color=cor_quadro)
frame_resultado.grid(row=5, column=0, columnspan=3, padx=15, pady=20, sticky="ew")

l_resultado = ctk.CTkLabel(frame_resultado, 
                           text='---', 
                           text_color="#FFD700", 
                           font=('Consolas', 20, 'bold'),
                           anchor='center')
l_resultado.pack(pady=10)

l_texto_resultado = ctk.CTkLabel(frame_resultado, 
                                 text='', 
                                 text_color=cor_texto, 
                                 font=('Helvetica', 14), 
                                 anchor='center')
l_texto_resultado.pack(pady=5)


# Botão Calcular
b_calcular = ctk.CTkButton(quadro_inferior, text='Calcular', width=200, height=45,
                           font=('Helvetica', 16, 'bold'),
                           fg_color=cor_botao, hover_color=cor_hover,
                           text_color=cor_texto, corner_radius=12, command=calcular)
b_calcular.grid(row=6, column=0, columnspan=3, padx=15, pady=25)

janela.mainloop()
