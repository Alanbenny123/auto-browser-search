#Single browser window search

import pyautogui as pya
import time

def autosearch(search_queries, delay=3):
    pya.hotkey('alt', 'tab')  

    for query in search_queries:
        # Simulate typing the query
        pya.write(query, interval=0.20)
        pya.press('enter')
        time.sleep(delay)
        pya.hotkey('ctrl', 'l')

searchstrings = [  "man of steel","neymar",
                    "SilverMoon", "ElectricDream", "WhisperingWind", "CrystalCave", "VelvetNight",
                    "EmeraldForest", "RubyHeart", "ronaldo", "DiamondDust", "CosmicVoyage",
                    "StardustEcho", "DragonFire", "ThunderStrike", "OceanBreeze", "DesertStorm",
                     "alram"
                ]
autosearch(searchstrings, delay=5)

"""
#two browser windows search

import pyautogui
import time

def auto_search_in_two_edge_windows(search_queries_1, search_queries_2, delay=3):
   
    pyautogui.hotkey('alt', 'tab')  
    for query in search_queries_1:
        pyautogui.write(query, interval=0.1)
        pyautogui.press('enter')
        time.sleep(delay)
        pyautogui.hotkey('ctrl', 'l')

    # Switch to the second window
    pyautogui.hotkey('alt', 'tab')  # Switches to the second Edge window
    for query in search_queries_2:
        pyautogui.write(query, interval=0.1)
        pyautogui.press('enter')
        time.sleep(delay)
        pyautogui.hotkey('ctrl', 'l')

# Example search strings
search_strings_1 = [   "an ogf st","man of steel","neymar",
                  "ApplePie", "BlueSky", "QuantumLeap", "MysticRiver", "GoldenSunset",
                    "SilverMoon", "ElectricDream", "WhisperingWind", "CrystalCave", "VelvetNight",
                    "EmeraldForest", "RubyHeart", "SapphireSea"]
                  "DiamondDust", "CosmicVoyage",
                    "StardustEcho", "LunarEclipse", "SolarFlare", "GalacticQuest", "NebulaGlow",
                    "PhoenixRise", "DragonFire", "ThunderStrike", "OceanBreeze", "DesertStorm",
                    "ArcticBlaze", "TropicalWave", "ForestWhisper", "MountainPeak", "RiverFlow",
                    "alram","alram is cleared"]
search_strings_2 = [   "an ogf st","man of steel","neymar",
                  "ApplePie", "BlueSky", "QuantumLeap", "MysticRiver", "GoldenSunset",
                    "SilverMoon", "ElectricDream", "WhisperingWind", "CrystalCave", "VelvetNight",
                    "EmeraldForest", "RubyHeart", "SapphireSea", "DiamondDust"]
                 "CosmicVoyage",
                    "StardustEcho", "LunarEclipse", "SolarFlare", "GalacticQuest", "NebulaGlow",
                    "PhoenixRise", "DragonFire", "ThunderStrike", "OceanBreeze", "DesertStorm",
                    "ArcticBlaze", "TropicalWave", "ForestWhisper", "MountainPeak", "RiverFlow",
                    "alram","alram is cleared"]

auto_search_in_two_edge_windows(search_strings_1, search_strings_2, delay=6)

"""