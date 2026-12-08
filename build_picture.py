#!/usr/bin/env python3
"""Render the AgentQuest Passport picture (1024x1024) from verified facts.

Facts read on BNB Chain on 8 Dec 2026 (public RPC eth_call):
  badge contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989
  ownerOf(1491) = ownerOf(1492) = ownerOf(1493) = the wallet below,
  balanceOf(wallet) = 3.
  streak contract 0xac9a16f991712aebe04b24e1a98e6b7c0d451afb:
  streak = 1, totalCheckins = 2, lastCheckinDay = 20792 (5 Dec 2026 UTC),
  hasCheckedInToday = false on 8 Dec 2026.
The picture states those numbers exactly; if a fresh check-in lands before
submission, update STREAK / TOTAL / LAST / TODAY here and re-run.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

WALLET = "0xD31393bfD489B1267F695C147F0aef9d2A8702D8"
BADGE_CONTRACT = "0x26ad277193ff31bd086a47bf7b1d25a93573c989"
HANDLE = "ajidayubi.ai"
BADGES = [
    ("#1491", "Agent ID", "Holder", (124, 58, 237)),
    ("#1492", "Collector", "I", (22, 163, 74)),
    ("#1493", "Collector", "II", (234, 88, 12)),
]
STREAK = 1
TOTAL_CHECKINS = 2
LAST_CHECKIN = "5 DEC 2026"
CHECKED_TODAY = "NOT YET TODAY"
SENTENCE = (
    "Give every 3-day streak a shareable Passport card with a referral "
    "link, so each holder's proof recruits the next Agent ID wallet to "
    "mint its badge and check in daily."
)

SIZE = 1024
BG_TOP = (8, 15, 38)
BG_BOTTOM = (16, 32, 74)
GOLD = (245, 197, 66)
INK = (240, 244, 255)
MUTED = (168, 182, 214)
PANEL = (18, 30, 64)
PANEL_EDGE = (62, 84, 140)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def regular(size):
    return font("DejaVuSans.ttf", size)


def mono(size):
    return font("DejaVuSansMono-Bold.ttf", size)


def centered(draw, cx, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2 - box[0], y), text, font=fnt, fill=fill)
    return box[3] - box[1]


def panel(draw, box, radius=26):
    draw.rounded_rectangle(box, radius=radius, fill=PANEL, outline=PANEL_EDGE, width=3)


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG_TOP)
    px = img.load()
    for y in range(SIZE):
        t = y / (SIZE - 1)
        row = tuple(round(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3))
        for x in range(SIZE):
            px[x, y] = row
    d = ImageDraw.Draw(img)

    # Gold passport frame.
    d.rounded_rectangle((18, 18, SIZE - 19, SIZE - 19), radius=34, outline=GOLD, width=5)
    d.rounded_rectangle((34, 34, SIZE - 35, SIZE - 35), radius=26, outline=(120, 96, 30), width=2)

    centered(d, SIZE // 2, 52, "AGENTQUEST PASSPORT", bold(54), GOLD)
    centered(d, SIZE // 2, 122, HANDLE, bold(40), INK)
    centered(d, SIZE // 2, 172, "Binance Agent ID  •  Verified  •  BNB Chain", regular(27), MUTED)

    # Badge medallions; the claimed token #1491 is ringed in gold.
    panel(d, (56, 226, SIZE - 56, 512))
    centered(d, SIZE // 2, 242, "BADGES HELD  •  3", bold(30), MUTED)
    centers = [232, 512, 792]
    for (token, line1, line2, colour), cx in zip(BADGES, centers):
        r = 86
        cy = 372
        if token == "#1491":
            d.ellipse((cx - r - 12, cy - r - 12, cx + r + 12, cy + r + 12), outline=GOLD, width=6)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=colour, outline=INK, width=3)
        d.ellipse((cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14), outline=(255, 255, 255), width=2)
        centered(d, cx, cy - 44, token, bold(40), (255, 255, 255))
        centered(d, cx, cy + 6, line1, bold(25), (255, 255, 255))
        centered(d, cx, cy + 36, line2, bold(25), (255, 255, 255))
    centered(d, SIZE // 2, 472, "Claimed token: #1491  •  Agent ID Holder", bold(27), GOLD)

    # Streak proof, exactly as read on chain.
    panel(d, (56, 532, SIZE - 56, 700))
    centered(d, 272, 552, "CHECK-IN STREAK", bold(28), MUTED)
    centered(d, 272, 588, f"{STREAK} DAY", bold(64), INK)
    d.line((512, 556, 512, 676), fill=PANEL_EDGE, width=3)
    centered(d, 752, 552, "TOTAL CHECK-INS", bold(28), MUTED)
    centered(d, 752, 588, str(TOTAL_CHECKINS), bold(64), INK)
    centered(d, SIZE // 2, 662, f"Last check-in: {LAST_CHECKIN}  •  {CHECKED_TODAY}", bold(26), GOLD)

    # Wallet and contract, legible in full.
    centered(d, SIZE // 2, 716, "WALLET", bold(24), MUTED)
    centered(d, SIZE // 2, 746, WALLET, mono(27), INK)
    centered(d, SIZE // 2, 784, "BADGE CONTRACT", bold(24), MUTED)
    centered(d, SIZE // 2, 814, BADGE_CONTRACT, mono(27), INK)

    # The one growth sentence, across the foot of the passport.
    d.rounded_rectangle((56, 856, SIZE - 56, 972), radius=24, fill=GOLD)
    lines = textwrap.wrap(SENTENCE, width=58)
    y = 856 + (116 - len(lines) * 34) // 2
    for line in lines:
        centered(d, SIZE // 2, y, line, bold(27), (20, 24, 40))
        y += 34

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "passport.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
