import pygame
import chess
import sys

# ==============================================================================
# AŞAMA 2: KONUM DEĞERLENDİRME (EVALUATION)
# ==============================================================================
# Ödev Bölüm III - Aşama 2'de tanımlanan taş ağırlıkları (Puan Vektörü)
PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOKE: 5,
    chess.QUEEN: 9,
    chess.KING: 0  # Şah oyunun bitiş koşuludur, materyal hesabı dışındadır
}

def evaluate_board(board):
    """
    Ödev Formülü: V(s) = Toplam(Beyaz Taşlar) - Toplam(Siyah Taşlar)
    Beyaz için pozitif, Siyah için negatif avantaj skorunu döner.
    """
    if board.is_checkmate():
        if board.turn == chess.WHITE:
            return -9999  # Siyah kazandı
        else:
            return 9999   # Beyaz kazandı
            
    if board.is_stalemate() or board.is_insufficient_material():
        return 0  # Beraberlik

    score = 0
    # Tahtadaki tüm kareleri tara ve taşların puanlarını topla/çıkar
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            value = PIECE_VALUES.get(piece.piece_type, 0)
            if piece.color == chess.WHITE:
                score += value
            else:
                score -= value
                
    return score

# ==============================================================================
# AŞAMA 3: MINIMAX ALGORİTMASI VE HAMLE DERİNLİĞİ
# ==============================================================================
def minimax(board, depth, is_maximizing):
    """
    Belirtilen derinlik (depth) kısıtı dahilinde optimum hamleyi arayan 
    Minimax Algoritması ağaç yapısı.
    """
    # Yaprak düğüme ulaşıldıysa veya oyun bittiyse statik değerlendirmeyi dön
    if depth == 0 or board.is_game_over():
        return evaluate_board(board), None

    best_move = None

    if is_maximizing:
        # Beyaz Oyuncu: Skoru maksimize etmeye çalışır (MAX)
        max_eval = float('-inf')
        for move in board.legal_moves:
            board.push(move)  # Hamleyi simüle et (Dinamik geri besleme)
            evaluation, _ = minimax(board, depth - 1, False)
            board.pop()       # Hamleyi geri al
            
            if evaluation > max_eval:
                max_eval = evaluation
                best_move = move
        return max_eval, best_move

    else:
        # Siyah Oyuncu: Skoru minimize etmeye çalışır (MIN)
        min_eval = float('inf')
        for move in board.legal_moves:
            board.push(move)  # Hamleyi simüle et
            evaluation, _ = minimax(board, depth - 1, True)
            board.pop()       # Hamleyi geri al
            
            if evaluation < min_eval:
                min_eval = evaluation
                best_move = move
        return min_eval, best_move

# ==============================================================================
# AŞAMA 1: HAMLE OLUŞTURMA VE TAHTA GÖRSELLEŞTİRME (PYGAME)
# ==============================================================================
# Grafiksel Sabitler
WIDTH, HEIGHT = 512, 512
DIMENSION = 8
SQ_SIZE = WIDTH // DIMENSION
COLORS = [pygame.Color("#eeeed2"), pygame.Color("#769656")]  # Klasik satranç tahtası renkleri

def draw_board(screen):
    """8x8 matris üzerinde satranç tahtasının görselleştirilmesi"""
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = COLORS[((r + c) % 2)]
            pygame.draw.rect(screen, color, pygame.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE))

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Yapay Zeka Yöntemleri ile Sistem Modelleme - Satranç Yapay Zekası")
    
    board = chess.Board()
    clock = pygame.time.Clock()
    running = True
    
    # Ödevinizdeki derinlik parametresi d (Performans analizi için d=3 idealdir)
    AI_DEPTH = 3 

    print("Sistem Modelleme Satranç Yapay Zekası Başlatıldı...")
    print(f"Yapay Zeka Hamle Derinliği: d = {AI_DEPTH}")

    while running:
        # Pygame Etkinlik Kontrolü (Kapatma tuşu)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

        # 1. Kural Motoru ve Legal Hamle Kontrolleri (f_rules)
        if not board.is_game_over():
            if board.turn == chess.WHITE:
                # BEYAZ OYUNCU: Yapay Zeka (MAX Ajanı)
                _, ai_move = minimax(board, AI_DEPTH, True)
                if ai_move:
                    board.push(ai_move)
                    print(f"Yapay Zeka (Beyaz) Hamlesi: {ai_move}")
            else:
                # SİYAH OYUNCU: Yapay Zeka (MIN Ajanı)
                _, ai_move = minimax(board, AI_DEPTH, False)
                if ai_move:
                    board.push(ai_move)
                    print(f"Yapay Zeka (Siyah) Hamlesi: {ai_move}")
        else:
            print("Oyun Bitti! Sonuç:", board.result())
            running = False

        # Ekranı Çiz ve Güncelle
        draw_board(screen)
        # NOT: Gerçek taş görsellerini (PNG) bu satırın altına ekleyerek tahtaya bastırabilirsiniz.
        
        pygame.display.flip()
        clock.tick(30)

    # Oyun bittiğinde pencerelerin açık kalması için döngü
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

if __name__ == "__main__":
    main()
