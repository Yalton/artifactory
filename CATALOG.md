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
| DebugLogKit | 0.1.0 | Per-module debug logging that can be toggled on and off and is saved between runs. | a debug print wrapper with on/off switches per system; saving which debug channels are enabled |
| DevConsoleKit | 0.1.0 | In-game developer console with a command dispatcher, history and built-in commands. | a debug console UI with typed commands; a command registry and dispatcher for cheats and debug actions |
| InputRemapKit | 0.1.0 | Rebind keyboard and mouse actions at runtime, with conflict checks and saved overrides. | a key-rebinding screen backend over InputMap; saving and loading custom key bindings; key conflict detection; tracking keyboard vs gamepad as the last-used device |
| RunSaveKit | 0.1.1 | Versioned save file with atomic writes, optional encryption, migration and safe recovery. | saving a run to a file safely; save file versioning and migration; recovering from a corrupt or missing save; encrypting a save file; continuing the last saved game from a title screen |
| SettingsKit | 0.1.1 | User settings autoload: audio, video, graphics, accessibility and language, saved to disk. | an options menu backend for volume, resolution and graphics; saving and loading a settings config file; creating Music/SFX/Ambience audio buses; graphics quality presets, a fullscreen toggle and vsync; mouse sensitivity and FOV settings |
| TransitionKit | 0.1.0 | Full-screen scene transitions: fade, kaleidoscope shader, messages and threaded scene loading. | a fade-to-black scene change overlay; threaded scene loading with a fade; a message shown on a black transition screen |

## python

| Kit | Version | What it does | Replaces |
|---|---|---|---|
| env-settings | 0.1.0 | Load typed settings from env vars, an optional KEY=value file and dataclass defaults. | reading settings with os.environ or os.getenv; parsing env vars and config files into typed values; default values for settings |
| http-runner | 0.1.1 | Serve an http.server handler, answering GET /healthz for it, with graceful SIGINT/SIGTERM shutdown. | HTTPServer or ThreadingHTTPServer setup and serve_forever; graceful shutdown on SIGINT and SIGTERM; a /healthz endpoint or health route in your handler |
| json-kv | 0.1.0 | Persistent key-value store in one JSON file, with atomic writes, safe across threads. | storing key-value data in a JSON file; a lock-guarded dict saved to disk; atomic file rewrite on every write |

