---
name: unreal-enhanced-input
description: >
  Unreal Engine 5 (UE 5.8) player input with Enhanced Input: Input Actions (IA_), Mapping Contexts
  (IMC_), ETriggerEvent bindings and remappable keys. Use when wiring move, look or fire, building
  a rebind menu, or input does nothing, stops after respawn or fires every frame. Not for
  engine-neutral input design (`input-systems`) or the Character class (`unreal-cpp-gameplay`).
---

<!-- project-ascendant-note -->
> **Project Ascendant note (added in this repo, not upstream).** Vendored from
> awesome-gamedev-agent-skills (Apache-2.0); source and changes are listed in
> `.claude/skills/README.md`.
>
> - Where this skill conflicts with `CLAUDE.md`, `production/DECISIONS.md`,
>   `production/ROADMAP.md`, the ADRs in `docs/architecture/` or the GDD in `design/`,
>   those files win. Do not introduce terms, currencies, rarity tiers or systems that
>   are not in the GDD.
> - Stay inside the current task: no engine upgrade (the engine is pinned in
>   `docs/engine-reference/unreal/VERSION.md`; ignore advice about UE 5.9 Preview), and
>   no CI, `Config/*.ini` or build-pipeline changes unless the task asks for them.
> - Related skills named below that are not in `.claude/skills/` are not installed here.
>
> **Unreal in this project.**
>
> - Networking is server-authoritative on Dedicated Servers with Iris replication.
>   Health and other stats live in GAS AttributeSets (replication mode Mixed for
>   players, Minimal for monsters and bosses). See `production/DECISIONS.md` §11 and
>   `docs/architecture/adr-0001-*.md`, `adr-0002-*.md`. Plain `ReplicatedUsing`
>   examples in this skill are generic, not the project pattern.
> - Tests live in `Source/ProjectAscendant/Private/Tests/...` or
>   `Source/ProjectAscendant/Private/<System>/PA*Tests.cpp` and are named
>   `ProjectAscendant.[System].[Feature]` (`Tests/README.md`). Tests outside that
>   prefix (for example `Project.Functional Tests...`) are not picked up by the gate.
> - Run them with `Tools/QA/run_headless_tests.sh --ue` (it also runs the GDD and
>   Postgres gates; narrow with `--filter=ProjectAscendant.<System>`; on Windows set
>   `UE_EDITOR_PATH`). The script uses `-TestExit` and checks Passed equals Discovered;
>   `production/PROGRESS.md` §1 records runs cut short by `-ExecCmds="...;Quit"`.
> - Gameplay and combat changes also need the headless replication test with 1 server
>   and at least 2 clients: `run_headless_tests.sh --net-replication` (DECISIONS §11;
>   it also needs `UE_EDITOR_PATH` on Windows).
> - The script runs with `-nullrhi`. Tests that need a renderer are not run by it:
>   report them as "not run", never as PASS.
<!-- /project-ascendant-note -->

# Unreal Enhanced Input

Wire UE5 player input with data assets: Input Actions say *what* the player wants, Mapping
Contexts say *which keys* produce it, modifiers shape the value and triggers decide *when* it
fires. Targets **UE 5.8**, where Enhanced Input is the default and legacy axis/action mappings
are deprecated.

## When to use

- Adding or fixing movement, look, jump or fire input; creating `IA_`/`IMC_` assets; applying
  modifiers and triggers; adding or swapping mapping contexts at runtime.
- Binding actions in C++ (`UEnhancedInputComponent::BindAction`) or Blueprint event nodes.
- Building a key-rebinding menu with Enhanced Input User Settings.

**When *not* to use:** engine-neutral input architecture, buffering and rebinding policy →
`input-systems`. The Pawn or Character class and module setup → `unreal-cpp-gameplay`.
Coyote time and jump buffering → `platformer`.

## Workflow

1. **Read the project.** Check `EngineAssociation`, find existing `IA_*`/`IMC_*` assets, and
   `grep -rn "AddMappingContext\|BindAction\|InputComponent" Source` to see where input is
   already set up. Extend that path rather than adding a second one. C++ binding needs
   `"EnhancedInput"` in the module's `*.Build.cs`.
2. **One Input Action per intent** with the right Value Type: `Digital (bool)` for buttons,
   `Axis1D (float)` for triggers or throttle, `Axis2D (Vector2D)` for move and look.
3. **Map keys in an IMC.** For WASD into one Axis2D action: W plain, S with Negate, D plain,
   A with Negate, and Swizzle Input Axis Values on W and S so they drive Y. Add Dead Zone on
   sticks. Triggers (Pressed, Released, Hold, Tap) go on the action or on one mapping.
4. **Add the context for the local player** through `UEnhancedInputLocalPlayerSubsystem::
   AddMappingContext(IMC, Priority)` at a point where the pawn is possessed on the owning
   client: `PawnClientRestart` on the pawn, or the PlayerController.
5. **Bind by trigger event.** `Triggered` for continuous values (move, look), `Started` and
   `Completed` for press and release (jump). Read the value with the `Get<T>()` that matches
   the Value Type.
6. **Remapping:** enable User Settings and give each remappable mapping a Player Mappable Key
   Settings name; details in the reference.
7. **Check it (see Verify).**

## Patterns

### Add the context and bind (C++ Character)

