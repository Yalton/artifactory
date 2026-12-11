# Kit catalog

Every kit in the library that has a release tag and a valid `module.yaml`. Each kit is its own repository in the `artifactory` org on repo.billbert.co, tagged `v<version>`. Regenerate this file with:

```
artifactory catalog --json --provider forgejo:repo.billbert.co/artifactory \
  | jq -r -f docs/catalog.jq > CATALOG.md
```

## go

| Kit | Version | What it does | Replaces |
|---|---|---|---|
| config | 0.1.0 | Load typed settings from env vars, an optional key=value file and struct-tag defaults. | reading settings with os.Getenv; parsing env vars and config files into a struct; default values for settings |
| httpserver | 0.2.0 | Run an http.Handler with GET /healthz and graceful shutdown on signal or cancel. | http.ListenAndServe and http.Server setup; graceful shutdown on SIGINT and SIGTERM; a /healthz endpoint |
| kvstore | 0.1.0 | Persistent string key-value store in one JSON file, safe for concurrent use. | storing key-value data in a JSON file; a mutex-guarded map saved to disk; atomic file rewrite on every write |
| shortid | 0.1.0 | Short random base62 identifiers from crypto/rand. | generating random short codes or ids; random strings with math/rand or crypto/rand |

## godot-csharp

