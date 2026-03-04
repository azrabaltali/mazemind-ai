import pygame
import sys
import random

# Renkler
SIYAH = (0, 0, 0)
BEYAZ = (255, 255, 255)
MAVI = (0, 100, 255)
YESIL = (50, 255, 50)
GRI = (100, 100, 100)
TURUNCU = (255, 150, 0)
SARI = (255, 255, 0)

# Sabitler
HUCRE_BOYUTU = 40

class OyuncuAnalizi:
    def __init__(self):
        self.hareket_gecmisi = []
        self.yon_tercihleri = {"yukari": 0, "asagi": 0, "sola": 0, "saga": 0}
        self.ziyaret_edilen_hucreler = set()
        self.toplam_adim = 0
        self.dolanma_sayisi = 0
        
    def hareket_kaydet(self, pozisyon, yon):
        self.hareket_gecmisi.append((pozisyon, yon))
        if yon:
            self.yon_tercihleri[yon] += 1
        self.toplam_adim += 1
        
        poz_key = f"{pozisyon[0]}_{pozisyon[1]}"
        if poz_key in self.ziyaret_edilen_hucreler:
            self.dolanma_sayisi += 1
        else:
            self.ziyaret_edilen_hucreler.add(poz_key)
    
    def oyuncu_profili_cikar(self):
        if self.toplam_adim < 5:
            return {"tip": "Yeni Başlayan", "renk": BEYAZ, "aciklama": "Henüz veri yok"}
        
        kesif_orani = len(self.ziyaret_edilen_hucreler) / self.toplam_adim
        
        if kesif_orani > 0.7:
            return {"tip": "Kaşif", "renk": SARI, "aciklama": "Her yeri keşfediyorsun!"}
        elif self.dolanma_sayisi < self.toplam_adim * 0.2:
            return {"tip": "Hedef Odaklı", "renk": YESIL, "aciklama": "Doğrudan hedefe!"}
        else:
            max_yon = max(self.yon_tercihleri, key=self.yon_tercihleri.get)
            max_deger = self.yon_tercihleri[max_yon]
            
            if max_deger > self.toplam_adim * 0.4:
                return {"tip": "Tutarlı", "favori_yon": max_yon, "renk": TURUNCU, 
                       "aciklama": f"Hep {max_yon} yönü!"}
            else:
                return {"tip": "Dengeli", "renk": MAVI, "aciklama": "Her şeyden biraz"}

def basit_labirent_uret(boyut=10):
    """Basit bir labirent oluştur"""
    labirent = [[1 for _ in range(boyut)] for _ in range(boyut)]
    
    # Yolları aç
    for i in range(1, boyut-1):
        for j in range(1, boyut-1):
            if random.random() > 0.3:  # %70 yol
                labirent[i][j] = 0
    
    # Başlangıç ve çıkış
    labirent[1][1] = 0
    labirent[boyut-2][boyut-2] = 2
    
    # Basit bir yol oluştur
    for i in range(1, boyut-1):
        labirent[i][1] = 0
        labirent[boyut-2][i] = 0
    
    return labirent

