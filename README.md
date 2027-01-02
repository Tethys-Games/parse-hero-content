# Parse Hero content

This repository owns the editable M4 catalog and modules. Contributors maintain
descriptive paths, local definition names, explicit exports and exact dependency bindings.
The application derives immutable revisions and canonical artifacts; generated
manifests and release indexes are not contributor files.

The local candidate uses compiler126 on the matching application branch and `workshop_3`.
It includes the previous 40 plays and [22 Forever practices](docs/forever/README.md)
across Hyjal and Barrow. The guide links each design ID to its editable encounter.
The published compiler89 validator covers the frozen public content.
The [release catalog](release-workspace.json) lists the available practices.
Each play in [the workspace](workspace.json) selects a named Encounter and
the Class roots offered for practice.
Each encounter owns its map. Roles, floor geometry and interactions refer to named
sites on that map. The prepared Session records their exact owners.

In `classicwow-aq40-cthun`, stay ahead of the sweeping ray, keep the outside
defense intact and time the trip to the inner chamber.
[C’Thun practice guide](docs/cthun.md)

Select `classicwow-naxxramas-maexxna` to practice rescues on the web wall.
Break the right cocoon, clear the spiders before Web Spray and decide
when to trigger enrage. [Maexxna practice guide](docs/maexxna.md)

In `classicwow-naxxramas-thaddius`, balance a pair of kills and read each
charge before changing sides. [Thaddius practice guide](docs/thaddius.md)

In `classicwow-naxxramas-sapphiron`, spread for Icebolt and take shelter
behind the actual frozen target. [Sapphiron practice guide](docs/sapphiron.md)

In `classicwow-naxxramas-kelthuzad`, guard the center, bind a controlled ally
and share three Guardian bindings. [Kel’Thuzad practice guide](docs/kelthuzad.md)

In `classicwow-bwl-nefarian`, hold two doors and gather for
the landing. Three announced calls change how you finish.
[Nefarian practice guide](docs/nefarian.md)

In `classicwow-aq40-viscidus`, land frost hits, switch to melee to
shatter the frozen target and finish the returning globs.
[Viscidus practice guide](docs/viscidus.md)

In `classicwow-aq40-twin-emperors`, compare the damage families,
recover both positions after a crossing and handle a marked scarab.
[Twin Emperors practice guide](docs/twin-emperors.md)

In `classicwow-zulgurub-thekal`, prepare the council, down all three
together and handle the tiger form without leaving any adds alive.
[Thekal practice guide](docs/thekal.md)

In `classicwow-zulgurub-mandokir`, stop new attacks and movement under
Gaze, then move clear at release. Decide when to defeat the raptor.
[Mandokir practice guide](docs/mandokir.md)

In `classicwow-naxxramas-faerlina`, preserve the countermeasures and direct a
Worshipper while you continue playing. [Faerlina practice guide](docs/faerlina.md)

