#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 21:13:35 2025

@author: revjones
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Tarot on the Tree of Life (Pygame Demo)

Updated to use the working backend logic from the console game.
UI remains unchanged.
"""

import os
import sys
import traceback
import pygame
import DeckFile1                     # the Deck class from DeckFile1.py
import tarot_to_tree_with_zodiac as tarot_data
from card_meanings import CARD_MEANINGS

# ---------- CONFIGURATION ---------------------------------------- #
SCREEN_W, SCREEN_H   = 1360, 800
FPS                  = 60
CARD_W, CARD_H       = 140, 200
MARGIN               = 20
TEXT_COLOR           = (255, 255, 255)
BG_COLOR             = (0, 0, 0)

# Position of the two card spreads
Y_GUARDIAN = 120          # top spread (guardian)
Y_SEEKER   = 500          # bottom spread (seeker)

# ---------- SEPHIROTHS & REQUIRED CARDS -------------------------- #
SEPHIROTHS = [ "Malkuth",  "Yesod", "Tiphareth",  "Keter"]
required_card_map = {
    "Malkuth": "The World",
    "Yesod": "Temperance",
q    "Tiphareth": "The High Priestess",
    "Keter": None,
}

# ---------- CARD‑translation tables ------------------------------ #
MAX_MINOR_RANK = 15  # Ace = 11, then Page = 12

RANK_NAME_MAP = {
    "P": "Page",
    "J": "Jack",
    "Q": "Queen",
    "K": "King",
    "A": "Ace",
}
RANK_VALUE_MAP = {
    "P": 12,
    "J": 13,
    "Q": 14,
    "K": 15,
    "A": 11,
}

def parse_card_id(card_str: str) -> int | None:
    """Return the numeric ID of a Major Arcana card string."""
    if card_str.startswith("Major Arcana"):
        return int(card_str.split()[-1]) - 1
    return None

def major_card_str_from_name(name: str) -> str | None:
    """Return the card string (e.g. “Major Arcana 22”) that matches the name."""
    for cid, card in tarot_data.tarot_to_tree.items():
        if card["name"] == name:
            return f"Major Arcana {cid + 1}"
    return None

def cardRank(card_str: str) -> int:
    """Numeric rank used for war comparison."""
    if card_str.startswith("Major Arcana"):
        major_rank = int(card_str.split()[-1])      # 1‑22
        return major_rank + MAX_MINOR_RANK          # 16‑37
    rank = card_str[:-1]
    if rank in RANK_VALUE_MAP:
        return RANK_VALUE_MAP[rank]
    return int(rank)

# ---------- HELPERS ------------------------------------------------ #
def wrap_text(text: str, font: pygame.font.Font, max_width: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = cur + (" " if cur else "") + w
        if font.size(test)[0] <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------- IMAGE LOADING ---------------------------------------- #
def load_all_card_images(folder: str) -> dict:
    images = {}
    # Major Arcana
    for cid, card in tarot_data.tarot_to_tree.items():
        name = card["name"]
        path = os.path.join(folder, name.replace(" ", "_") + ".png")
        if not os.path.isfile(path):
            path = os.path.join(folder, name + ".png")
        if os.path.isfile(path):
            surf = pygame.image.load(path).convert_alpha()
            w, h = surf.get_size()
            if w > CARD_W or h > CARD_H:
                scale = min(CARD_W / w, CARD_H / h)
                surf = pygame.transform.smoothscale(surf, (int(w*scale), int(h*scale)))
            images[name] = surf
        else:
            print(f"WARNING: missing image for major {name}")
    # Minor Arcana
    suits = ["H", "D", "C", "S"]
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9",
             "10", "P", "J", "Q", "K", "A"]
    for s in suits:
        for r in ranks:
            card_str = f"{r}{s}"
            path = os.path.join(folder, card_str + ".png")
            if os.path.isfile(path):
                surf = pygame.image.load(path).convert_alpha()
                w, h = surf.get_size()
                if w > CARD_W or h > CARD_H:
                    scale = min(CARD_W / w, CARD_H / h)
                    surf = pygame.transform.smoothscale(surf, (int(w*scale), int(h*scale)))
                images[card_str] = surf
            else:
                print(f"WARNING: missing image for minor {card_str}")
                surf = pygame.Surface((CARD_W, CARD_H))
                surf.fill((100, 100, 100))
                pygame.draw.rect(surf, (255, 255, 255), surf.get_rect(), 2)
                images[card_str] = surf
    print(f"✅ Loaded {len(images)} card images")
    return images

# ---------- CARD IMAGE & NAME HELPERS ---------------------------- #
def get_card_image(card_str: str, card_images):
    """Return a pygame surface for the card string."""
    if card_str is None:
        return None
    if card_str.startswith("Major Arcana"):
        cid = parse_card_id(card_str)
        name = tarot_data.tarot_to_tree[cid]["name"]
        return card_images.get(name)
    else:
        return card_images.get(card_str)

def get_card_name(card_str: str) -> str:
    """Human readable name for a card string."""
    if card_str is None:
        return ""
    if card_str.startswith("Major Arcana"):
        cid = parse_card_id(card_str)
        return tarot_data.tarot_to_tree[cid]["name"]
    else:
        rank = card_str[:-1]
        suit = card_str[-1]
        rank_name = RANK_NAME_MAP.get(rank, rank)
        suit_name = {"H":"Hearts","D":"Diamonds","C":"Clubs","S":"Spades"}.get(suit,suit)
        return f"{rank_name} of {suit_name}"

# ---------- DRAWING HELPERS ------------------------------------- #
def draw_intro(screen, font, current_index):
    screen.fill(BG_COLOR)
    title = font.render("Tarotwar – Tree of Life", True, TEXT_COLOR)
    screen.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 50))
    y = 150
    for i, seph in enumerate(SEPHIROTHS):
        color = TEXT_COLOR if i == current_index else (200, 200, 200)
        seph_surf = font.render(seph, True, color)
        screen.blit(seph_surf, (50, y))
        y += 80
    instr = font.render("Press SPACE to start, ESC or Q to quit.", True, TEXT_COLOR)
    screen.blit(instr, (50, SCREEN_H - 50))

def draw_battle(screen, font, seph_list, idx,
                seeker_cards, guardian_cards,
                seeker_score, guardian_score,
                card_images, battle_msg="", required_card_str=None):
    screen.fill(BG_COLOR)
    # Sephiroth title
    seph_name = seph_list[idx]
    title = font.render(f"Current Sephiroth: {seph_name}", True, TEXT_COLOR)
    screen.blit(title, (SCREEN_W // 2 - title.get_width() // 2, 20))
    # Required bridge card
    if required_card_str is not None:
        cid = parse_card_id(required_card_str)
        if cid is not None:
            card_info = tarot_data.tarot_to_tree.get(cid)
            if card_info:
                req_name = card_info["name"]
                req_img = get_card_image(required_card_str, card_images)
            else:
                req_name = f"Card {required_card_str}"
                req_img = None
        else:
            req_name = f"Card {required_card_str}"
            req_img = None
        if req_img:
            req_disp = pygame.transform.smoothscale(req_img, (140, 200))
            req_rect = req_disp.get_rect()
            req_rect.topright = (SCREEN_W - 50, 50)
            screen.blit(req_disp, req_rect)
        name_surf = font.render(f"Required: {req_name}", True, TEXT_COLOR)
        name_rect = name_surf.get_rect()
        if req_img:
            name_rect.topright = (SCREEN_W - 50,
                                  req_rect.bottom + 2*font.get_linesize() + 10)
        else:
            name_rect.topright = (SCREEN_W - 50, 50 + 200 + 2*font.get_linesize() + 10)
        screen.blit(name_surf, name_rect)
    if battle_msg:
        msg_surf = font.render(battle_msg, True, TEXT_COLOR)
        screen.blit(msg_surf, (MARGIN, MARGIN + 25))
    def draw_cards(cards, y, label):
        x_start = (SCREEN_W - (CARD_W*3 + MARGIN*2)) // 2
        x_end   = x_start + CARD_W*3 + MARGIN*2
        for i, cid in enumerate(cards):
            img = get_card_image(cid, card_images)
            if img:
                w, h = img.get_size()
                img_x = x_start + i*(CARD_W + MARGIN) + (CARD_W - w)//2
                img_y = y
                screen.blit(img, (img_x, img_y))
                name_y = img_y + h + 10
            else:
                name_y = y + CARD_H + 10
            name = get_card_name(cid)
            name_surf = font.render(name, True, TEXT_COLOR)
            name_rect = name_surf.get_rect(center=(x_start + i*(CARD_W + MARGIN) + CARD_W//2, name_y))
            screen.blit(name_surf, name_rect)
        label_surf = font.render(label, True, TEXT_COLOR)
        label_x = x_end + 20
        if label_x + label_surf.get_width() > SCREEN_W:
            label_x = SCREEN_W - label_surf.get_width() - 20
        label_y = y + CARD_H//2 - label_surf.get_height()//2
        screen.blit(label_surf, (label_x, label_y))
    draw_cards(guardian_cards, Y_GUARDIAN, "Guardian")
    draw_cards(seeker_cards, Y_SEEKER, "Seeker")
    instr = font.render("SPACE to play round, ESC or Q to quit.", True, TEXT_COLOR)
    screen.blit(instr, (50, SCREEN_H - 50))

def draw_post_battle(screen, font, card_images, cards, idx):
    screen.fill(BG_COLOR)
    if not cards:
        return
    cid = cards[idx]
    name = get_card_name(cid)
    img = get_card_image(cid, card_images)
    if img:
        disp = pygame.transform.smoothscale(img, (280, 400))
        rect = disp.get_rect(center=(SCREEN_W//2, SCREEN_H//2 - 120))
        screen.blit(disp, rect)
    name_surf = font.render(name, True, TEXT_COLOR)
    name_rect = name_surf.get_rect(center=(SCREEN_W//2, rect.bottom + 10))
    screen.blit(name_surf, name_rect)
    meaning = CARD_MEANINGS.get(name, "No meaning defined.")
    lines = wrap_text(meaning, font, 500)
    y = name_rect.bottom + 10
    for line in lines:
        line_surf = font.render(line, True, TEXT_COLOR)
        screen.blit(line_surf, (SCREEN_W//2 - line_surf.get_width()//2, y))
        y += font.get_linesize()
    cid_num = parse_card_id(cid)
    if cid_num is not None:
        info = tarot_data.tarot_to_tree.get(cid_num)
        if info:
            for line in [f"Path {info['path']} – {info['path_name']}",
                         f"From {info['from_sephiroth']}",
                         f"To {info['to_sephiroth']}",
                         f"Hebrew {info['hebrew']}",
                         f"Astro {info['astrology_sign']} {info['astrology_symbol']}"]:
                line_surf = font.render(line, True, TEXT_COLOR)
                screen.blit(line_surf, (SCREEN_W//2 - line_surf.get_width()//2, y))
                y += font.get_linesize()
    prompt = font.render("SPACE to continue", True, TEXT_COLOR)
    screen.blit(prompt, (SCREEN_W - 250, SCREEN_H - 50))

def draw_recap(screen, font, card_images, captured):
    screen.fill(BG_COLOR)
    if not captured:
        return
    # Show only major cards
    major_cards = [c for c in captured if c.startswith("Major Arcana")]
    if not major_cards:
        return
    x_start = (SCREEN_W - (CARD_W*5 + MARGIN*4)) // 2
    y_start = SCREEN_H // 4
    x, y, col = x_start, y_start, 0
    for cid in sorted(major_cards, key=lambda c: parse_card_id(c)):
        img = get_card_image(cid, card_images)
        if img:
            disp = pygame.transform.smoothscale(img, (CARD_W, CARD_H))
            screen.blit(disp, (x, y))
        name = get_card_name(cid)
        name_surf = font.render(name, True, TEXT_COLOR)
        name_rect = name_surf.get_rect(center=(x + CARD_W//2, y + CARD_H + 10))
        screen.blit(name_surf, name_rect)
        col += 1
        if col >= 5:
            col = 0
            x = x_start
            y += CARD_H + 50
        else:
            x += CARD_W + MARGIN
    prompt = font.render("SPACE to continue", True, TEXT_COLOR)
    screen.blit(prompt, (SCREEN_W - 250, SCREEN_H - 50))

def draw_tree_of_life(screen, font, tree_image):
    screen.fill(BG_COLOR)
    if tree_image:
        rect = tree_image.get_rect(center=(SCREEN_W//2, SCREEN_H//2 - 100))
        screen.blit(tree_image, rect)
        
        CONGRATS_Y_OFFSET = 240          # was 200

    congrats = "Congratulations! You have passed through the Tree of Life."
    c_surf   = font.render(congrats, True, TEXT_COLOR)
    screen.blit(c_surf,
            (SCREEN_W//2 - c_surf.get_width() // 2,
             SCREEN_H//2 + CONGRATS_Y_OFFSET))
    instr = font.render("Press R to restart or ESC/Q to quit.", True, TEXT_COLOR)
    screen.blit(instr, (SCREEN_W//2 - instr.get_width() // 2, SCREEN_H - 80))

# ---------- MAIN LOOP -------------------------------------------- #
def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("Tarot on the Tree of Life")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 22)

    # Load images
    card_images = load_all_card_images("Tarot Card stack")
    tree_image = None
    tree_path = "tarot on tree of life.png"
    if os.path.isfile(tree_path):
        try:
            tree_image = pygame.image.load(tree_path).convert_alpha()
        except Exception:
            print(f"WARNING: could not load {tree_path}")
    else:
        print(f"WARNING: {tree_path} not found – final screen will be text only")

    # Game state
    state = "INTRO"
    current_seph = 0
    seeker_cards, guardian_cards = [], []
    seeker_score = guardian_score = 0
    battle_msg = ""
    cards_to_show, card_show_idx = [], 0
    captured_cards = set()
    taught_cards = set()
    guardian_won = set()
    deck_instance = None
    round_counter = 0
    running = True
    try:
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_q):
                        running = False

                    # INTRO → BATTLE
                    if state == "INTRO" and event.key == pygame.K_SPACE:
                        state = "BATTLE"
                        seeker_score = guardian_score = 0
                        round_counter = 0
                        battle_msg = ""
                        guardian_won.clear()
                        deck_instance = DeckFile1.Deck(2)
                        seeker_cards = guardian_cards = []

                    # BATTLE – deal / evaluate round
                    elif state == "BATTLE" and event.key == pygame.K_SPACE:
                        if deck_instance is None:
                            deck_instance = DeckFile1.Deck(2)
                        # Deal 3 each
                        seeker_cards = [deck_instance.deal() for _ in range(3)]
                        guardian_cards = [deck_instance.deal() for _ in range(3)]
                        # guard against an empty deck (should never happen here)
                        if None in seeker_cards or None in guardian_cards:
                            print("WARNING: deck ran out – reinitialising")
                            deck_instance = DeckFile1.Deck(2)
                            seeker_cards = [deck_instance.deal() for _ in range(3)]
                            guardian_cards = [deck_instance.deal() for _ in range(3)]
                        guardian_won.update(guardian_cards)
                        round_counter += 1

                        seeker_highest = max(seeker_cards,
                                            key=lambda cid: cardRank(cid))
                        guardian_highest = max(guardian_cards,
                                              key=lambda cid: cardRank(cid))
                        if cardRank(seeker_highest) > cardRank(guardian_highest):
                            seeker_score += 1
                            battle_msg = f"Seeker wins round {round_counter}."
                        else:
                            guardian_score += 1
                            battle_msg = f"Guardian wins round {round_counter}."

                        # Battle finished?
                        if seeker_score == 2 or guardian_score == 2:
                            required_card_name = required_card_map.get(SEPHIROTHS[current_seph])
                            required_card_str = None
                            if required_card_name:
                                required_card_str = major_card_str_from_name(required_card_name)
                            if seeker_score > guardian_score:
                                # Seeker wins – capture cards
                                captured_cards.update(guardian_won)
                                # Handle required card
                                if required_card_str:
                                    if required_card_str not in guardian_won:
                                        if required_card_str in deck_instance.deck:
                                            deck_instance.deck.remove(required_card_str)
                                            captured_cards.add(required_card_str)
                                            print(f"\nThe guardian gives you the required card {required_card_str} as a gift.")
                                        else:
                                            print("\nThe guardian could not give you the required card; you cannot progress further. Game over.")
                                            state = "RECAP"
                                            battle_msg = ""
                                            round_counter = 0
                                            deck_instance = None
                                            guardian_won.clear()
                                            # Skip rest of logic
                                            continue
                                # Determine new cards to show
                                new_cards = [c for c in captured_cards if c not in taught_cards]
                                # filter only majors
                                new_cards = [c for c in new_cards if c.startswith("Major Arcana")]
                                if new_cards:
                                    # sort by card id
                                    cards_to_show = sorted(new_cards, key=lambda c: parse_card_id(c))
                                    card_show_idx = 0
                                    state = "POST_BATTLE"
                                else:
                                    state = "RECAP"
                            else:
                                # Seeker loses
                                state = "RECAP"
                            # Reset for next battle
                            seeker_score = guardian_score = 0
                            guardian_won.clear()
                            round_counter = 0
                            deck_instance = None

                    # POST_BATTLE – show majors one by one
                    elif state == "POST_BATTLE" and event.key == pygame.K_SPACE:
                        card_show_idx += 1
                        if card_show_idx >= len(cards_to_show):
                            for cid in cards_to_show:
                                taught_cards.add(cid)
                            state = "RECAP"

                    # RECAP – next sephiroth
                    elif state == "RECAP" and event.key == pygame.K_SPACE:
                        current_seph += 1
                        if current_seph >= len(SEPHIROTHS):
                            state = "FINISHED"
                        else:
                            seeker_score = guardian_score = 0
                            guardian_won.clear()
                            round_counter = 0
                            state = "BATTLE"
                            deck_instance = DeckFile1.Deck(2)
                            seeker_cards = guardian_cards = []

                    # FINISHED – restart or quit
                    elif state == "FINISHED" and event.key == pygame.K_r:
                        state = "INTRO"
                        current_seph = 0
                        seeker_score = guardian_score = 0
                        round_counter = 0
                        captured_cards.clear()
                        taught_cards.clear()
                        cards_to_show = []
                        card_show_idx = 0
                        guardian_won.clear()
                        deck_instance = None
                        battle_msg = ""

            # DRAW
            if state == "INTRO":
                draw_intro(screen, font, current_seph)
            elif state == "BATTLE":
                required_card_name = required_card_map.get(SEPHIROTHS[current_seph])
                required_card_str = major_card_str_from_name(required_card_name) if required_card_name else None
                draw_battle(screen, font, SEPHIROTHS, current_seph,
                            seeker_cards, guardian_cards,
                            seeker_score, guardian_score,
                            card_images, battle_msg=battle_msg,
                            required_card_str=required_card_str)
                round_surf = font.render(f"Round: {round_counter}", True, TEXT_COLOR)
                screen.blit(round_surf, (SCREEN_W - 150, 20))
            elif state == "POST_BATTLE":
                draw_post_battle(screen, font, card_images,
                                 cards_to_show, card_show_idx)
            elif state == "RECAP":
                draw_recap(screen, font, card_images, captured_cards)
            elif state == "FINISHED":
                draw_tree_of_life(screen, font, tree_image)
            pygame.display.flip()
            clock.tick(FPS)
    finally:
        pygame.quit()
        sys.exit()

# ---------- CRASH COLLECTOR ------------------------------------- #
def run_with_crash_capture(main_func):
    try:
        main_func()
    except Exception as e:
        print("\n=== CRASH ===")
        traceback.print_exc()
        print("\nThe window will close in 5 s …")
        pygame.display.flip()
        pygame.time.wait(5000)
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    run_with_crash_capture(main)
