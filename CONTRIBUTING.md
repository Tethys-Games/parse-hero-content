# Contributing content

Edit the descriptive files under `modules/`. `release-workspace.json` lists entries;
`workspace.json` names its modules, plays and exact dependency bindings. Shared modules
have one physical owner. Keep local symbols and meaningful ordering. Paths, comments
and whitespace do not change a revision; gameplay and exact dependency changes do.
Do not enter generated IDs, module hashes or a revision argument, or commit `release.json`.

Use the compiler126 application candidate on `codex/classic-v02-capability` for these
files. The [source guide](https://github.com/Tethys-Games/parse-hero/blob/codex/classic-v02-capability/docs/authoring/generated-source.md)
and its [JSON view](https://github.com/Tethys-Games/parse-hero/blob/codex/classic-v02-capability/docs/authoring/generated-source.json)
show the editable fields and a checked example of each kind. The published
compiler89 kit and its trusted workflow stay on their existing pins.
The [Forever index](docs/forever/README.md) links every practice to its own module.
Keep shared milestones, party duties, grants and victory on the encounter. Follow the
role to its NPC and behavior for requests and independent decisions. Use an action to
bind a decision to a role and a shared opening or private clock. An ordinary request
uses the member's cast rules. A scheduled warning can overlap it. See
[Nythus](modules/forever/hyjal/nythus/behaviors/nythus.phbeh) and
[the two openings](modules/forever/hyjal/nythus/encounters/nythus.phenc). Try both starter kits without adding a class binding. Keep named
world actions on encounter tools. Test the intended response, a miss and a new attempt.

Use the shortest form that preserves identity and intent. A single fixed request
can name its `member` and `recipient` together. Keep a named invocation for a
choice, rotation, shared request or a distinct name. Put a recurring independent
attack on a behavior as a decision, its hit and pattern in an ability and its
lasting area or restraint in an effect. Keep timing on the decision when it always
travels with the actor. Use shared visits for coordinated or conditional openings.
For identical wave packets, check the expanded offsets, members and starting lanes.
An NPC with only free local actions can list its abilities directly. Preserve a
real pool or shared class when those are part of the kit.

Edit the individual source files here. If the module has a `module.pack`,
[refresh the derived copy](#keeping-a-packed-module-current) after the edit.

## Finding the right definition

Use a standalone file for each ordinary ability and effect. Match its local
name to its filename. Keep the directory and module in search results because
the same local name can exist in different modules. For example, a change to Curse
can start in three different places.

| Change | Owner |
| --- | --- |
| Change the action bar or bind a resource | [Ranged class](modules/basic_classes/classes/ranged.phclass) |
| Change the cost or legal targets | [Curse ability](modules/basic_classes/abilities/curse.phability) |
| Change the duration, interval or tick amount | [Curse effect](modules/basic_classes/effects/curse.pheffect) |

For an NPC, choose an installed member from its behavior. Mark only a
genuinely class-private body with `[ability name]`. Keep encounter-specific
tools on the encounter. Their costs must be free or paid by an encounter pool.
Describe tactics in tooltips and leave variable timing, cost and allowances
to the installed action.

Start a health-bearing NPC with a direct member for a self-contained free
action. Choose a class if the NPC needs a pool, a reusable kit or a specific
control or work contract. [Razorgore](modules/classicwow/blackwing_lair/npcs/razorgore.phnpc)
adds four actions to a shared installation. Check the effective order before
changing a binding. The [workshop commands](https://github.com/Tethys-Games/parse-hero/blob/codex/classic-v02-capability/docs/runbooks/authoring-workshop.md#find-an-authoring-rule-and-preview-a-change)
show the editable source, the members and grants in a linked play, and a
read-only preflight for exports, workspace plays and optional catalog listings.

## Local names and personal tools

Use the name expected by the field. For example, `policies = [control]`
selects a policy and `initial_state = control` selects a state. Keep
`group.shades` when a Pull can also name a single role. Keep dependency
aliases, labels such as `magical.fire` and keywords such as `self`.

For a single plain request, name the installed `member` directly on a
fixed policy as in [Mana Fiend](modules/classicwow/aq20/behaviors/mana_fiend.phbeh).
Use an explicit invocation for a recipient, shared choice or override.
Prefer exact percentages and degrees where supported. A stationary circular
movement zone needs its radius and height. Omit inactive box extents and
both motion fields as in [Brood Pool](modules/classicwow/aq20/maps/brood_pool.phmap).

A supply point can offer two to eight personal tools. Each record names a
local supplemental grant with an entitlement cooldown. See the
[supplies in Jin’do](modules/classicwow/zulgurub/encounters/jindo.phenc).
Supply `definition` for a different or imported ability, `resource` for
an encounter cost and `uses_per_attempt` for a finite allowance.
Keep full grants for offers shared across sites, paired claims or slot
alternatives. A player class never has to pay from its own resources.

## Checking range and pursuit

The ordinary staged
`[target/actor]` default is `range_metric = body_edge_3d`. It measures the
horizontal gap between body edges and keeps the vertical difference between
body midpoints. Choose `body_midpoint_3d` explicitly when center distance is
part of the mechanic. Pay attention to where a body first touches a warned
shape, including the sides of a cone. The visible art can extend past the puck.

On a route, keep `stop_distance_mm` for coordinate arrival. NPCs pursuing
another body close to contact by default. Set `pursuit_gap_mm` to leave
additional space. Check that the authored attack or interaction can still
connect at that distance. For an example, see the
[temple tiger](modules/classicwow/zulgurub/behaviors/temple_tiger.phbeh).
Set `prefer_non_stacking = true` to seek an open spot around the target.
This is optional and allows a shared spot in tight quarters.

Preserve encounter-specific return and contact rules, such as the glob
reaching Viscidus and a Worshipper moving to Faerlina. Test an unobstructed
approach, a blocked approach and a player walking into the NPC.

## Editing the door fight

Check the [Nefarian practice guide](docs/nefarian.md) before editing
the doors. Keep both lanes, the rally and the points used by the last
call separate. Check occupied doors, remaining adds at landing, split
Ward coverage and the real position of each reanimated body.

## Editing the frost cycle

Use the [Viscidus practice guide](docs/viscidus.md) to check the
frost and melee windows with one carrier each. Leave the centre
stationary and the eight return routes open. A glob that is alive
when it reaches the centre has earned no progress for the party.
Check actual return times and final contact on at least three lanes.

## Editing the twin hall

Keep the two named enemies and their daises aligned on a clear lane.
Try both walking routes in the [twin hall](docs/twin-emperors.md).
Keep real health maxima distinct through the cap. Check the shortest
melee route and the range of each opt-in attack from the far side.
A stationary scarab can obstruct the return. Leave both landings and
alternate approaches open. Test a live mutant and a delayed explosion.

## Editing synchronized groups

The two opening roles in [Thaddius](docs/thaddius.md) and the three
council roles in [Thekal](docs/thekal.md) share the same down timer.
Test both a timely last hit and a miss. Leave a short-range player enough
time to walk between targets. Supply separate arrival sites for the
successor and each group that may still be alive at the same time.

Keep the two exchange pads clear of the starting roles. Verify the
two sign positions can both reach the boss, and recheck group spacing
on the connecting routes whenever the contact radius changes.

## Editing Mandokir

Keep the two watch warnings, release intervals and actual whirlwind
casts separated. Test both outcomes for the raptor and the death of
the last player with and without a pre-Pull pact. The spirit site has
to be reachable during preparation. [Practice guide](docs/mandokir.md)

## Editing Faerlina

Keep the two personal actions on one pickup. The two-target minimum applies
to the available Worshippers, regardless of who operates them. Verify a
short-range flank, a wasted early spend, poison already in flight and a
second timely response. Keep the pursuit stop on the NPC behavior. Use the
encounter for the useful action range. [Practice guide](docs/faerlina.md)

## Editing Maexxna

Keep the first three [entry lanes](modules/classicwow/naxxramas/maps/web_chamber.phmap)
in the same order as the cocoons and victim ledges in
[Maexxna](modules/classicwow/naxxramas/encounters/maexxna.phenc).
Each group starts at the west end. A later cocoon on the same spot
has a fresh life. Check the low step on foot with both starters.
Try a rescue with ordinary attacks, then try the optional
[Web Cutter](modules/classicwow/naxxramas/abilities/web_cutter.phability).

Check one, two, three and four players to cover the solo ally and each
group size for Web Wrap. Six players reach eight spiders per wave.
Keep some of the first wave alive until the next one arrives and check
the delayed arrivals as places open. Compare a Spray above 30% boss
health with one after enrage. [Practice guide](docs/maexxna.md)

## Editing Jin'do

Keep the first two [shrine lanes](modules/classicwow/zulgurub/maps/shrine.phmap)
within reach of both starters. Each [packet](modules/classicwow/zulgurub/encounters/jindo.phenc)
starts with those lanes. The two wards have separate lives. Check that
the second can heal a shade that survived a premature cleanse. Walk
from the teleport anchor through the gap and back into the return circle.

The [keeper](modules/classicwow/zulgurub/behaviors/jindo.phbeh) offers
Hex to the solo observer first. The fallback selects a player on a
shared cooldown. Test both controls at once, then release each alone.
Keep the curse quota on a fresh state visit. Try one, two and three
players. Check that cleansing one bearer leaves the other free to
attack the same shade. [Practice guide](docs/jindo.md)

## Editing Loatheb

In [Loatheb](modules/classicwow/naxxramas/encounters/loatheb.phenc), each
packet uses the first few inlets in the [garden](modules/classicwow/naxxramas/maps/spore_garden.phmap).
Keep each inlet level with its west and east destinations. The solo ally
patrols only the west lane. Check that it can receive a bloom there and
that a later east kill can reach the player alone.

Keep one spare spore at every roster size. Test a missed kill, an ally
closer than the intended recipient and a successful second allocation.
Interrupt Timed Recovery by moving, then finish one cast and check the
minute lockout. Compare Doom with and without active protection.
[Practice guide](docs/loatheb.md)

## Editing Grobbulus

Keep both states of the [patrol](modules/classicwow/naxxramas/behaviors/grobbulus.phbeh)
on the same route with `enter = resume`. Walk the
[circuit](modules/classicwow/naxxramas/maps/containment_hall.phmap)
from the east station. Check that Injection can reach both flanks
throughout the turn and that the west proxy leaves a way back.

In [Grobbulus](modules/classicwow/naxxramas/encounters/grobbulus.phenc),
the starter and Spray reinforcements share the Fallout Slime template.
Keep their roles separate. Compare a clean dodge with a hit and count
the additional slimes. Test Injection expiry and Release Injection at
different positions, then return past an earlier cloud.
[Practice guide](docs/grobbulus.md)

## Editing Gahz'ranka

Keep the two bank edges in the [river map](modules/classicwow/zulgurub/maps/river_basin.phmap)
aligned with the landing rectangle on [Geyser expiry](modules/classicwow/zulgurub/abilities/geyser_expiry.phability).
The protected height is the support under the player's feet. Test just
inside and outside both edges. The encounter credits the first landing
from the hydra's mark. Avoid adding other sources of that mark.

Each visit to the [Geyser state](modules/classicwow/zulgurub/behaviors/gahzranka.phbeh)
offers several chances to mark different players. Keep the three-person
limit on the invocation. Leave time for the last marked player to land
before the hydra turns. Check the new front from both flanks, and keep
the arena within the 12 m target range. [Practice guide](docs/gahzranka.md)

## Editing Gluth

In [Gluth](modules/classicwow/naxxramas/encounters/gluth.phenc), each packet
selects a prefix of its eight Chow entries. The same positions in the
[kennel](modules/classicwow/naxxramas/maps/kennel.phmap) select the grates.
Keep the west approach clear of the two pillars and the feeding circle.
The station and fifteen live Chow fill the placement limit. At maximum
overlap the last incoming Chow waits for a place.

Time Decimate from each scheduled packet. Test both early kills and late
entries when changing the delay. Check that a solo Basic attack can finish
a reduced Chow, and that both classes can recover from a missed kill.
When editing [Frenzy](modules/classicwow/naxxramas/behaviors/gluth.phbeh),
keep the two Stomp opportunities inside its lifetime. Repack
`modules/classicwow/naxxramas` with the helper below.
[Practice guide](docs/gluth.md)

## Editing the Brood Pool

[Buru](modules/classicwow/aq20/encounters/buru.phenc) uses six stationary
health-bearing roles. Keep the order in `group.eggs`, the shell's `objects`
and the wave's `on_defeat` aligned. Pull selects the first four, five or
six eggs. Change an egg's position on the [map](modules/classicwow/aq20/maps/brood_pool.phmap).
Each wave starts at the defeated egg. The hatchling role's `nest` site
supplies its template placement.

When changing [egg health](modules/classicwow/aq20/npcs/buru_egg.phnpc) or
`prime_percent`, check that [Remote Egg Trigger](modules/classicwow/aq20/abilities/remote_egg_trigger.phability)
can finish a newly primed egg. Keep a viable route for the ordinary Basic
attacks. The trigger and the snare each match their own recipient label.
The [hatchling](modules/classicwow/aq20/npcs/hatchling.phnpc) also allows
Sleep. [Practice guide](docs/brood-pool.md)

## Keeping a packed module current

When a directory contains `module.pack`, update that file after any definition
edit, including whitespace. For example, from the repository root run

```
python tools/module_pack.py --write modules/classicwow/moltencore
python tools/module_pack.py --check modules/classicwow/moltencore
```

Commit the pack and the edited sources together. Each module still owns its
manifest, typed files and direct imports. The pack simply concatenates the
owned definitions in ordinal relative-path order. A nested module has its
own boundary. The client checks the pack and each individual Git blob.
The limit is 256 KiB. A module can omit the pack and use individual reads
when the complete public acquisition fits the request and byte limits.

The published validator remains compiler89. Use the matching local
`codex/classic-v02-capability` application validator for this candidate,
including pack freshness. Publication requires a separate release decision.

## Energy denial and reference handoffs

[Moam](modules/classicwow/aq20/encounters/moam.phenc) binds three surface
points to `[schedule/supply wells]`. Each record in `supply.sites` pairs a
`site` with its own `after_ms`. Keep those points separate from the five
fiend spawn sites. The encounter's private charges pay for Siphon and
Interrupt Transfer. Only the boss's [kit](modules/classicwow/aq20/classes/moam.phclass)
owns its energy. Keep `primary = false` and set `resource = energy` on
Trample. This keeps the pool out of ordinary primary-resource drains. Only the
encounter's scheduled sources and denial tools can change it before release.
Players can claim both tools with a depleted or absent native resource.
Neither claim adds a charge. The [Siphon action](modules/classicwow/aq20/abilities/siphon.phability)
declares `[payload/encounter]`. The grant supplies the drain or interrupt
in `on_commit`. An optional impact flash confirms payment without installing
a status or changing the user's incoming damage.

The Pull selects two through five fiends. Keep each one in both the late
group and the victory roster. The two [fiend cast pools](modules/classicwow/aq20/behaviors/mana_fiend.phbeh)
space explosions and Counterspell independently. [Bind Fiend](modules/classicwow/aq20/effects/bind_fiend.pheffect)
uses Banish with `owned_release = true`. This permits one live hold per
caster and one per victim. Bind and Release must refer to that same effect.
Its six-second cooldown ends before the twelve-second hold, so test attempting
a second bind while the first remains active. Check early release by the owner,
rejection for another holder, and natural expiry.

When tuning health, test both Basic classes with the same deadline. The
solo player must deal 1,500 damage to Moam and 190 to each fiend. A ranged
shot costs 12 energy and needs both casting time and flight time. Shots
that reach Moam in stone spend the resource without earning damage.

[Ebonroc](modules/classicwow/blackwing_lair/encounters/ebonroc.phenc) reuses
the drake roost, Shadow Flame, Wing Buffet and Threat Release. The handoff
uses the [behavior's](modules/classicwow/blackwing_lair/behaviors/ebonroc.phbeh)
`contributors` and `handoffs` records. The swap and attack times
are offsets from each mark. Moving the swap past the attack changes which
reference takes that attack. A player's burst affects the facing decision.
See [practice notes](docs/energy-and-handoffs.md) for the timing and solo route.

After editing either module, refresh and check its pack from this directory.

```powershell
python tools/module_pack.py --write modules/classicwow/aq20 modules/classicwow/blackwing_lair
python tools/module_pack.py --check modules/classicwow/aq20 modules/classicwow/blackwing_lair
```

## Local candidate paint

Use the matching local application reader to prepare this branch. Public
compiler89 cannot read these additions. A published release, validator
change or replacement for the protected workflow needs separate approval.

Use the existing `[presentation]` section on the ability or effect.
`paint = ice` selects the built-in Ice style. Keep the existing windup,
flight, impact, persistent, pulse and removal roles. Omit paint to preserve
automatic behavior or choose `paint = none` to suppress decoration alone.
An orb flight can choose `paint_head = tip`, `paint_scale = 120%` or
`paint_trail = none`. A fixed cylinder can choose `paint_area = rain`.
See [Rain of Fire](modules/classicwow/moltencore/abilities/rain_of_fire.phability)
and [Forked Quarrel](fixtures/resonance_discipline/abilities/forked_quarrel.phability).
Consult the application Authoring Manual for the complete phase table.
These choices never grant a new hit, displacement, control state or damage
category. Rebuild each affected module pack and validate the complete selection.

## Local candidate images

The Stage 7B candidate supports prepared images. The published compiler89 kit
does not accept these declarations. Keep them on local development branches
until a matching validator is published.

Use the companion application's media preparation tool. Keep original art
outside the module. Place the generated PNG in the owning module's
`media/` directory with its lowercase SHA-256 filename. Copy the generated
`[resource]` block into the module manifest. The preparation tool supplies
the exact digest, length and format version. Give each image a unique local
name. A standee uses 256 by 256 pixels. An icon uses 64 by 64 pixels.

For example, after declaring a standee named `guardian`, add
`standee = guardian`, `visual_scale = 100%` and `accent = "#dc8638"` to
the top of the NPC definition. To use a declared icon named `ember`,
put `icon = ember` and `description = "Launch a bolt at the selected target."`
on an ability, class-local ability header or effect. Use `shared.ember`
only when the direct dependency alias `shared` owns that icon. The owning
definition supplies the same presentation when a class or grant uses it.

Keep the PNGs out of `module.pack`. The pack tool checks file names and the
prepared header. Run the matching application validator on the workspace
to verify every declaration, resource body, ownership and kind. An optional
image can be unavailable to a player even when the release was complete.
Missing art falls back to a named miniature or icon during play.

## Writing definitions

Start a definition with its kind and local name, for example `ability recover`.
Both Basic classes declare `[resource/bounded_int energy]`. Each includes this
binding in its `abilities` list and places `recover` third in its `bar`.

```text
{ definition = recover, resource = energy },
```

A `module` manifest declares `edition = workshop_3`, exports and dependency slots. Recognized files below
its directory belong to that module unless a child module starts a new boundary.
Private unused definitions are still checked and retained; do not hide invalid work by
omitting an export. Duplicate names in the same scope reject. Class-local names, typed
artifact references, action bindings and stable actor keys keep their separate meanings.

Export locally owned Class and Encounter roots with `exports = [class.melee]` or
`exports = [encounter.garr]`. A helper-only library declares `exports = []`.
In a typed field, a direct dependency alias resolves a helper by its owning
name. For example, `effect = basics/curse` applies the Basic Classes effect.
An imported helper resolves its own dependencies where it was defined.
Set `player_selectable = true` to permit independent player selection.
An encounter grant gives an additional action during play.

Write reusable abilities in `.phability` files. Use a bare name for a plain
installation such as `abilities = [chains]`. Add a record for a resource,
restriction or real alias such as `{ id = bite, definition = hatchling_bite }`.
Use the installed member name on the bar or in an invocation.
A passive membership installs a subscription or contribution. A request
declares its permitted controllers. Event and pulse entries take their
captured context and payment from the installing occurrence. A reusable
effect can own a periodic entry, a quantitative modifier and a movement
contribution under one lifetime. Its module resolves private support.
Each actor can have one named resource pool. Choose a resource or the typed
`resource.primary` alias at the consumer.

Set `map = garr` on the encounter and name the selected map's sites in roles
and interactions. The workspace selects the encounter. Group repeated roles,
schedule declarations and simple map elements with `defaults` and named
`members`. Use explicit Pull order for independent role lifetimes.
Use exact percentages in ratio fields, including map movement multipliers.
Assigned labels and query terms share meaning by domain and literal spelling.
Use `is_a` for a lexical ancestor query. Inspect a play to see its installed
memberships, classifications and resolved map bindings.

Grant practices use direct encounter ability grants, interaction-only acquisition,
entitlement cooldowns, explicit friendly/self targeting, held protection, Interrupt,
Dispel and reactive NPC priorities. For the Blackwing
orb, bind `objective_group = objective_group.eggs` on the possession
interaction. The body kit's selected-objective cast accepts an exact instance
of that group. A phase can name its closing group with `completed_group`. On the protected role, bind `hostile_after_group` to that same group and supply `hostile_health_per_human` and `hostile_health_cap`. The final hold uses a public NPC state command with `after_ms = 0`. Start the attack calendar from the approach state's actual `navigation.arrived` transition. Keep the private NPC kit off the workspace's player roster.
Both Basic classes work with every play. The Stage 2 practice chooser resolves a
class and an encounter independently. A new public class needs an exported player
root and a library entry. Do not create a play for every pairing. A shared match
continues to require the exact classes in its assigned Session.

The `training-dummy` play selects `basic_classes/class.melee`,
`training_encounters/encounter.training_dummy` and the additional class `basic_classes/class.ranged`.
The encounter owns its map. Two distinct eligible classes
from one module may participate; repeated aliases resolving to the same root reject.
See the [Authoring Manual](https://github.com/Tethys-Games/parse-hero/blob/codex/classic-v02-capability/docs/authoring/README.md)
for the grammar, fixed encounter policy omissions and executable examples.

## Contribution rights

The authored definitions, module/workspace manifests, generated representations and
accompanying documentation use the [MIT license](LICENSE). You retain copyright in
your work. By submitting a contribution for inclusion, you license it under those
same MIT terms and confirm that you have the right to do so. No copyright assignment
or separate contributor agreement is required.

MIT permits reuse and modification in other projects, including commercial projects.
Keep copyright and permission notices with copies or substantial portions; for
generated distributions, include the license and relevant notices alongside the
content or product. Preserve any existing third-party notices and identify any
third-party material and its license in your PR. The application implementation,
non-corpus game assets and branding remain separately scoped in [NOTICE.md](NOTICE.md).

## Local editing on Windows

Install Python 3.11 or later and Git for Windows, clone the repository, and edit source.
Run this optional check from the repository root:

```powershell
.\ph-content.cmd check
git diff
```

The helper downloads and verifies the exact pinned validator, captures your original
files, and validates them read-only. It does not allocate names from release history,
rewrite source, or prepare a replacement PR. Commit your source edits and open one PR.
Failures identify the captured file and source span where the reader can locate them;
correct that source and rerun. Retained output is printed. Concurrent edits are
preserved and reported; check the new capture rather than overwriting another writer.

The same check validates every declared module and play, and preflights each catalog
selection for public M4 acquisition. A module may
be relocated to a bounded directory such as `player/`; update its workspace path and
keep its authored contents unchanged to preserve revisions and canonical bytes.
Public modules need a containing directory. Keep large notes/unowned trees outside
selected module subtrees and avoid excessive ancestor depth. Selected metadata and
cold HTTP/reserved-I/O limits include the browser's possible CORS preflights; the
diagnostic names the affected path and bound. Unrelated unselected subtrees are not
recursively acquired. Local M5 retains its ordinary folder capture behavior.

The pin is trusted distribution metadata, not a contributor-selected executable.
Offline users may pass `--kit-archive <path>`; all exact archive/manifest checks remain.
If the selected kit has not been published, use its exact reviewed local archive or
the application workshop check below. The application workshop runbook
records completed publication and activation. No local kit installation or Godot
installation is needed for this validator.

In the application checkout, workshop authors can instead run `python tools/workshop.py check`.
It incrementally builds the same shared validator and checks the configured content checkout;
`--no-build` reuses a current build. Editing supported content needs no validator release.
Parser, semantic or supported-capacity changes require a compatible reader and coordinated
public promotion. Keep the published historical kits for exact pins and rollback.

The published compiler89 kit admits 256 canonical records and 384 KiB per selection.
Its public plan checks 320 HTTP slots, 8 MiB charged I/O and a complete 896 KiB
archive including mandatory inventory. Keep published changes within that profile
until the validator changes.

The local application candidate admits 4,095 canonical records, 8 MiB canonical
source and a generated Session up to 2 MiB. Each authored module still owns up
to 255 definitions and a 128 KiB manifest. Selected raw inputs fit 4 MiB and the
complete archive fits 8 MiB. Check both byte and count limits on the complete
selection, including private files and dependencies. Large selections still have
320 HTTP slots and a 45-second operation limit. A packed module reduces request
count without changing what the client validates.

## GitHub web editor or fork

Edit source and open a PR. The externally pinned **Trusted content integration**
workflow validates your exact original head without executing its scripts or workflows.
A comment-only edit and a gameplay edit both use this same route. No generated commit
or maintainer-authored replacement is required. Stale main/head captures fail visibly;
resolve conflicts or update your source PR and run the newly selected candidate.

After human review, the separately authorized merge queue validates its exact combined
candidate against captured current main. A candidate-controlled green status cannot
replace this trusted gate. This procedure does not itself authorize merging a PR.

## Native M5 and exact dependencies

Select the authored workspace or module inside the native application. Copy its local
dependency closure too, or supply exactly matching portable library bindings. For a
class contribution, select **Contribute** and use the captured match player baseline
when the workspace explicitly binds `baseline_role = player`. Root enumeration and named
plays resolve that exact retained owner automatically, without a second native alias selection.
Cancellation, failure or stale inputs preserve the previous chooser state. The Dependencies control supplies local
modules or imports/exports portable exact bindings. A cache locates selected bytes;
it never chooses a dependency version or interprets a missing name as latest.
The Roots control selects a named play or exported typed roots. Its named-play route
captures only that play's complete closure; explicit root choices retain the selected
module pins. A contribution preserves the exact match encounter, map and required classes.

Matching modules and exact dependency revisions produce identical canonical artifact
bytes in M4 and M5. Complete session equality additionally requires the same roots,
roles, additional classes and preparation options. Ordinary receiving needs no author
permission or origin access. Verified cached bytes can be reused in both directions.

## Availability

The released compiler89 kit is pinned in `tools/validator.json`. The older
compiler41 kit retains historical releases. A local candidate check does not
change the trusted gate. A new compiler requires coordinated validation,
promotion and rollback preparation. Keep failures visible while any of those
steps are pending. See the [maintainer guide](docs/maintainers.md).

Public M4 reads GitHub anonymously. The selected validator reports each play's cold
metadata/raw/CORS request plan and mandatory archive reservation. REST is limited to
60 requests/hour/IP, shared by users behind a NAT. Cached immutable objects reduce
repeat traffic but do not guarantee cold-start availability. Wait for a reported rate
limit to reset or use an explicitly selected compatible known-good/bundled payload.
An assigned authority must acquire its exact pin or fail; it cannot use fallback.

To change Melee Opponent Practice, edit
`modules/training_encounters/encounters/melee_practice.phenc` and restage
the `grant-practice-melee` play with the application matching the selected validator.

A state invocation can select an enrolled human with
`order = nearest_forward_point`. Give the held invocation its `forward_mm` and
`reacquire_after_ms` together. Its direct cast uses `range_metric = frozen_membership`.
The exact non-dispellable attachment combines `[constraint/stun]` and one
`[periodic]` invocation under `refresh = reject_active`. The pulse entry
selects `cohort = frozen_humans` around the living bearer. Each pulse
samples the current positions. The bearer and its neighbours each take
one hit. [Razorgore source](modules/classicwow/blackwing_lair/behaviors/razorgore.phbeh)
### Frozen Pull values and voluntary control

A quoted expression can use nonnegative integers, the original Pull count
`N`, parentheses, addition, multiplication by a literal, `min(a, b)` and
`ceil_div(a, positive_literal)`. Role health can also use `base_health`
from its installed NPC template. Declare a reusable expression in
`[value/health name]`, `[value/count name]` or `[value/multiplier name]`
and refer to it as `value.name` in an expression of the same unit. Write a
constant as an ordinary integer. Preparation checks every frozen population.
Inspect reports each equation and the populations where its slope changes.

A possession interaction supplies a site, range and local capability. The
capability names its phase and frozen recipient, and supplies its duration
and personal exhaustion. An eligible participant grant can invoke the same
capability through its ordinary `acquire_control` completion. A positioned
objective action names its phase, source role, player-operated member and
objective group. Crediting the action requires the applied world result.
[Razorgore source](modules/classicwow/blackwing_lair/encounters/razorgore.phenc)
