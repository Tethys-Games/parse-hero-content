# Parse Hero content

This repository owns the editable M4 catalog and modules. Contributors maintain
descriptive paths, local definition names, explicit exports and exact dependency bindings.
The application derives immutable revisions and canonical artifacts; generated
manifests and release indexes are not contributor files.

On the authoring-refactor Draft, the Basic Classes library and its declared
taxonomy use `workshop_2`. `class-library-workspace.json` selects both exact
module inputs. It prepares Melee and Ranged, all five abilities and Curse
independently of an encounter. The full release workspace is still undergoing
conversion. From the matching application checkout, run
`python tools/workshop.py author inspect --input ../parse-hero-content/class-library-workspace.json`
to see the resolved class members and label parents. Use `author check` with
the same input to validate edits. The three ordinary training plays also prepare
from `practice-workspace.json`. For example, inspect `grant-practice-ranged`
with `python tools/workshop.py author inspect --input ../parse-hero-content/practice-workspace.json --play grant-practice-ranged`. The three-entry `practice-release-workspace.json` uses those same sources for a local configured installation. The previous compiler67 catalog is available at `0735d30f`.
[Editable Basic Classes](modules/basic_classes/module.phpkg) and
[shared labels](modules/workshop_taxonomy/module.phpkg).

The four Resonance qualification plays share `resonance-workspace.json`. Run
`python tools/workshop.py author inspect --input ../parse-hero-content/resonance-workspace.json --play resonance-trial`
from the matching application checkout. Standing Wave binds its field centers and escape routes at its grant. Antiphonal Trial selects the guarded and late roles at Pull. Hover Trial follows its five map points and Ground Warning uses its two strip centers. [Resonance source](fixtures/resonance_discipline/module.phpkg)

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

The thirteen-entry candidate through Ragnaros uses the unpublished
compiler/capability 62 reader. The public gate uses compiler 41.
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

Each `module` manifest declares
`edition = workshop_1` exactly once. Definitions use declarations such as `class trainee`,
named sections such as `[action.channel]`, and short policy names. Qualified current
spellings assert the edition's contract and cannot override it. Adding a
definition needs no source-list edit. The three source modules are:
`basic_classes` owns Melee/Ranged, their four paid offensive abilities, free recovery and shared Curse;
`training_encounters` owns the dummy and both opponent practices, private NPC kits and
variants, grant utilities and shared Slow. NPC Curse imports `basics/effect.curse`.
`classicwow_moltencore` adds Garr and Firesworn with two private ordinary NPC kits at
`modules/classicwow/moltencore`, without a dependency on Training Encounters.
The three retained public entries are `training-dummy` (Training Dummy),
`grant-practice-melee` (Melee Opponent Practice) and `grant-practice-ranged` (Ranged
Opponent Practice). Each retains both Basics in one immutable Session. A participant's
personal choice does not change that Session's identity. The candidate entries
`classicwow-moltencore-garr`, `classicwow-moltencore-lucifron`, `classicwow-moltencore-magmadar`, `classicwow-moltencore-gehennas`, `classicwow-moltencore-sulfuron`, `classicwow-moltencore-golemagg`, `classicwow-moltencore-shazzrah` and `classicwow-moltencore-majordomo` also admit both Basics in one Session.
Lucifron selects both Basics, one shared enemy kit and one solo-proxy kit; retained Garr
definitions validate without occupying another active kit.
The production dummy retains 60,000 health and a three-second respawn. Older Training,
Context/Mobile Scout, Visitor/Frost and quick-dummy source now belongs to maintained
application development fixtures, outside this production repository.
All seven admitted definition kinds can be public exports: class, encounter, map,
ability, effect, NPC and behavior. Exporting a definition does not grant play eligibility,
activate it or authorize execution.
The [application Authoring Manual](https://github.com/Tethys-Games/parse-hero/blob/alpha/a3-a4-authoring-workshop/docs/authoring/README.md)
is the maintained language reference.

The candidate reader uses semantic contract 56 and identity algorithm 4.
Transport compatibility is owned by the application.
`tools/validator.json` continues to identify the public compiler41 distribution.
Its presence does not establish publication or activation; the external workflow remains
the required gate. Local checks do not replace that gate.
The selected content PR records review and candidate status for the coordinated
validator, trusted-workflow and content transition.
The externally selected workflow remains the required validation gate; candidate YAML
and local validation cannot replace it. Completed activation receipts belong in the
[application workshop runbook](https://github.com/Tethys-Games/parse-hero/blob/alpha/a3-a4-authoring-workshop/docs/runbooks/authoring-workshop.md).
Application deployment and workshop freeze remain separate. See the
[maintainer availability guidance](docs/maintainers.md) for the local-workshop and
anonymous shared-NAT limits.

Both grant practices start the player and enemy at 1,000 health. Right-click each
pedestal to learn its utility on keys 5 and 6. Basic offense remains on keys 1 and 2;
key 3 now recovers 40 resource with a six-second cooldown, including from depletion.
Melee Attack/Cleave cost 8/16; Ranged Attack/Curse cost 12/12. Key 4 stays empty.
Basic Curse retains its eight-second, four-pulse Magic DoT. The imported NPC Curse
still uses that exact shared effect; private training attacks and utility grants stay free.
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
imports `practice/effect.slow` for its alternate delivery; no effect copy is required.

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

Use `dependencies = [basics]` to declare the exact module alias. An external name such as
`basics/effect.curse` includes its exported kind. A class declares Boolean
`player_selectable`. Edit `modules/training_encounters/encounters/melee_practice.phenc`
and explicitly restage the `grant-practice-melee` play.
