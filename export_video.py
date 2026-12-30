import math
import numpy as np
import pygame
import imageio.v2 as imageio
import main

pygame.init()
wide, high = main.COLS * main.CELL[0], main.ROWS * main.CELL[1]

font = pygame.font.SysFont("menlo, consolas, dejavusansmono, monospace", 10)
text = "".join(open(main.__file__, encoding="utf-8").read().split()) or "lily"
stencil = pygame.Surface((wide, high))
for k in range(main.COLS * main.ROWS):
    letter = font.render(text[k % len(text)], True, (255, 255, 255))
    spot = (k % main.COLS * main.CELL[0], k // main.COLS * main.CELL[1] - 2)
    stencil.blit(letter, spot)
ink = pygame.surfarray.array3d(stencil)[..., :1] / 255 * 1.1 + 0.6
ink = ink.astype(np.float32)

title_font = pygame.font.SysFont("georgia, timesnewroman, serif", 38, italic=True)
glow_surf = title_font.render("For Bluu", True, (255, 95, 168))
title_surf = title_font.render("For Bluu", True, (255, 224, 238))
glow_small = pygame.transform.smoothscale(
    glow_surf, (int(glow_surf.get_width() * 1.08), int(glow_surf.get_height() * 1.08))
)

art = main.Bouquet(detail=1)
fps = 24
total_frames = int(main.DURATION * fps)
writer = imageio.get_writer("lilies.mp4", fps=fps, codec="libx264", quality=8)

for i in range(total_frames):
    seconds = i / fps
    image, cover, haze = art.frame(seconds)
    cover = np.clip(np.nan_to_num(cover * 1.6, nan=0.0), 0, 1)[..., None]
    grow = lambda a: np.nan_to_num(a, nan=0.0).astype(np.float32).swapaxes(0, 1).repeat(
        main.CELL[0], 0).repeat(main.CELL[1], 1)
    pixels = grow(image * cover) * ink + grow(haze * (1 - cover))
    pixels = (np.clip(pixels, 0, 1) * 255).astype(np.uint8)

    surf = pygame.surfarray.make_surface(pixels)
    tx = wide - title_surf.get_width() - 56
    ty = 46 + int(4 * math.sin(seconds * 1.4))
    surf.blit(glow_small, (tx - 6, ty - 4))
    surf.blit(title_surf, (tx, ty))
    pulse = 1.0 + 0.12 * math.sin(seconds * 4.0)
    main.draw_heart_icon(surf, tx + title_surf.get_width() + 22, ty + 20, 13 * pulse, (255, 78, 156))

    frame_rgb = pygame.surfarray.array3d(surf).swapaxes(0, 1)
    writer.append_data(frame_rgb)
    if i % 24 == 0:
        print(f"Render {i}/{total_frames}")

writer.close()
pygame.quit()
print("Selesai -> lilies.mp4")