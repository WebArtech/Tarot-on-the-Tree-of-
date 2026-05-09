#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  1 19:36:53 2025

@author: revjones
"""

# tarot_to_tree_with_zodiac.py

tarot_to_tree = {
    0: {   # The Fool
        "name": "The Fool",
        "path": 1,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Chokhmah (12)",
        "hebrew": "ב",
        "sephiroth": "Chokhmah",
        "path_name": "Outer 1",
        "astrology_sign": "Aries",
        "astrology_symbol": "♈",
    },

    1: {   # The Magician
        "name": "The Magician",
        "path": 2,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Binah (13)",
        "hebrew": "ג",
        "sephiroth": "Binah",
        "path_name": "Outer 2",
        "astrology_sign": "Gemini",
        "astrology_symbol": "♊",
    },

    2: {   # The High Priestess
        "name": "The High Priestess",
        "path": 3,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Chesed (14)",
        "hebrew": "ד",
        "sephiroth": "Chesed",
        "path_name": "Outer 3",
        "astrology_sign": "Cancer",
        "astrology_symbol": "♋",
    },

    3: {   # The Empress
        "name": "The Empress",
        "path": 4,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Geburah (15)",
        "hebrew": "ה",
        "sephiroth": "Geburah",
        "path_name": "Outer 4",
        "astrology_sign": "Leo",
        "astrology_symbol": "♌",
    },

    4: {   # The Emperor
        "name": "The Emperor",
        "path": 5,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Tiphareth (16)",
        "hebrew": "ו",
        "sephiroth": "Tiphareth",
        "path_name": "Outer 5",
        "astrology_sign": "Virgo",
        "astrology_symbol": "♍",
    },

    5: {   # The Hierophant
        "name": "The Hierophant",
        "path": 6,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Netzach (17)",
        "hebrew": "ז",
        "sephiroth": "Netzach",
        "path_name": "Outer 6",
        "astrology_sign": "Libra",
        "astrology_symbol": "♎",
    },

    6: {   # The Lovers
        "name": "The Lovers",
        "path": 7,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Hod (18)",
        "hebrew": "ח",
        "sephiroth": "Hod",
        "path_name": "Outer 7",
        "astrology_sign": "Scorpio",
        "astrology_symbol": "♏",
    },

    7: {   # The Chariot
        "name": "The Chariot",
        "path": 8,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Yesod (19)",
        "hebrew": "ט",
        "sephiroth": "Yesod",
        "path_name": "Outer 8",
        "astrology_sign": "Sagittarius",
        "astrology_symbol": "♐",
    },

    8: {   # Strength
        "name": "Strength",
        "path": 9,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Malkuth (20)",
        "hebrew": "י",
        "sephiroth": "Malkuth",
        "path_name": "Outer 9",
        "astrology_sign": "Capricorn",
        "astrology_symbol": "♑",
    },

    9: {   # The Hermit
        "name": "The Hermit",
        "path": 10,
        "from_sephiroth": "Keter (11)",
        "to_sephiroth":   "Malkuth (22)",  # central path
        "hebrew": "י",
        "sephiroth": "Malkuth",
        "path_name": "Central",
        "astrology_sign": "Aquarius",
        "astrology_symbol": "♒",
    },

    10: {  # Wheel of Fortune
        "name": "Wheel of Fortune",
        "path": 11,
        "from_sephiroth": "Chokhmah (12)",
        "to_sephiroth":   "Keter (11)",
        "hebrew": "א",
        "sephiroth": "Keter",
        "path_name": "Outer 10 (reverse)",
        "astrology_sign": "Pisces",
        "astrology_symbol": "♓",
    },

    11: {  # Justice
        "name": "Justice",
        "path": 12,
        "from_sephiroth": "Binah (13)",
        "to_sephiroth":   "Chokhmah (12)",
        "hebrew": "ב",
        "sephiroth": "Chokhmah",
        "path_name": "Outer 11 (reverse)",
        "astrology_sign": "Aries",
        "astrology_symbol": "♈",
    },

    12: {  # The Hanged Man
        "name": "The Hanged Man",
        "path": 13,
        "from_sephiroth": "Chesed (14)",
        "to_sephiroth":   "Binah (13)",
        "hebrew": "ג",
        "sephiroth": "Binah",
        "path_name": "Outer 12 (reverse)",
        "astrology_sign": "Gemini",
        "astrology_symbol": "♊",
    },

    13: {  # Death
        "name": "Death",
        "path": 14,
        "from_sephiroth": "Geburah (15)",
        "to_sephiroth":   "Chesed (14)",
        "hebrew": "ד",
        "sephiroth": "Chesed",
        "path_name": "Outer 13 (reverse)",
        "astrology_sign": "Cancer",
        "astrology_symbol": "♋",
    },

    14: {  # Temperance
        "name": "Temperance",
        "path": 15,
        "from_sephiroth": "Tiphareth (16)",
        "to_sephiroth":   "Geburah (15)",
        "hebrew": "ה",
        "sephiroth": "Geburah",
        "path_name": "Outer 14 (reverse)",
        "astrology_sign": "Leo",
        "astrology_symbol": "♌",
    },

    15: {  # The Devil
        "name": "The Devil",
        "path": 16,
        "from_sephiroth": "Netzach (17)",
        "to_sephiroth":   "Tiphareth (16)",
        "hebrew": "ו",
        "sephiroth": "Tiphareth",
        "path_name": "Outer 15 (reverse)",
        "astrology_sign": "Virgo",
        "astrology_symbol": "♍",
    },

    16: {  # The Tower
        "name": "The Tower",
        "path": 17,
        "from_sephiroth": "Hod (18)",
        "to_sephiroth":   "Netzach (17)",
        "hebrew": "ז",
        "sephiroth": "Netzach",
        "path_name": "Outer 16 (reverse)",
        "astrology_sign": "Libra",
        "astrology_symbol": "♎",
    },

    17: {  # The Star
        "name": "The Star",
        "path": 18,
        "from_sephiroth": "Yesod (19)",
        "to_sephiroth":   "Hod (18)",
        "hebrew": "ח",
        "sephiroth": "Hod",
        "path_name": "Outer 17 (reverse)",
        "astrology_sign": "Scorpio",
        "astrology_symbol": "♏",
    },

    18: {  # The Moon
        "name": "The Moon",
        "path": 19,
        "from_sephiroth": "Malkuth (20)",
        "to_sephiroth":   "Yesod (19)",
        "hebrew": "ט",
        "sephiroth": "Yesod",
        "path_name": "Outer 18 (reverse)",
        "astrology_sign": "Sagittarius",
        "astrology_symbol": "♐",
    },

    19: {  # The Sun
        "name": "The Sun",
        "path": 20,
        "from_sephiroth": "Malkuth (22)",
        "to_sephiroth":   "Malkuth (20)",
        "hebrew": "י",
        "sephiroth": "Malkuth",
        "path_name": "Outer 19 (reverse)",
        "astrology_sign": "Capricorn",
        "astrology_symbol": "♑",
    },

    20: {  # Judgement
        "name": "Judgement",
        "path": 21,
        "from_sephiroth": "Malkuth (22)",
        "to_sephiroth":   "Malkuth (20)",
        "hebrew": "י",
        "sephiroth": "Malkuth",
        "path_name": "Outer 20 (reverse)",
        "astrology_sign": "Aquarius",
        "astrology_symbol": "♒",
    },

    21: {  # The World
        "name": "The World",
        "path": 22,
        "from_sephiroth": "Malkuth (22)",
        "to_sephiroth":   "Malkuth (22)",
        "hebrew": "י",
        "sephiroth": "Malkuth",
        "path_name": "Outer 21 (reverse)",
        "astrology_sign": "Pisces",
        "astrology_symbol": "♓",
    },
}

# ------------------------------------------------------------------
# Quick demo: pretty‑print the table with zodiac symbols
# ------------------------------------------------------------------
if __name__ == "__main__":
    header = f"{'ID':<3} {'Card':<15} {'Path':<5} {'From':<20} {'To':<20} {'Hebrew':<6} {'Astro':<8}"
    print(header)
    print("-" * len(header))
    for cid, card in sorted(tarot_to_tree.items()):
        print(f"{cid:<3} {card['name']:<15} {card['path']:<5} {card['from_sephiroth']:<20} {card['to_sephiroth']:<20} "
              f"{card['hebrew']:<6} {card['astrology_sign']:<6}{card['astrology_symbol']:<2}")
