# Forever · Time-Lost Battalion

[HS03 encounter](../../modules/forever/hyjal/battalion/encounters/battalion.phenc) · [Verdant Labyrinth](../../modules/forever/hyjal/battalion/maps/battalion.phmap) · H3U, H3T, H3M · 17-human reference · 185 s design pace · 300 s deadline.

Keep an open line across the west gap and leave the fire exit clear. Use the camp supplies for Magic Cleanse, Poison Cure and Sweep. Damage before withdrawal matters. A commander with less work left on return may die before repeating a dangerous attack. Defeat all three to win. Human health and recovery are 1,000 and 26 HP/s. Each of the three defenders has 2,000 health and restores 76 HP/s.

## Handoffs

- `vaelorian`, `basaltus` and `astraea` have 810, 880 and 715 work per human. At 405, 440 or 357 remaining per human the incoming commander starts after three seconds. The previous one stays available for seven more seconds unless defeated. The half point on Astraea rounds down before attendance scaling.
- Each `*_leaves` window withdraws the existing body. The first defender holds Vaelorian or Astraea, the second takes Basaltus and the third gathers loose troops or provides relief. The reserve has to reach a commander to taunt.
- `vaelorian_returns` starts beside the back line, then the other return windows wait for the preceding defeat and at least four seconds from its return. Defeated lives stay defeated. Ordinary retreat preserves remaining work, generation and threat. Visit attacks restart from their local entry offsets. The underlying basic attack cadence uses the encounter clock.

## Vaelorian and the west gap

- `kindling` at +14 s marks up to five players, scaled by attendance. Cleanse or separate before the pulses. At +21 s `brand` hits the current target and requests relief. A free defender moves to `fire_exit` or `far_exit`. Five seconds later a 30 s pool opens where the bearer actually stands.
- At +32 s `demon` clears the struck life’s threat and requests a fresh handoff. For 12 s the stronger `fel_cut` replaces `cut`. `chaos` marks positions at +36 s for a hit two seconds later within eight yards. Spread before the warning lands.
- `troops` starts at 21 s and repeats every minute through 261 s. Each packet has an Archer, Huntress, Bear, Dryad and Sapling. A second Archer joins at two humans. Each troop has 18 work per human, giving 90 solo or 108 per human with the extra Archer. Focus Archers, cure the Dryad’s poison and sweep clustered troops.
- `glaive` starts at 26 s with 19 opportunities at 15 s intervals. The oldest active Huntress leads the chain. It locks the closest eligible body within 18 m for one second, then can strike up to three distinct bodies for 60, 70 and 80. Leave eight yards between recipients. A leader killed during the warning loses that attack. An empty cohort skips it.

## Basaltus and Astraea

- `boulder` at +15 and +36 s locks the farthest player and sweeps the line. `avalanche` warns at +27 s. Get clear of edges before the full-room hit launches players and defenders nine yards.
- `bloom` at +10 s starts on a player. Magic Cleanse after two seconds passes it to the nearest eligible player or defender for a fresh five-second fuse, up to four passes. Otherwise the bearer drops a one-minute pool. Its first 100 ms push outwards up to ten yards before the sustained damage continues alone.
- `rend` starts at +14 s, up to four times 13 s apart. Each landed strike requests relief before the ten-second burst. At +28 s `aegis` absorbs 100 per human. Break it to stop new bolts and pass excess damage through. The practice window expires after 18.5 s.

Exact withdrawal timing, the demon handoff and threat reset, Bloom reuse and movement, troop attack values, and camp posts are practice interpretations. The field uses a planar push and collision still applies. The demon phase changes the weapon and damage. A separate transformed illustration is outside this module.
