import tkinter as tk
import subprocess
import sys

class LabirentMenu:
    def __init__(self):
        self.pencere = tk.Tk()
        self.pencere.title("MazeMind-AI - Menü")
        self.pencere.geometry("500x400")
        self.pencere.resizable(False, False)
        self.pencere.configure(bg='#2c3e50')
        
        # Başlık
        baslik = tk.Label(
            self.pencere, 
            text="🤖 MAZEMIND-AI", 
            font=("Arial", 24, "bold"),
            fg="white",
            bg='#2c3e50'
        )
        baslik.pack(pady=30)
        
        # Alt başlık
        alt_baslik = tk.Label(
            self.pencere,
            text="Yapay Zeka Sizi Analiz Ediyor...",
            font=("Arial", 12),
            fg="#ecf0f1",
            bg='#2c3e50'
        )
        alt_baslik.pack(pady=10)
        
        # Zorluk seçimi
        zorluk_frame = tk.Frame(self.pencere, bg='#2c3e50')
        zorluk_frame.pack(pady=20)
        
        tk.Label(zorluk_frame, text="Zorluk:", 
                font=("Arial", 11), fg="white", bg='#2c3e50').pack(side=tk.LEFT, padx=10)
        
        self.zorluk = tk.StringVar(value="Orta")
        zorluk_menu = tk.OptionMenu(zorluk_frame, self.zorluk, "Kolay", "Orta", "Zor")
        zorluk_menu.config(bg='#3498db', fg='white', font=("Arial", 10))
        zorluk_menu.pack(side=tk.LEFT)
        
        # Labirent boyutu
        boyut_frame = tk.Frame(self.pencere, bg='#2c3e50')
        boyut_frame.pack(pady=10)
        
        tk.Label(boyut_frame, text="Boyut:", 
                font=("Arial", 11), fg="white", bg='#2c3e50').pack(side=tk.LEFT, padx=10)
        
        self.boyut = tk.StringVar(value="10x10")
        boyut_menu = tk.OptionMenu(boyut_frame, self.boyut, "8x8", "10x10", "12x12")
        boyut_menu.config(bg='#3498db', fg='white', font=("Arial", 10))
        boyut_menu.pack(side=tk.LEFT)
        
        # Başlat butonu
        baslat_btn = tk.Button(
            self.pencere,
            text="🎮 OYUNU BAŞLAT",
            font=("Arial", 14, "bold"),
            bg='#27ae60',
            fg='white',
            padx=30,
            pady=10,
            command=self.oyunu_baslat
        )
        baslat_btn.pack(pady=40)
        
        # Çıkış butonu
        cikis_btn = tk.Button(
            self.pencere,
            text="Çıkış",
            font=("Arial", 10),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=5,
            command=self.pencere.quit
        )
        cikis_btn.pack()
        
    def oyunu_baslat(self):
        """Pygame oyununu başlat"""
        # Ayarları al
        zorluk_degeri = {
            "Kolay": 0.3,
            "Orta": 0.5,
            "Zor": 0.7
        }[self.zorluk.get()]
        
        boyut_degeri = int(self.boyut.get().split('x')[0])
        
        # Tkinter penceresini kapat
        self.pencere.destroy()
        
        # Pygame oyununu başlat
        subprocess.run([sys.executable, "oyun_loop.py", str(zorluk_degeri), str(boyut_degeri)])

if __name__ == "__main__":
    menu = LabirentMenu()
    menu.pencere.mainloop()