Select `classicwow-zulgurub-jindo` to practice choosing targets.
Free a teammate, keep a useful curse long enough to attack shades
and escape the skeleton pit. [Jin'do practice guide](docs/jindo.md)

Select `classicwow-naxxramas-loatheb` to practice sharing Fungal Bloom.
Choose who stands near each spore and time your own recovery and
protection between Dooms. [Loatheb practice guide](docs/loatheb.md)

Select `classicwow-naxxramas-grobbulus` to practice placing poison clouds.
Carry Mutating Injection clear of the route, dodge Slime Spray and
return through an open flank. [Grobbulus practice guide](docs/grobbulus.md)

Select `classicwow-zulgurub-gahzranka` to practice choosing a landing.
Reach the basin before Massive Geyser launches you, then find a safe
flank for the next Breath. [Gahz'ranka practice guide](docs/gahzranka.md)

Select `classicwow-naxxramas-gluth` to kite Zombie Chow while damaging
Gluth. When Decimate lands, finish the wounded pack before it feeds him.
[Gluth practice guide](docs/gluth.md)

Select `classicwow-aq20-buru` to practice kiting a pursuer into a blast.
Break three eggs close enough to strip the shell, then defeat Buru and
all the hatchlings. [Buru practice guide](docs/brood-pool.md)

For energy denial, select `classicwow-aq20-moam`. For the short flank and
handoff drill, select `classicwow-blackwing-lair-ebonroc`. Both offer either
Basic class and optional tools at the entrance. [Practice notes](docs/energy-and-handoffs.md)

In [Broodlord](modules/classicwow/blackwing_lair/encounters/broodlord.phenc),
cross the suppression room and earn the checkpoint before fighting the boss.
In [Chromaggus](modules/classicwow/blackwing_lair/encounters/chromaggus.phenc),
use cover during breaths and choose the right removal for each affliction.
In solo play, watch the ally as well as your own effects.

For the original Razorgore and Patchwerk exercises, see
[Blackwing Lair](modules/classicwow/blackwing_lair) and
[Naxxramas](modules/classicwow/naxxramas).
Edit the map's `human_entries` set to change the ordered positions
bound by a Pull's `entry_sites`. The first Blackwing attack and control definitions
are private to its module. War Stomp combines 70 damage and one second of Stun
for each human inside its six-metre tell. The cast takes 1.5 seconds.

The workspace play `classicwow-blackwing-lair-razorgore` currently exercises
four opening spells, the frozen Guardsmen and the protected Razorgore body.
Each human home starts with 1,200 health. Grethok has 220 health per frozen human.
The integrity expression uses `400 + 100 * min(N, 4)`. Razorgore starts with
500 integrity solo and gains 100 for each additional human up to 800.
His defeat while allied loses the attempt. Egg Work starts after Grethok and
every Guardsman selected at Pull have actually died. Arcane Missiles has a half-second
windup and three 25-damage pulses. Grethok offers it twice in each 20-second
cycle. Slow, Dominate Mind and Greater Polymorph each have one opportunity.
Dominate Mind casts for two seconds. At one frozen human the controlled home walks toward
Grethok's floor position for two seconds. Group Dominate lasts four seconds
and shares a one-victim limit with Greater Polymorph. The Dragon Sleep,
Interrupt and Cleanse Magic racks accept voluntary claims. Dragon Sleep and
Calm Dragonkin use the same damage-breaking effect. The Death Talon Dragonspawn
accepts Sleep and rejects movement Slow. The `objective_group eggs` declaration
binds the ordered `eggs` site set. Its counts select six, eight or twelve
stationary world objects at Pull for one, two, or three or more humans.
During Egg Work, right-click the orb from within 2.5 metres to claim Razorgore
for up to 18 seconds. Your home stays where you left it and can take damage.
Release control to return early. Mind Exhaustion lasts 16 seconds from the
actual return and applies to the player who held the orb. Another player in
range can claim it. While controlling Razorgore, right-click a remaining egg
to select it, then use Destroy Egg from within 2.5 metres. The 2.5-second
cast breaks on voluntary movement. Committing the removal starts a six-second
cooldown on Razorgore. Destruction counts when the world applies it and credits
the player who started the cast. A new controller inherits the remaining
cooldown and can select any remaining egg. Calm Dragonkin uses the same Sleep effect as the rack.

The orb binds `voluntary_control.orb_turn`. That policy selects the frozen
recipient, phase, duration and personal exhaustion. The separate
`objective_action` binds `member.destroy_egg` on the Razorgore role to the
eggs group in Egg Work. Each cast selects one actual remaining egg.
Razorgore also carries Cleave and Fireball Volley. Cleave takes one second
and strikes wave attackers in a four-metre, 90-degree cone. Volley takes two
seconds and samples wave attackers within twelve metres when it releases.
The four stone pillars block that line of sight. The base hits are 60
physical and 70 fire. Both multiply by the party size divided by four,
rounded up. Their six- and eight-second cooldowns belong to Razorgore.
The last applied egg closes Egg Work when the protected body survives and a human remains before the deadline. The same life becomes hostile with 250 health per frozen human up to 65,000. The same body walks back to the center. Cleave, War Stomp and Fireball Volley start one, four and seven seconds after its arrival and repeat every 26 seconds. At 11.5 seconds the boss warns the living human closest to a point five metres ahead. Conflagration holds that human for six seconds. Each second it deals 20 fire damage to the bearer and nearby humans. Watch the three-second turn warning after application and give the bearer room. The first reinforcements are due six seconds into Egg Work. Seven more
batches follow at twelve-second intervals. The Pull selects one attacker per
human per batch, up to four. Living and arriving attackers share a cap of
two per human, up to eight. At one human a Legionnaire has 65 health, a Mage
has 70 and a Dragonspawn has 85. A Ranged Attack plus four ordinary Curse
pulses deals 80 damage. A solo Dragonspawn needs another five damage. A full room delays arrivals. In solo play a
due Mage waits while you actually hold the orb. A later non-Mage can enter
before it. Entrants are targetable for 1.5 seconds before they attack.

Guardsmen and Legionnaires deal 25 physical damage with their frontal
Cleave. Mages cast a 20-damage Fireball at a human home. Dragonspawn deal
35 physical damage with Heavy Strike to the protected boss and switch to
humans in Final Combat. Sleep can hold a
Dragonspawn until positive damage wakes it. An attached Curse can wake it
on its next damaging pulse. End the attempt by defeating the final boss
and every surviving attacker before the deadline.
[Opening](modules/classicwow/blackwing_lair/encounters/razorgore.phenc)

Select `classicwow-naxxramas-patchwerk` in the authoring workshop to inspect
the Construct Quarter trial with the Melee or Ranged Basic class. The encounter
sets the shared requirement to 1,200 per human frozen at Pull. The station's
`receiver = work` declaration gives it an offensive target without a health
pool. The two phase durations are 60 and 15 seconds. Keep attacking after
reaching the requirement. The result shows the party total, individual work,
last-segment contributions and resources. [Encounter source](modules/classicwow/naxxramas/encounters/patchwerk.phenc)

The same Basic attacks apply to a training target, a hostile encounter life
and the work station. Melee Attack deals 50 for 8 resource. Cleave deals 75
per target for 16 and can fit inside Attack's two-second cooldown. Ranged
Attack deals 40 for 12 after its cast and projectile travel. Curse costs 12,
can switch targets every second and deals 10 every two seconds for eight
seconds on each target. Refreshing the same caster's Curse preserves its
pulse clock. Recover restores up to 40 for either class. Tune these numbers
in the shared Basic definitions. [Basic abilities](modules/basic_classes/abilities)

From the matching application checkout, inspect Lucifron with
`python tools/workshop.py author inspect --input ../parse-hero-content/workspace.json --play classicwow-moltencore-lucifron`.
Use `author check` with the same workspace to validate edits. The local release
catalog is `release-workspace.json`. The three training plays also use
`practice-workspace.json` and `practice-release-workspace.json`. For a
class-only check, `class-library-workspace.json` validates the complete Basic Classes library. [Editable classes](modules/basic_classes/module.phpkg)

The four Resonance qualification plays share `resonance-workspace.json`. Run
`python tools/workshop.py author inspect --input ../parse-hero-content/resonance-workspace.json --play resonance-trial`
from the matching application checkout. Standing Wave binds its field centers at its grant and proves escape from the active geometry. Antiphonal Trial selects the guarded and late roles at Pull. Hover Trial follows its five map points and Ground Warning uses its two strip centers. [Resonance source](fixtures/resonance_discipline/module.phpkg)

The three plays in `flight-workspace.json` use the same editable
Onyxia and Resonance modules. To inspect the boss's four ground states and
flight ownership, run `python tools/workshop.py author inspect --input ../parse-hero-content/flight-workspace.json --play classicwow-onyxia`
from the matching application checkout. [Onyxia practice](docs/onyxia.md)

Edit source and open one PR. Trusted CI validates that original candidate read-only.
On Windows, `ph-content.cmd check` is the optional local convenience command using
the same pinned managed preparer. Native M5 accepts these same authored modules and
their dependency closure, or the same exact portable/baseline bindings. See
[Contributing](CONTRIBUTING.md) and [Maintainers](docs/maintainers.md).

The public check includes selected-tree metadata and cold browser acquisition planning.
It validates the complete original candidate inventory without querying a moving main.
Safe path moves preserve identity; excessive selected metadata or ancestor depth fails
with a source diagnostic before public acceptance. Rate-limit availability is separate.

The compiler41 distribution is historical. The local catalog also contains the Molten Core and Onyxia practices.
[Play Garr locally](docs/garr.md) or
[play the Lucifron control candidate](docs/lucifron.md), [play the Magmadar fear/Frenzy candidate](docs/magmadar.md), [play the Gehennas healing/Stun candidate](docs/gehennas.md), [work on Sulfuron's heal coverage](docs/sulfuron.md), [inspect Golemagg](docs/golemagg.md), [work on Shazzrah](docs/shazzrah.md), [inspect Majordomo](docs/majordomo.md), [play Geddon](docs/geddon.md), or [play Ragnaros](docs/ragnaros.md).

For class composition tests, select a named play from
`composition-workspace.json` with the workshop author command. Each release encounter in this workspace pairs
Wavebinder and Ranged with the release play's encounter and map. Wavebinder's
four bindings spend resonance on split Physical bolts, a Magical contact strike
and a three-installment seeking Spell, then recover resource and remove its own
resonance modifier. Its fifth declared action removes the applying life's ringing
effect from a selected target. The release workspace continues to select both Basics.
The separate `resonance-trial` selects its own practice floor and moving
resonator. A player can acquire Lifting Chord and Standing Wave there. These
context actions exercise a following expiry and a finite escalating channel
through ordinary supplemental bindings. The unrelated `antiphonal-trial` changes availability of the same resonator on a three-second interval. Its exact clocks expose paid windups, attached modifiers and resource pulses across both boundaries.

Each module declares `edition = workshop_3` once. Definitions use a kind and a
local name, such as `class melee`. A named typed section places the variant
before the name, as in `[resource/bounded_int energy]`. Callable and passive
memberships belong in the actor's `abilities` list. The training module imports
the Basic Classes Curse as `basics/curse`. Molten Core and Onyxia own
their encounters, maps and NPC definitions. A label such as `physical` has the same meaning across modules in its damage domain. Each play resolves its own exact dictionary.

The three retained public entries are `training-dummy` (Training Dummy),
`grant-practice-melee` (Melee Opponent Practice) and `grant-practice-ranged` (Ranged
Opponent Practice). Each retains both Basics in one immutable Session. A participant's
personal choice does not change that Session's identity. The candidate entries
`classicwow-moltencore-garr`, `classicwow-moltencore-lucifron`, `classicwow-moltencore-magmadar`, `classicwow-moltencore-gehennas`, `classicwow-moltencore-sulfuron`, `classicwow-moltencore-golemagg`, `classicwow-moltencore-shazzrah`, `classicwow-moltencore-majordomo`,
`classicwow-moltencore-geddon`, `classicwow-moltencore-ragnaros` and
`classicwow-onyxia` also admit both Basics in one Session.
Lucifron selects both Basics, one shared enemy kit and one solo-proxy kit; retained Garr
definitions validate without occupying another active kit.
The production dummy retains 60,000 health and a three-second respawn. Older Training,
Context/Mobile Scout, Visitor/Frost and quick-dummy source now belongs to maintained
application development fixtures, outside this production repository.
Only locally owned classes and encounters can be exported for the chooser.
A declared direct dependency alias permits typed references to helpers owned by that exact module. Private helper
definitions are validated even when the current play leaves them unused.
The [application Authoring Manual](https://github.com/Tethys-Games/parse-hero/blob/codex/classic-v02-capability/docs/authoring/README.md)
contains the language reference.

The compiler68 migration compared the previous editable tree `f9f4015b` using
the frozen application `cc135cac`. Its compiler67 predecessor is preserved at
application `d8234976` and content `0735d30f`. The public compiler89
reader uses identity algorithm 4. [Workshop record](https://github.com/Tethys-Games/parse-hero/blob/alpha/a3-a4-authoring-workshop/docs/runbooks/authoring-workshop.md)

Both grant practices start the player and enemy at 1,000 health. Right-click each
pedestal to learn its utility on keys 5 and 6. Basic offense occupies keys 1 and 2.
Recover on key 3 restores 40 resource with a six-second cooldown, including from depletion. Key 4 is empty.
Melee Attack deals 50 for 8 resource every two seconds. Cleave deals 75 per
target in its four-metre cone for 16 resource on an 8.5-second cooldown.
Ranged Attack deals 40 for 12 resource after a two-second cast and projectile
travel. Curse costs 12 per target, has a one-second cooldown and can deal four 10-point ticks over eight
seconds. A Ranged player can keep Curse ticking on several separated targets
within twelve metres. Key 4 stays empty. The NPC practice Curse uses the
same periodic effect. Private training attacks and utility grants cost zero.
Melee grants Slow (50% for five seconds; 12-second cooldown) and held Defend
(one second, rooted and immune; 30-second cooldown). Ranged grants Interrupt
(2,500 mm; six-second cooldown) and friendly/self Dispel (12,000 mm; eight-second cooldown).
Slow's range is 12,000 mm. All four utilities cost zero resource. Dispel requires an
explicit friendly or self selection and consumes nothing when no eligible effect exists.
The ranged enemy's projectile casts for three seconds and cools down for four;
Curse cools down for twelve. It retains a three-metre retreat goal only while both
actions cool down. Invalid or stalled goals exhaust five candidates and hold.
The selected opponent and two Basics occupy three installed kits; the sibling opponent
remains fully validated source but is inactive. The independent application fixture
imports `practice/slow` for its alternate delivery; no effect copy is required.

The supported closure is at most 256 canonical source records and 384 KiB, including
all private definitions, module manifests and the selected descriptor. Inspect each
play's complete closure to measure its remaining capacity under the same byte bounds.
Ordinary content edits reuse a compatible validator. Application workshop authors can
use `python tools/workshop.py check` to build the shared reader incrementally and check
their configured content checkout without publishing a kit. Existing published kits remain
available for public contributors and exact rollback.

Authored definitions, generated representations, documentation and helpers retain
[MIT](LICENSE) terms. Contributors retain copyright; commercial reuse outside
Parse Hero is permitted. Validator binaries retain their scoped free-use terms in
[NOTICE.md](NOTICE.md). Application implementation and branding remain separate.

Use `dependencies = [basics]` to declare the exact module alias. In a typed effect field, `basics/curse` resolves the effect owned by Basic Classes. A class declares Boolean
`player_selectable`. Edit `modules/training_encounters/encounters/melee_practice.phenc`
and explicitly restage the `grant-practice-melee` play.
