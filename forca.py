import random
import tkinter as tk
from tkinter import messagebox

class JogoForca:
    def __init__(self, master):
        self.master = master
        self.master.title("Jogo da Forca")
        # Aumentei a altura para 560 para caber a forca e os botões sem apertar
        self.master.geometry("520x560")

        # Paleta Dark Moderno (mais suave que o preto puro)
        self.cor_fundo = "#ffffff"        # Branco puro
        self.cor_texto = "#0f172a"        # Azul marinho bem escuro para leitura
        self.cor_destaque = "#0284c7"     # Azul gelo intenso (título e borda ativa)
        self.cor_azul_gelo = "#e0f2fe"    # Azul gelo bem clarinho (fundo do input)
        self.cor_erro = "#e11d48"         # Vermelho rosado para erros e boneco
        self.cor_botao = "#0284c7"        # Botão azul gelo
        self.cor_texto_botao = "#ffffff"

        self.master.configure(bg=self.cor_fundo)
        
        self.palavra = self.escolher_palavra()
        self.letras_erradas = []
        self.letras_corretas = []
        self.tentativas_maximas = 5

        # Título
        self.titulo_label = tk.Label(
            master, 
            text="JOGO DA FORCA", 
            font=("Segoe UI", 18, "bold"),
            bg=self.cor_fundo, 
            fg=self.cor_destaque
        )
        self.titulo_label.pack(pady=(20, 5))

        # Área de desenho da forca e do boneco (Canvas)
        self.canvas = tk.Canvas(
            master, 
            width=160, 
            height=150, 
            bg=self.cor_fundo, 
            highlightthickness=0
        )
        self.canvas.pack(pady=5)
        self.desenhar_forca()

        # Contador de tentativas
        self.vidas_label = tk.Label(
            master,
            text=f"Tentativas restantes: {self.tentativas_maximas}",
            font=("Segoe UI", 11),
            bg=self.cor_fundo,
            fg=self.cor_texto
        )
        self.vidas_label.pack(pady=5)
        
        # Palavra oculta
        self.palavra_label = tk.Label(
            master, 
            text=self.mostrar_palavra(), 
            font=("Consolas", 24, "bold"),
            bg=self.cor_fundo,
            fg=self.cor_texto,
            padx=20,
            pady=10
        )
        self.palavra_label.pack(pady=10)
        
        # Letras Erradas
        self.letras_erradas_label = tk.Label(
            master, 
            text="Letras Erradas: ", 
            font=("Segoe UI", 11, "bold"),
            bg=self.cor_fundo,
            fg=self.cor_erro
        )
        self.letras_erradas_label.pack(pady=5)
        
        # Campo de Entrada (Entry)
        self.palpite_entry = tk.Entry(
            master,
            font=("Consolas", 18, "bold"),
            bg="#282d37",
            fg=self.cor_texto,
            insertbackground=self.cor_texto,
            justify="center",
            width=4,
            relief="flat",
            highlightthickness=2,
            highlightbackground="#475569",
            highlightcolor=self.cor_destaque
        )
        self.palpite_entry.pack(pady=12, ipady=6)
        self.palpite_entry.focus()
        
        # Permite enviar o palpite apertando a tecla Enter
        self.palpite_entry.bind("<Return>", lambda event: self.verificar_palpite())
        
        # Botão Palpitar
        self.palpite_button = tk.Button(
            master, 
            text="PALPITAR", 
            font=("Segoe UI", 11, "bold"),
            bg=self.cor_botao,
            fg=self.cor_texto_botao,
            activebackground="#7dd3fc",
            activeforeground=self.cor_texto_botao,
            relief="flat",
            padx=20,
            pady=8,
            command=self.verificar_palpite
        )
        self.palpite_button.pack(pady=10)

    def desenhar_forca(self):
        self.canvas.delete("all")
        erros = len(self.letras_erradas)
        cor_madeira = self.cor_texto
        cor_boneco = self.cor_erro

        # Estrutura fixa da forca
        self.canvas.create_line(20, 140, 100, 140, fill=cor_madeira, width=3) # Base
        self.canvas.create_line(50, 140, 50, 20, fill=cor_madeira, width=3)   # Poste
        self.canvas.create_line(50, 20, 110, 20, fill=cor_madeira, width=3)   # Topo
        self.canvas.create_line(110, 20, 110, 35, fill=cor_madeira, width=2)  # Corda

        # Partes do boneco que aparecem a cada erro
        if erros >= 1: # Cabeça
            self.canvas.create_oval(97, 35, 123, 61, outline=cor_boneco, width=3)
        if erros >= 2: # Tronco
            self.canvas.create_line(110, 61, 110, 100, fill=cor_boneco, width=3)
        if erros >= 3: # Braço esquerdo
            self.canvas.create_line(110, 70, 90, 90, fill=cor_boneco, width=3)
        if erros >= 4: # Braço direito
            self.canvas.create_line(110, 70, 130, 90, fill=cor_boneco, width=3)
        if erros >= 5: # Pernas
            self.canvas.create_line(110, 100, 95, 125, fill=cor_boneco, width=3)
            self.canvas.create_line(110, 100, 125, 125, fill=cor_boneco, width=3)

    def escolher_palavra(self):
        palavras = ["Futebol", "Programador", "Abacaxi"]
        return random.choice(palavras).lower()

    def mostrar_palavra(self):
        palavra_oculta = ""
        for letra in self.palavra:
            if letra in self.letras_corretas:
                palavra_oculta += letra.upper() + " "
            else:
                palavra_oculta += "_ "
        return palavra_oculta.strip()

    def verificar_palpite(self):
        palpite = self.palpite_entry.get().lower()
        self.palpite_entry.delete(0, tk.END)
        
        if palpite.isalpha() and len(palpite) == 1:
            if palpite in self.palavra:
                if palpite not in self.letras_corretas:
                    self.letras_corretas.append(palpite)
            else:
                if palpite not in self.letras_erradas:
                    self.letras_erradas.append(palpite)
            
            self.atualizar_interface()
            self.verificar_fim_de_jogo()
        else:
            messagebox.showwarning("ERRO", "Digite apenas uma letra válida do alfabeto!")

    def atualizar_interface(self):
        self.palavra_label.config(text=self.mostrar_palavra())
        self.letras_erradas_label.config(text="Letras Erradas: " + ", ".join(self.letras_erradas).upper())
        
        restantes = self.tentativas_maximas - len(self.letras_erradas)
        self.vidas_label.config(text=f"Tentativas restantes: {restantes}")
        
        # Atualiza o desenho do boneco na tela
        self.desenhar_forca()

    def verificar_fim_de_jogo(self):
        if self.mostrar_palavra().replace(" ", "").lower() == self.palavra:
            messagebox.showinfo("Parabéns!", f"Você acertou a palavra: {self.palavra.upper()}")
            self.resetar_jogo()
        elif len(self.letras_erradas) >= self.tentativas_maximas:
            messagebox.showinfo("Fim de Jogo", f"Você perdeu! A palavra era: {self.palavra.upper()}")
            self.resetar_jogo()

    def resetar_jogo(self):
        self.palavra = self.escolher_palavra()
        self.letras_erradas = []
        self.letras_corretas = []
        self.atualizar_interface()

if __name__ == "__main__":
    root = tk.Tk()
    jogo = JogoForca(root)
    root.mainloop()