| Kit | Version | What it does | Replaces |
|---|---|---|---|
| AbilityKit | 0.1.0 | Ability cooldowns, resource gates, interruptible charge-ups and held streams, per slot. | ability cooldown timers per slot or hotbar key; checking whether an ability can be cast (cooldown, resource, already casting); charge-up casts that can be interrupted by damage; held or channelled abilities that drain a resource while active |
| BotSkillKit | 0.1.0 | Tunable AI opponent skill: six axes driving aim drift, trigger bursts, dodges and stalls. | difficulty levels for AI bots or enemies; making bot aim imperfect or shaky; bot trigger discipline and burst firing; bot grenade, parry and dodge decisions; detecting a bot stuck while pathing |
| BuildIdKit | 0.1.0 | Compile-time build id (version + git hash) for a multiplayer compatibility handshake. | a hand-bumped protocol version number for multiplayer; embedding the git commit hash into a Godot C# build; checking that two peers run the same build; showing the build version and hash in a debug overlay or log |
| ChatKit | 0.1.0 | Server-relayed multiplayer text chat with a small in-game HUD and rate limiting. | in-game text chat for a multiplayer session; a chat box UI with a message log and input line; relaying chat messages through the server with RPCs; rate limiting and escaping player chat messages; blocking gameplay input while the player is typing |
| ConnQualityKit | 0.1.0 | Multiplayer connection quality: ping, jitter, packet loss and a health grade per peer. | measuring ping, jitter and packet loss in multiplayer; a connection quality indicator or network overlay; grading a peer's connection as good, degraded or timed out; reporting each client's connection quality to the server |
| CrashKit | 0.1.0 | Crash reports, freeze watchdog and breadcrumbs for managed and engine-swallowed exceptions. | writing crash reports on unhandled exceptions; a freeze watchdog for a hung main thread; detecting that the last run ended abnormally; logging engine-swallowed exceptions |
| CursorKit | 0.1.0 | Push/pop stack that owns the mouse cursor mode so overlapping UI layers never fight. | a stack of mouse-mode owners for menus and overlays; setting Input.MouseMode directly from several scripts |
| DamageBusKit | 0.1.0 | One damage funnel: armor penetration and durability, i-frame bypass, hit attribution. | armor reduction and armor penetration math; armor that breaks or loses durability when hit; invincibility frames that some damage types ignore; deciding whether damage counts as the player's; a per-target cooldown for hit sounds or ricochet effects |
| DamageKit | 0.1.0 | Per-body-part damage: part health, severing, death manner, poise and impact damage. | body part damage with headshots and limb multipliers; severing limbs or gibbing when a part is destroyed; choosing a death animation or ragdoll from the killing hit; stagger or knockdown from accumulated poise damage; raycasting a hitscan shot into per-part hurtboxes |
| DebugLogKit | 0.1.0 | Per-module debug logging that can be toggled on and off and is saved between runs. | a debug print wrapper with on/off switches per system; saving which debug channels are enabled |
| DevConsoleKit | 0.1.0 | In-game developer console with a command dispatcher, history and built-in commands. | a debug console UI with typed commands; a command registry and dispatcher for cheats and debug actions |
| EncounterKit | 0.1.1 | Budgeted enemy wave planning with difficulty curves, archetype variety and a heat meter. | spawning enemy waves on a point budget; scaling wave difficulty over time; picking a varied mix of enemy types; a heat or intensity meter that rewards clean play |
| InputRemapKit | 0.1.0 | Rebind keyboard and mouse actions at runtime, with conflict checks and saved overrides. | a key-rebinding screen backend over InputMap; saving and loading custom key bindings; key conflict detection; tracking keyboard vs gamepad as the last-used device |
| InteractKit | 0.1.1 | Server-side interaction validation, hold-to-interact timing and prompt text. | validating player interactions on the server (reach, line of sight, cooldown); hold-to-interact progress for doors, levers and pickups; the 'Press E to ...' interaction prompt text; rejecting spoofed or rate-limited interaction RPCs |
| LootKit | 0.1.1 | Weighted loot drop tables, percent chances and an inventory-cap swap rule. | weighted random loot drop tables; rolling a percent chance for a drop; rarer drops for more expensive items; swapping an item when the inventory is full |
| NetClockKit | 0.1.0 | Synchronized server time for multiplayer: clock offset, ticks, deadlines and round timers. | a server-synchronized clock for multiplayer; estimating client-server clock offset from round trips; network ticks and deadlines that agree across peers; server-authoritative round and countdown timers |
| PerfKit | 0.1.0 | Frame-time capture with average and 1%-low fps, a pass/fail gate and CSV export. | measuring fps during a benchmark or playtest; 1% low fps and frame-time stutter reports; a performance pass/fail gate for automated runs; exporting per-frame timings to CSV |
| PerkKit | 0.1.0 | Perk trigger rules: proc on hit with cooldowns, per-copy scaling, kill and damage rewards. | perks that trigger when the player is hit; proc cooldowns and stacking perk copies; heal or reward on kill without team-kill exploits; gold or resources earned per point of damage dealt |
| PhysPropKit | 0.1.0 | Networked physics props: hold ownership, snapshot smoothing, hold spring and prop budget. | picking up and carrying physics objects in multiplayer; smoothing networked rigid body snapshots on clients; who is holding which prop, with one prop per player; capping the number of live physics props |
| PoolKit | 0.1.0 | Node object pools with a fixed budget, pre-warming and reset-on-release. | object pooling for bullets, particles or enemies; pre-warming nodes to avoid spawn hitches; a hard budget on how many pooled nodes exist; resetting a node's state when it returns to the pool |
| ProcGenItemKit | 0.1.0 | Procedural items: weighted trigger/condition/action affixes, quality tiers, names, fusion. | randomly generated items with affixes; rarity or quality tiers for loot; generated item names from affixes; fusing or combining two items into one; seeded, reproducible loot rolls |
| RegistryKit | 0.1.0 | Id-keyed content registries authored as .tres resources in a scene autoload. | a database of items, weapons or perks looked up by id; loading authored .tres content into a lookup table; failing loudly on a typo'd content id; duplicate id detection in content data |
| RngKit | 0.1.0 | Seedable SplitMix64 random generator with a single saveable state for exact resume. | a seeded random number generator; saving and restoring RNG state in save files; deterministic random rolls for replays or netcode; unbiased random integers in a range |
| RpcGuardKit | 0.1.0 | Server-side RPC guards: sender and state checks, rate limits and per-action cooldowns. | validating who sent a multiplayer RPC; rejecting RPCs from clients that should only run on the server; rate limiting RPC spam per player; per-player cooldowns on networked actions; distance and state checks against cheating clients |
| RunSaveKit | 0.1.1 | Versioned save file with atomic writes, optional encryption, migration and safe recovery. | saving a run to a file safely; save file versioning and migration; recovering from a corrupt or missing save; encrypting a save file; continuing the last saved game from a title screen |
| ScreenshotKit | 0.1.0 | Hotkey and code screenshots saved as PNG with an on-screen toast. | a screenshot key that saves a PNG; taking screenshots from code for photo mode; a toast message after a screenshot is saved |
| SettingsKit | 0.1.1 | User settings autoload: audio, video, graphics, accessibility and language, saved to disk. | an options menu backend for volume, resolution and graphics; saving and loading a settings config file; creating Music/SFX/Ambience audio buses; graphics quality presets, a fullscreen toggle and vsync; mouse sensitivity and FOV settings |
| SmokeKit | 0.1.0 | Headless smoke-test harnesses run in one Godot boot, with per-harness exit codes. | headless smoke tests for a Godot project; running several test harnesses in one engine boot; CI exit codes from Godot test runs; simple pass/fail assertions in game test scenes |
| SolvabilityKit | 0.1.0 | Generate-and-reject for procedural content: named rejection rules and bounded retries. | making sure a procedurally generated level is solvable; retrying generation until a candidate passes checks; reporting why generated candidates were rejected; guaranteeing a key or exit exists in a generated map |
| StatKit | 0.1.0 | Stat modifiers: flat and percent bonuses, timed buffs and removal by source. | damage, armor or speed bonuses from gear and buffs; timed buffs and debuffs that expire; percent and flat stat modifiers stacking; removing every bonus an item granted when unequipped |
| StatusKit | 0.1.0 | Elemental status effects: cancellation, amplification and per-attacker application cooldowns. | elemental status effects like burn, poison or freeze; statuses that cancel or amplify each other; stacking status effects; limiting how often one attacker can apply an element |
| TransitionKit | 0.1.0 | Full-screen scene transitions: fade, kaleidoscope shader, messages and threaded scene loading. | a fade-to-black scene change overlay; threaded scene loading with a fade; a message shown on a black transition screen |
| WeatherKit | 0.1.0 | Day/night cycle and weighted weather changes driving sun, sky, fog and rain. | a day and night cycle with a moving sun; random weather changes such as rain or fog; sky and ambient colour that follow the time of day; skipping to the next day when the player sleeps |
| WfcKit | 0.1.0 | Wave function collapse level generation into a GridMap from authored tile rules. | procedural 3D level generation from tiles; wave function collapse; seeded, reproducible generated maps; tile adjacency rules for a GridMap |

## python

| Kit | Version | What it does | Replaces |
|---|---|---|---|
| env-settings | 0.1.0 | Load typed settings from env vars, an optional KEY=value file and dataclass defaults. | reading settings with os.environ or os.getenv; parsing env vars and config files into typed values; default values for settings |
| http-runner | 0.1.1 | Serve an http.server handler, answering GET /healthz for it, with graceful SIGINT/SIGTERM shutdown. | HTTPServer or ThreadingHTTPServer setup and serve_forever; graceful shutdown on SIGINT and SIGTERM; a /healthz endpoint or health route in your handler |
| json-kv | 0.1.0 | Persistent key-value store in one JSON file, with atomic writes, safe across threads. | storing key-value data in a JSON file; a lock-guarded dict saved to disk; atomic file rewrite on every write |