def oyunu_baslat(baslangic_zorluk, labirent_boyut):
    pygame.init()
    
    # Pencere boyutu
    pencere_genislik = labirent_boyut * HUCRE_BOYUTU + 300
    pencere_yukseklik = labirent_boyut * HUCRE_BOYUTU
    
    ekran = pygame.display.set_mode((pencere_genislik, pencere_yukseklik))
    pygame.display.set_caption("MazeMind-AI")
    
    saat = pygame.time.Clock()
    
    # Oyun değişkenleri
    labirent = basit_labirent_uret(labirent_boyut)
    oyuncu_konumu = [1, 1]
    
    analiz = OyuncuAnalizi()
    seviye = 1
    oyun_devam = True
    mesaj = ""
    mesaj_suresi = 0
    
    # Fontlar
    font_buyuk = pygame.font.Font(None, 48)
    font_orta = pygame.font.Font(None, 36)
    font_kucuk = pygame.font.Font(None, 24)
    
    while oyun_devam:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                oyun_devam = False
            
            if event.type == pygame.KEYDOWN:
                yeni_konum = oyuncu_konumu.copy()
                yon = ""
                
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    yeni_konum[0] -= 1
                    yon = "yukari"
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    yeni_konum[0] += 1
                    yon = "asagi"
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    yeni_konum[1] -= 1
                    yon = "sola"
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    yeni_konum[1] += 1
                    yon = "saga"
                elif event.key == pygame.K_ESCAPE:
                    oyun_devam = False
                
                # Hareket kontrolü
                if 0 <= yeni_konum[0] < labirent_boyut and 0 <= yeni_konum[1] < labirent_boyut:
                    if labirent[yeni_konum[0]][yeni_konum[1]] != 1:
                        analiz.hareket_kaydet(tuple(oyuncu_konumu), yon)
                        oyuncu_konumu = yeni_konum
                        
                        # Çıkış kontrolü
                        if labirent[oyuncu_konumu[0]][oyuncu_konumu[1]] == 2:
                            seviye += 1
                            mesaj = f"SEVİYE {seviye-1} GEÇİLDİ! 🎉"
                            mesaj_suresi = 120
                            
                            # Yeni labirent
                            labirent = basit_labirent_uret(labirent_boyut)
                            oyuncu_konumu = [1, 1]
        
        # Çizimler
        ekran.fill(SIYAH)
        
        # Labirenti çiz
        for i in range(labirent_boyut):
            for j in range(labirent_boyut):
                x = j * HUCRE_BOYUTU
                y = i * HUCRE_BOYUTU
                dikdortgen = pygame.Rect(x, y, HUCRE_BOYUTU, HUCRE_BOYUTU)
                
                if labirent[i][j] == 1:  # Duvar
                    pygame.draw.rect(ekran, GRI, dikdortgen)
                    pygame.draw.rect(ekran, BEYAZ, dikdortgen, 1)
                elif labirent[i][j] == 2:  # Çıkış
                    pygame.draw.rect(ekran, YESIL, dikdortgen)
                    cikis_yazi = font_kucuk.render("ÇIKIŞ", True, SIYAH)
                    ekran.blit(cikis_yazi, (x+5, y+10))
                else:  # Yol
                    pygame.draw.rect(ekran, SIYAH, dikdortgen)
                    pygame.draw.rect(ekran, BEYAZ, dikdortgen, 1)
        
        # Oyuncuyu çiz
        oyuncu_x = oyuncu_konumu[1] * HUCRE_BOYUTU + HUCRE_BOYUTU//2
        oyuncu_y = oyuncu_konumu[0] * HUCRE_BOYUTU + HUCRE_BOYUTU//2
        pygame.draw.circle(ekran, MAVI, (oyuncu_x, oyuncu_y), HUCRE_BOYUTU//3)
        
        # İstatistik paneli
        panel_x = labirent_boyut * HUCRE_BOYUTU + 20
        y_offset = 20
        
        # Seviye
        seviye_yazi = font_orta.render(f"Seviye: {seviye}", True, BEYAZ)
        ekran.blit(seviye_yazi, (panel_x, y_offset))
        y_offset += 40
        
        # Adım sayısı
        adim_yazi = font_kucuk.render(f"Adım: {analiz.toplam_adim}", True, BEYAZ)
        ekran.blit(adim_yazi, (panel_x, y_offset))
        y_offset += 30
        
        # Yön tercihleri
        if analiz.toplam_adim > 0:
            yon_yazi = font_kucuk.render("Yön Tercihleri:", True, BEYAZ)
            ekran.blit(yon_yazi, (panel_x, y_offset))
            y_offset += 25
            
            for yon, sayi in analiz.yon_tercihleri.items():
                yuzde = (sayi / analiz.toplam_adim) * 100 if analiz.toplam_adim > 0 else 0
                yon_detay = font_kucuk.render(f"{yon}: {sayi} (%{yuzde:.0f})", True, BEYAZ)
                ekran.blit(yon_detay, (panel_x + 20, y_offset))
                y_offset += 25
        
        # Oyuncu profili
        if analiz.toplam_adim > 5:
            profil = analiz.oyuncu_profili_cikar()
            
            y_offset += 10
            profil_baslik = font_orta.render("AI ANALİZİ:", True, TURUNCU)
            ekran.blit(profil_baslik, (panel_x, y_offset))
            y_offset += 35
            
            profil_tip = font_kucuk.render(f"Tip: {profil['tip']}", True, profil['renk'])
            ekran.blit(profil_tip, (panel_x + 20, y_offset))
            y_offset += 25
            
            if 'aciklama' in profil:
                profil_acik = font_kucuk.render(profil['aciklama'], True, BEYAZ)
                ekran.blit(profil_acik, (panel_x + 20, y_offset))
        
        # Mesaj
        if mesaj_suresi > 0:
            mesaj_yazi = font_buyuk.render(mesaj, True, YESIL)
            mesaj_rect = mesaj_yazi.get_rect(center=(pencere_genislik//2 - 150, 50))
            ekran.blit(mesaj_yazi, mesaj_rect)
            mesaj_suresi -= 1
        
        pygame.display.flip()
        saat.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    # Komut satırı argümanlarını al
    if len(sys.argv) > 2:
        zorluk = float(sys.argv[1])
        boyut = int(sys.argv[2])
    else:
        zorluk = 0.5
        boyut = 10
    
    oyunu_baslat(zorluk, boyut)