import cv2
import mediapipe as mp
import pygame
import numpy as np
import math
import random
import time

# ==================================
# 1. DASTUR SOZLAMALARI
# ==================================

WIDTH = 1100
HEIGHT = 700
FPS = 60
SAMPLE_RATE = 44100

pygame.init()
pygame.mixer.init(
    frequency=SAMPLE_RATE,
    size=-16,
    channels=1,
    buffer=512
)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hand Music Studio")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
small_font = pygame.font.SysFont("Arial", 18)

# ==================================
# 2. KAMERA
# ==================================

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    pygame.quit()
    raise RuntimeError(
        "Kamera ochilmadi. Kamerani tekshiring."
    )

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# ==================================
# 3. MEDIAPIPE
# ==================================

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    model_complexity=0,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# ==================================
# 4. MUSIQA
# ==================================

audio_channel = pygame.mixer.Channel(0)

frequency = 300
volume = 0.0
last_sound_time = 0
sound_interval = 0.18

# ==================================
# 5. ZARRALAR
# ==================================

particles = []


def create_sound(freq):
    """Berilgan chastotada tovush yaratadi."""

    duration = 0.22

    t = np.arange(
        int(SAMPLE_RATE * duration),
        dtype=np.float32
    ) / SAMPLE_RATE

    wave = np.sin(2 * np.pi * freq * t)

    # Tovushni asta pasaytirish
    envelope = np.linspace(
        1.0, 0.0, len(wave)
    )

    wave *= envelope * 0.4

    audio_data = (
        wave * 32767
    ).astype(np.int16)

    return pygame.mixer.Sound(
        buffer=audio_data.tobytes()
    )


def create_particle(x, y):
    """Rangli zarra yaratadi."""

    particles.append({
        "x": float(x),
        "y": float(y),
        "vx": random.uniform(-3, 3),
        "vy": random.uniform(-3, 3),
        "size": random.randint(3, 8),
        "color": (
            random.randint(100, 255),
            random.randint(50, 200),
            255
        )
    })


def draw_particles():
    """Zarralarni harakatlantiradi va chizadi."""

    for particle in particles[:]:

        particle["x"] += particle["vx"]
        particle["y"] += particle["vy"]

        particle["size"] *= 0.96

        if particle["size"] < 1:
            particles.remove(particle)
            continue

        pygame.draw.circle(
            screen,
            particle["color"],
            (
                int(particle["x"]),
                int(particle["y"])
            ),
            max(1, int(particle["size"]))
        )


def draw_text(text, x, y, color=(255, 255, 255)):
    """Ekranga matn chiqaradi."""

    image = font.render(text, True, color)
    screen.blit(image, (x, y))


# ==================================
# 6. ASOSIY DASTUR
# ==================================

running = True
hand_detected = False

try:

    while running:

        clock.tick(FPS)

        # Dastur oynasini yopish
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        # Kameradan tasvir olish
        success, frame = camera.read()

        if not success:
            print("Kameradan tasvir olinmadi.")
            break

        # Kamerani oynaga qarab akslantirish
        frame = cv2.flip(frame, 1)

        # MediaPipe uchun RGB format
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Qo'lni aniqlash
        results = hands.process(rgb_frame)

        # Kamerani ekranga chiqarish
        frame = cv2.resize(
            frame,
            (WIDTH, HEIGHT)
        )

        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        camera_surface = pygame.surfarray.make_surface(
            np.transpose(frame, (1, 0, 2))
        )

        screen.blit(camera_surface, (0, 0))

        hand_detected = False

        # ==================================
        # 7. QO'L HARAKATLARI
        # ==================================

        if results.multi_hand_landmarks:

            hand_detected = True

            landmarks = (
                results.multi_hand_landmarks[0].landmark
            )

            # Ko'rsatkich barmoq uchi
            finger = landmarks[8]

            # Bosh barmoq uchi
            thumb = landmarks[4]

            # Ekrandagi koordinatalar
            x = int(finger.x * WIDTH)
            y = int(finger.y * HEIGHT)

            tx = int(thumb.x * WIDTH)
            ty = int(thumb.y * HEIGHT)

            # Barmoqlar orasidagi masofa
            distance = math.hypot(
                x - tx,
                y - ty
            )

            # Barmoq balandligiga qarab tovush
            frequency = int(
                150 + (1 - finger.y) * 700
            )

            # Barmoqlarni qisish orqali ovoz balandligi
            volume = min(distance / 150, 1.0)

            audio_channel.set_volume(volume)

            # Barmoq harakatiga qarab zarralar
            for _ in range(4):
                create_particle(x, y)

            # Barmoq uchini ko'rsatish
            pygame.draw.circle(
                screen,
                (255, 255, 255),
                (x, y),
                18,
                3
            )

            # Bosh va ko'rsatkich barmoq orasidagi chiziq
            pygame.draw.line(
                screen,
                (170, 100, 255),
                (x, y),
                (tx, ty),
                3
            )

            # Tovushni belgilangan vaqtda yangilash
            now = time.time()

            if now - last_sound_time > sound_interval:

                sound = create_sound(frequency)

                audio_channel.play(sound)

                last_sound_time = now

        else:
            # Qo'l aniqlanmasa tovushni o'chirish
            audio_channel.set_volume(0)

        # ==================================
        # 8. EKRAN VA EFFEKTLAR
        # ==================================

        draw_particles()

        # Sarlavha
        draw_text(
            "HAND MUSIC STUDIO",
            30,
            25,
            (200, 160, 255)
        )

        if hand_detected:

            draw_text(
                f"Frequency: {frequency} Hz",
                30,
                70
            )

            draw_text(
                f"Volume: {int(volume * 100)}%",
                30,
                110
            )

            draw_text(
                "Move your finger to control music",
                30,
                150
            )

        else:

            draw_text(
                "Show your hand to the camera",
                30,
                70
            )

        # Ekranni yangilash
        pygame.display.flip()

finally:

    # Dastur yopilganda barcha resurslarni bo'shatish
    camera.release()
    hands.close()
    audio_channel.stop()

    pygame.quit()
    sys.exit()