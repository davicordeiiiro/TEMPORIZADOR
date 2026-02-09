import tkinter as tk
from tkinter import messagebox
import time

class TemporizadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Meu Temporizador 2026")
        self.root.geometry("300x250")

        # Variável para controlar o tempo
        self.tempo_restante = 0
        self.rodando = False

        # --- Elementos da Interface ---
        self.label_instrucao = tk.Label(root, text="Digite os segundos:", font=("Arial", 10))
        self.label_instrucao.pack(pady=10)

        self.entrada = tk.Entry(root, font=("Arial", 14), justify='center')
        self.entrada.pack(pady=5)

        self.label_relogio = tk.Label(root, text="00:00", font=("Arial", 30, "bold"))
        self.label_relogio.pack(pady=20)

        self.botao_iniciar = tk.Button(root, text="Iniciar", command=self.iniciar_contagem, bg="green", fg="white")
        self.botao_iniciar.pack(side="left", padx=40)

        self.botao_parar = tk.Button(root, text="Parar", command=self.parar_contagem, bg="red", fg="white")
        self.botao_parar.pack(side="right", padx=40)

    def atualizar_interface(self):
        if self.rodando and self.tempo_restante > 0:
            mins, segs = divmod(self.tempo_restante, 60)
            formato = f'{mins:02d}:{segs:02d}'
            self.label_relogio.config(text=formato)
            
            self.tempo_restante -= 1
            # O 'after' substitui o time.sleep para não travar a janela
            self.root.after(1000, self.atualizar_interface)
        elif self.tempo_restante == 0 and self.rodando:
            self.label_relogio.config(text="00:00")
            self.rodando = False
            messagebox.showinfo("Fim", "O tempo acabou!")

    def iniciar_contagem(self):
        if not self.rodando:
            try:
                self.tempo_restante = int(self.entrada.get())
                self.rodando = True
                self.atualizar_interface()
            except ValueError:
                messagebox.showerror("Erro", "Por favor, digite um número válido")

    def parar_contagem(self):
        self.rodando = False

# Iniciar o aplicativo
janela = tk.Tk()
app = TemporizadorApp(janela)
janela.mainloop()