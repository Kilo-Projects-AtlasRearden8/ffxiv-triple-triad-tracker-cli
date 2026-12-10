Problem: FFXIV Triple Triad players want to track which cards they have won from which opponents under which rules, but the game does not log match history. A concrete example: after a Gridania session, Dylan wants to remember that he won the "Cactuar" card from "Punchtard" using Open rules on Tuesday, but he has to rely on memory because nothing records it.
Who: FFXIV players who play Triple Triad card games against NPCs and other players, especially collectors tracking card acquisition.
Today: They rely on memory or scattered handwritten notes, so they forget which cards they won, from whom, and under what rules, causing duplicate trades and missed collection targets.
Alternatives: A generic spreadsheet lacks FFXIV-specific structure and requires manual column upkeep; a full game-tracking site like GamerTracker is web-only, requires an account, and is not local-first.
Why this wins: A small offline Python CLI stores matches in local JSON, exports CSV for spreadsheets, needs no account or network, and includes tested match-logic code.
VERDICT: BUILD
