# Moam and Ebonroc practice

These two local plays use the same Basic classes as Training Dummy. At the
entrance, claim the tools you want from Supplies before pulling. Retry starts
a fresh attempt, so claim them again. Timings below start with combat.

## Moam

Choose `classicwow-aq20-moam`. You have 120 seconds to defeat Moam and
all the fiends. A surviving player can finish after a teammate goes down.

Every five seconds Moam takes up to ten energy from the party. He can
only gain what the selected players actually lose and what his pool can fit.
Use Recover to keep attacking. A class without a pool loses nothing to this
check. The conduits still feed him. They cycle east, west and north with
seven, nine and eight seconds between transfers. Each can add up to 23 energy.

| Key if claimed | Decision |
| --- | --- |
| 5 · Siphon | Spend 1.5 seconds removing up to 35 energy. You can use it again after nine seconds. Let energy accumulate enough to make the cast worthwhile. |
| 6 · Interrupt Transfer | Get within 2.5 metres of the lit conduit and press before its transfer. Only that transfer stops. |
| 7 · Bind Fiend | Stop a selected fiend for twelve seconds. It takes no damage during the hold. Each holder can bind one fiend at a time. |
| 8 · Release Bind | Select the fiend you bound and free it early. The group can now hit it, and it can cast again. |
| 9 · Interrupt | Select a casting fiend. Stop its explosion if you cannot leave the ring. |

The party has 100 shared charges. Siphon and Interrupt Transfer each spend
one on use. The other three tools are free. Taking a tool from Supplies
does not spend or refill charges.

**Solo route.** Start on Moam. Step beyond 3.4 metres during Trample.
Try stopping the first eastern transfer, then weave Siphon between attacks.
The first five transfers arrive at 7, 16, 24, 31 and 40 seconds. The lit
pillar shows which one is next. Its ring shows where Interrupt Transfer works.
At 100 energy a two-second warning precedes a 640-damage blast and launch.
If Siphon is ready, start it within the first half-second of that warning.
One blast leaves a full-health player alive. A second can end the attempt.

At 42 seconds Moam turns to stone. Stop attacking him. Bind the eastern
fiend and focus the western one. Watch for the narrow Counterspell cone.
Finish a cast before it closes, move aside or delay starting your cast.
When the western fiend falls, release the eastern one if still bound. You
can also use Siphon during stone to prepare for Moam's return. Drains,
conduit transfers and the blast countdown pause while he is immune.

Moam returns when the last fiend dies or after 30 seconds in stone.
Any surviving fiends keep fighting. Even if Moam falls first, finish every
remaining fiend before time runs out.

**Ranged route.** Stop the first transfer from the eastern ring, then
move to the far side of the northern conduit. From there you can reach
both solo fiends while staying out of their explosions. Keep Curse on
healthy targets. If the shots already flying will finish a fiend, switch
to the other one. Stop sending shots at Moam a few seconds before stone
so they arrive while he can still take damage.

| Players at Pull | Fiends | Players selected at each drain |
| ---: | ---: | ---: |
| 1 | 2 | 1 |
| 2 | 3 | 1 |
| 3 | 4 | 1 |
| 4 or more | 5 | 2, sharing the ten-energy request |

**Group route.** Split conduit duty and Siphon casts to avoid spending
two charges to empty a nearly empty pool. If one player handles Siphon,
three full casts in the first 42 seconds remove 105 energy. That leaves
at most 90 at stone even if all five transfers land. Assign different
fiends to each holder. A missing player leaves that assignment open.
No helper joins.

[Encounter](../modules/classicwow/aq20/encounters/moam.phenc) · [Court](../modules/classicwow/aq20/maps/conduit_court.phmap)

## Ebonroc

Choose `classicwow-blackwing-lair-ebonroc`. Attack from the flank and
defeat Ebonroc within 90 seconds. Wing Buffet reduces the reference's margin.
A burst can turn the next Shadow Flame toward the leading player. Check
the actual warning. Keep attacking if your flank is still clear. Move if
threatened. If you claimed Threat Release, key 5 clears your attention
before the next attack aims. A warning already aimed stays where it was.

The two facing directions represent a handoff, with no tank NPC or solo
stand-in. Shadow marks the current reference at 13, 40 and 67 seconds.
Normally the handoff happens 1.5 seconds later, before the attack at
2.4 seconds. The middle handoff takes 3.2 seconds. The attack can then
hit the marked reference and restore up to 110 health to Ebonroc.
If he turns to a player instead, the marked reference escapes that hit.
Your own attacks never cause this heal. Stay productive through it.

[Encounter](../modules/classicwow/blackwing_lair/encounters/ebonroc.phenc) · [Attack schedule](../modules/classicwow/blackwing_lair/behaviors/ebonroc.phbeh)