```cpp
void AMyCharacter::PawnClientRestart()
{
    Super::PawnClientRestart();               // runs on the owning client after possession
    if (APlayerController* PC = Cast<APlayerController>(GetController()))
        if (ULocalPlayer* LP = PC->GetLocalPlayer())
            if (auto* Subsystem = LP->GetSubsystem<UEnhancedInputLocalPlayerSubsystem>())
                Subsystem->AddMappingContext(DefaultMappingContext, /*Priority*/ 0);
}

void AMyCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
    Super::SetupPlayerInputComponent(PlayerInputComponent);
    // Don't name the parameter InputComponent: that shadows AActor::InputComponent.
    if (auto* EIC = Cast<UEnhancedInputComponent>(PlayerInputComponent))
    {
        EIC->BindAction(MoveAction, ETriggerEvent::Triggered, this, &AMyCharacter::Move);
        EIC->BindAction(JumpAction, ETriggerEvent::Started,   this, &ACharacter::Jump);
        EIC->BindAction(JumpAction, ETriggerEvent::Completed, this, &ACharacter::StopJumping);
    }
}

void AMyCharacter::Move(const FInputActionValue& Value)
{
    const FVector2D Axis = Value.Get<FVector2D>();   // IA_Move is Axis2D
    AddMovementInput(GetActorForwardVector(), Axis.Y);
    AddMovementInput(GetActorRightVector(),   Axis.X);
}
```

### Blueprint equivalent

```text
Event Possessed (or the PlayerController's BeginPlay)
  -> Get Controller -> Cast To PlayerController -> Get Local Player
  -> Enhanced Input Local Player Subsystem -> Add Mapping Context (IMC_Default, 0)
EnhancedInputAction IA_Move (Triggered) -> Action Value X/Y -> Add Movement Input
```

## Verify

Say which of these you ran.

1. **Compile** the module (`Build.bat`/`Build.sh` as in `unreal-cpp-gameplay`) and fix errors;
   a missing `EnhancedInput` dependency shows up here as unresolved symbols.
2. **Validate assets:** `UnrealEditor-Cmd <Project>.uproject -run=DataValidation -unattended`.
3. **Regression test (optional but cheap once written):** a functional test in a test map can
   inject an action with the subsystem's input injection functions (for example
   `InjectInputForAction`) and assert the pawn moved. Run it with
   `UnrealEditor-Cmd <Project>.uproject -ExecCmds="Automation RunTest Project.Functional Tests;Quit" -unattended -nullrhi -ReportExportPath="<dir>"`
   (swap `-nullrhi` for `-RenderOffscreen` if the map needs a renderer).
4. **Ask the user** to start PIE, open the console, run `showdebug enhancedinput`, press the
   keys in question and report which contexts are active, their priorities and the action
   values. `Input.+key <Key>` injects a key press from the console when no device is handy.
   For multiplayer bugs, ask them to repeat it on a client window.

## Gotchas

- **No input at all:** the context was never added, it was added before the pawn had a local
  player, or a UI-only input mode is set (`SetInputMode` with UI only).
- **Works in single player, dead on a client or after respawn:** the context was added in
  `BeginPlay` before possession, so `GetController()` was null. Add it in `PawnClientRestart`
  or the PlayerController.
- **`Get<FVector2D>()` is always zero:** the action's Value Type isn't Axis2D.
- **Fires every frame:** `Triggered` repeats while held with the default Down trigger; use
  `Started`/`Completed`, or a Pressed or Tap trigger.
- **A key works in one mode and not another:** a higher-priority context maps the same key and
  consumes it. Adjust priorities or `RemoveMappingContext` when leaving the mode.
- **Combo trigger corrupts or misfires:** it is deprecated in 5.8 as unreliable. Build combos
  with your own sequence logic on `Started` events.
- **Boolean action bound to touch stays true after release (before 5.8):** touch keys carry
  the screen position as their value, and older versions evaluated that instead of the pressed
  state. 5.8 fixed it; on older engines bind touch to `Started`/`Completed`.
- **Rebinding edits the IMC asset:** that changes the default for everyone and isn't saved per
  player. Use User Settings (see the reference).

## References

- Read `references/cpp-setup.md` for a complete third-person Character (header, source,
  Build.cs, the IMC asset checklist) and the runtime rebinding steps with
  `UEnhancedInputUserSettings`.
- Epic docs: [Enhanced Input](https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine),
  [Input Overview](https://dev.epicgames.com/documentation/unreal-engine/input-overview-in-unreal-engine).

## Related skills

- `input-systems`: engine-neutral input design and rebinding policy.
- `unreal-cpp-gameplay`: the Character, PlayerController and module setup.
- `game-ui-ux` with `unreal-blueprints`: menus that use these actions.

## Version notes

Last verified: 2026-11-11.

- Current release: UE 5.8 (5.8.4 hotfix, October 2026); UE 5.9 is in Preview.
- 5.8: Common UI and Enhanced Input are unified (no duplicate input data assets) with a new
  Input Debugger; the Combo trigger is deprecated; boolean actions on touch keys now follow the
  pressed state; triggers and modifiers keep their state when mappings are rebuilt.
- Sources: [UE 5.8 release notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes?application_version=5.8),
  [Enhanced Input docs, debug commands and injecting input](https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine).
