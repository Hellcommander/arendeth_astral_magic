# Changelog

## Unreleased (2026-11-14)

### Fixed (2026-12-19)
- All five Astral-Bound armor recipes now use prepared components made one-for-one from finished armor at the Alchemy Table. Recipe unlocks, outputs, and the Crystalized Astral Wisp requirement are unchanged. Old pieces without the action must be replaced with newly generated armor.

### Fixed (2026-12-05, found by a scan of effect names against the 0.10.7 game; not yet tested in game)
- The four Astral Sidestep amplifiers now shift you sideways (move_to_side, the game's own key; move_side did nothing).

### Added
- Custom sound effects for 26 abilities (Stable Audio, built from Noise Alchemy / Dark Fantasy Studio reference sounds; credit in the mod description). Mod combat sounds are new to Soulash 2, so please report any ability that plays no sound.
- Optional Soulash Extender version (needs the Variants, ExtraEffects and EffectValues plugins): Rupture Spark Trigger becomes a Rupture Spark Pulse whose Magic Power-scaled force calls one Shatterfrost Surge per 5 stacks (up to 10), and Shatterfrost Sparks and Astral Wisps are empowered by your Magic Power (Astral Empowerment: +1% damage and +1 Endurance per 4 Magic Power). Not yet tested in game.
- Rare encounter Stargazer's Spire (peak / high mountain) with a recruitable Astral Adept (replaces an old locations block the game never read).
- New mod icon, Workshop thumbnail and skill icon.
- Unique icons for Storm Burst Charge, Gale Thrust, MiniCyclone, Pebble Toss, Stamina Burning Light Trigger, the Living Storm/Wind/Flame/Stone passives, the 4 Astral-Bound armors, Crystalized Astral Wisp and the 4 Wisp-Bound cores.
- Idle animations for the Civilized Air, Earth, Fire and Storm Elementals, the Pixie and the Crystal Cage Bar.

### Changed
- Mod description now states that the mod was implemented with the aid of AI tools.
- Frostburn now stacks up to 20 (was 9999), like Void Corrosion. Not yet tested in game.

### Fixed
- Empowered Shatterfrost gave +200 Magic Power per Shatterfrost Spark; vanilla Hell gives 10. Now 10. Not yet tested in game.
- MiniCyclone's tooltip showed a raw ::damage_type token.
- Astral Overdrawn had a resistance with no damage type, which can crash the game when a character under it takes damage; it now lowers frost resistance.
- Frosty Trigger, Rupture Spark Chain, Shatterfrost Collapse, Astral Frost Charge, Rupture Spark Trigger and Summon Astral Wisp Swarm did nothing extra on hit: their stacks pointed at abilities, and turn_damage_to_stacks in an ability's effects is ignored by the game. They now use trigger stacks that land on each creature hit and make you cast Frosty Trigger, Shatterfrost Surge or Stamina Burning Light Trigger at it; Frosty Trigger adds a frostburn stack per hit. Astral Rupture now triggers Rupture Spark Trigger, whose hits call Shatterfrost Surge to summon the Rupture Sparks. Not yet tested in game.
- Air Burst Charge pointed its stacker at the vanilla Lightning ability; a new Lightning Cast stack now casts it on each creature hit. Stacker entries are moved from effects to effects_keys, where the game reads them. Not yet tested in game.
- With the Soulash Extender (ExtraEffects plugin), Astral Collapse and Astral Frostline now give you their Astral Fatigue stack once per cast. The plain game puts a stack meant for you only on creatures the ability hits, so it never landed. Not yet tested in game.
- The Astral Magic Hall did not show up in the build list: it had no building group or minimum area, which every buildable vanilla building has. It is now listed under Military, with a minimum area of 30. Not yet tested in game.

## Earlier history

- 2026-10-25: Fix Shatterfrost Surge trigger references
- 2026-10-23: Expand elemental abilities and crafting
- 2026-10-19: Add dedicated races for magical beings
- 2026-10-17: New art and icons generated via my local sd pipeline and new animations that are more fitting then just reusing the game animations
- 2026-10-12: Finally no errors and plenty of features spent more then 2 days fixing and implementing
- 2026-10-09: Removed astral frost aura from milestones this was meant for astral windstorm barrier it is now properly reconnected and stackers are set to properly use the effect key for stacker (since it had to be manually assigned since editor doesn't allow selecting non ability stackers
- 2026-10-08: Mod is using placeholders from my other mod and a new icon from ms designer but at least game does not crash on starting a character with the skill
- 2026-10-08: Error from locations fixed
- 2026-10-07: Trainer working
- 2026-10-04: Proper Milestone recipes to craft the omega wisp
- 2026-10-04: Update book of astral magic now as learnable recipe
- 2026-10-03: Finally ready with placeholders from the game
- 2026-10-01: Added many things
- 2026-10-01: Many new passives and augments
- 2026-10-01: First Release just missing most of passives, augments, and stackers
