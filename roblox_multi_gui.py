#!/usr/bin/env python3
"""
Roblox Multi-Instância GUI
Uma interface gráfica moderna para permitir múltiplas instâncias do Roblox
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import ctypes
from ctypes import wintypes
import sys
import os

class RobloxMultiGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.mutex_handle = None
        self.is_active = False
        
        # Configuração da janela principal
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        """Configura a janela principal"""
        self.root.title("Roblox Multi-Instância")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        
        # Centralizar a janela na tela
        self.center_window()
        
        # Configurar o ícone (se disponível)
        try:
            self.root.iconbitmap("roblox_icon.ico")
        except:
            pass  # Ignora se o ícone não estiver disponível
            
        # Configurar o fechamento da janela
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Configurar estilo
        self.setup_style()
        
    def center_window(self):
        """Centraliza a janela na tela"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        
    def setup_style(self):
        """Configura o estilo visual da aplicação"""
        style = ttk.Style()
        
        # Configurar tema
        style.theme_use('clam')
        
        # Configurar cores personalizadas
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 16, 'bold'),
                       foreground='#2c3e50')
        
        style.configure('Status.TLabel',
                       font=('Segoe UI', 10),
                       foreground='#7f8c8d')
        
        style.configure('Active.TLabel',
                       font=('Segoe UI', 10, 'bold'),
                       foreground='#27ae60')
        
        style.configure('Inactive.TLabel',
                       font=('Segoe UI', 10),
                       foreground='#e74c3c')
        
        style.configure('Action.TButton',
                       font=('Segoe UI', 12, 'bold'),
                       padding=(20, 10))
        
        style.configure('Exit.TButton',
                       font=('Segoe UI', 10),
                       padding=(15, 5))
        
    def create_widgets(self):
        """Cria todos os widgets da interface"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        title_label = ttk.Label(main_frame, 
                               text="🎮 Roblox Multi-Instância", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Área de status
        status_frame = ttk.LabelFrame(main_frame, text="Status", padding="15")
        status_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        self.status_label = ttk.Label(status_frame, 
                                     text="🔴 Desativado", 
                                     style='Inactive.TLabel')
        self.status_label.grid(row=0, column=0, sticky=tk.W)
        
        self.status_description = ttk.Label(status_frame,
                                           text="Clique em 'Ativar' para permitir múltiplas instâncias do Roblox",
                                           style='Status.TLabel',
                                           wraplength=350)
        self.status_description.grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        # Botão principal de ação
        self.action_button = ttk.Button(main_frame,
                                       text="🚀 Ativar Multi-Instância",
                                       style='Action.TButton',
                                       command=self.toggle_multi_instance)
        self.action_button.grid(row=2, column=0, columnspan=2, pady=(0, 20))
        
        # Área de informações
        info_frame = ttk.LabelFrame(main_frame, text="Informações", padding="15")
        info_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        info_text = ("ℹ️ Mantenha esta janela aberta enquanto usar múltiplas instâncias.\n"
                    "⚠️ Fechar esta janela desativará o recurso e pode encerrar\n"
                    "    instâncias adicionais do Roblox.")
        
        info_label = ttk.Label(info_frame,
                              text=info_text,
                              style='Status.TLabel',
                              justify=tk.LEFT)
        info_label.grid(row=0, column=0, sticky=tk.W)
        
        # Botão de sair
        exit_button = ttk.Button(main_frame,
                                text="❌ Sair",
                                style='Exit.TButton',
                                command=self.on_closing)
        exit_button.grid(row=4, column=0, columnspan=2)
        
        # Configurar redimensionamento
        main_frame.columnconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
    def create_mutex(self):
        """Cria o mutex do Roblox"""
        try:
            # Definir constantes do Windows
            MUTEX_ALL_ACCESS = 0x1F0001
            
            # Carregar kernel32.dll
            kernel32 = ctypes.windll.kernel32
            
            # Criar o mutex
            self.mutex_handle = kernel32.CreateMutexW(
                None,  # lpMutexAttributes
                True,  # bInitialOwner
                "ROBLOX_singletonMutex"  # lpName
            )
            
            if self.mutex_handle:
                return True
            else:
                return False
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar mutex: {str(e)}")
            return False
    
    def release_mutex(self):
        """Libera o mutex do Roblox"""
        if self.mutex_handle:
            try:
                kernel32 = ctypes.windll.kernel32
                kernel32.CloseHandle(self.mutex_handle)
                self.mutex_handle = None
                return True
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao liberar mutex: {str(e)}")
                return False
        return True
    
    def toggle_multi_instance(self):
        """Alterna entre ativar/desativar multi-instância"""
        if not self.is_active:
            # Ativar multi-instância
            if self.create_mutex():
                self.is_active = True
                self.update_ui_active()
                messagebox.showinfo("Sucesso", 
                                   "Multi-instância ativada com sucesso!\n\n"
                                   "Agora você pode abrir múltiplas instâncias do Roblox.")
            else:
                messagebox.showerror("Erro", 
                                   "Falha ao ativar multi-instância.\n"
                                   "Verifique se você tem permissões adequadas.")
        else:
            # Desativar multi-instância
            if self.release_mutex():
                self.is_active = False
                self.update_ui_inactive()
                messagebox.showinfo("Desativado", 
                                   "Multi-instância desativada.\n\n"
                                   "O Roblox voltará ao comportamento padrão.")
    
    def update_ui_active(self):
        """Atualiza a interface para o estado ativo"""
        self.status_label.config(text="🟢 Ativado", style='Active.TLabel')
        self.status_description.config(text="Múltiplas instâncias do Roblox estão permitidas")
        self.action_button.config(text="🛑 Desativar Multi-Instância")
    
    def update_ui_inactive(self):
        """Atualiza a interface para o estado inativo"""
        self.status_label.config(text="🔴 Desativado", style='Inactive.TLabel')
        self.status_description.config(text="Clique em 'Ativar' para permitir múltiplas instâncias do Roblox")
        self.action_button.config(text="🚀 Ativar Multi-Instância")
    
    def on_closing(self):
        """Manipula o fechamento da janela"""
        if self.is_active:
            result = messagebox.askyesno("Confirmar Saída", 
                                       "O multi-instância está ativo.\n\n"
                                       "Deseja realmente sair?\n"
                                       "Isso pode encerrar instâncias adicionais do Roblox.")
            if result:
                self.release_mutex()
                self.root.destroy()
        else:
            self.root.destroy()
    
    def run(self):
        """Inicia a aplicação"""
        self.root.mainloop()

def main():
    """Função principal"""
    # Verificar se está rodando no Windows
    if sys.platform != "win32":
        print("Este aplicativo funciona apenas no Windows.")
        return
    
    # Criar e executar a aplicação
    app = RobloxMultiGUI()
    app.run()

if __name__ == "__main__":
    main()
