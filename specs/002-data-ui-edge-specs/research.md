# Research: Data Models, UI Screens, Overlay Deep Spec & Edge Cases

**Feature**: `002-data-ui-edge-specs` | **Date**: 2026-04-06  
**Purpose**: Resolve technology unknowns, document best practices, and record architectural decisions before Phase 1 design.

---

## R-001: Isar Schema Versioning & Migration Strategy

**Context**: Constitution §II mandates versioned migrations from v1. Spec FR-010 requires migration scripts that handle data from every prior schema version.

**Decision**: Use Isar's built-in schema migration system with explicit version numbering.

**Rationale**: Isar 3.x supports schema migration via the `schemas` parameter in `Isar.open()`. Each schema change increments the version number. Migrations are defined as functions that run when the schema version increases. For InterActNote, the initial schema is v1 (all 7 entities). Each subsequent release that modifies any entity schema increments the version and ships a migration function.

**Pattern**:
```dart
final isar = await Isar.open(
  [ContactSchema, NoteSchema, ReminderSchema, RecordingSchema, ...],
  directory: dir.path,
  inspector: false,
);
```

Migration strategy:
- v1: Initial schema (all entities defined in data-model.md)
- Each migration function receives the old Isar instance and produces a new one
- Migrations are cumulative — a user jumping from v1 to v4 runs v1→v2, v2→v3, v3→v4 sequentially
- Migration tests verify round-trip from each prior version using fixture data

**Alternatives considered**:
- SQLite with drift: More mature migration tooling but loses Isar's Dart-native type safety and reactive queries
- Hive: No built-in migration support; manual serialisation required

---

## R-002: record Package — L0/L1/L2 Capability Detection

**Context**: User input specifies `record` package with L0/L1/L2 capability detection for call recording.

**Decision**: Use `record ^5.x` with runtime capability probing to determine recording quality level.

**Rationale**: Android devices vary widely in call recording support. The `record` package provides audio recording from the microphone. Call audio capture depends on OEM and Android version:
- **L2 (Full duplex)**: Both sides captured natively via `MediaRecorder.AudioSource.VOICE_CALL` — only available on select OEMs/ROMs
- **L1 (Speaker capture)**: Record via speakerphone — `MediaRecorder.AudioSource.MIC` with loudspeaker enabled; captures both sides at reduced quality
- **L0 (Mic only)**: Only the device user's voice captured via standard microphone; other party inaudible

Detection strategy:
1. At first recording attempt, probe `VOICE_CALL` audio source availability via platform channel
2. If unavailable, check `VOICE_RECOGNITION` source
3. Fall back to `MIC` source with speakerphone prompt
4. Cache the detected level in Settings for the device
5. Show the user a one-time disclosure of their device's recording capability level

**Alternatives considered**:
- `flutter_sound`: More features but heavier; `record` is lighter and sufficient
- Native-only recording: Would lose cross-platform code sharing for recording management

---

## R-003: Overlay ↔ Main App Bidirectional Communication

**Context**: FR-026 requires the overlay to send save-note, set-reminder, start-recording, and dismiss actions to the main app, and receive updated notes and call-ended signals.

**Decision**: Use `overlay_pop_up`'s built-in message passing with `OverlayPopUp.sendToOverlay()` and `OverlayPopUp.dataListener` for Flutter-level IPC.

**Rationale**: `overlay_pop_up` runs the overlay in a separate Flutter engine (isolate). Communication is via platform channels that bridge the two engines:
- **Main → Overlay**: `OverlayPopUp.sendToOverlay(Map<String, dynamic> data)` to push contact data, note updates, call state changes
- **Overlay → Main**: `OverlayPopUp.dataListener` stream in the main app receives actions from the overlay (note saved, reminder set, recording started, dismiss)
- **Message format**: JSON maps with a `type` field for routing and a `payload` field for data

Serialisation uses plain `Map<String, dynamic>` (not protobuf or similar) to keep the dependency footprint minimal. Message types are enumerated in the overlay IPC contract.

**Alternatives considered**:
- Shared memory / shared preferences polling: Latency too high for real-time call context
- Platform-specific Binder/AIDL: Overkill for the message volume; loses Flutter portability

---

## R-004: RFC 5545 RRULE Subset Implementation

**Context**: FR-007 and the clarification session mandate custom repeat rules using an RFC 5545 RRULE subset: interval, weekday selection, monthly, yearly, ordinal weekday, and end conditions.

**Decision**: Implement a lightweight Dart RRULE parser/generator that supports the required subset, stored as a serialised string in Isar.

**Rationale**: Full RFC 5545 is massive (VTIMEZONE, VEVENT, etc.). InterActNote only needs the recurrence rule subset:
- `FREQ=DAILY;INTERVAL=N` — every N days
- `FREQ=WEEKLY;INTERVAL=N;BYDAY=MO,WE,FR` — every N weeks on specific days
- `FREQ=MONTHLY;BYMONTHDAY=15` — monthly on day 15
- `FREQ=YEARLY;BYMONTH=6;BYMONTHDAY=15` — yearly on June 15
- `FREQ=MONTHLY;BYDAY=2TU` — every 2nd Tuesday
- `FREQ=MONTHLY;BYDAY=-1FR` — last Friday of month
- `UNTIL=20270615T000000Z` or `COUNT=10` — end conditions

Storage: The RRULE string is stored in the Reminder's `repeatRule` field. A Dart class `RRule` parses and generates these strings. Next-occurrence calculation is done locally.

**Edge case handling**:
- Invalid dates (Feb 31) → skip occurrence, advance to next valid
- Ordinal weekday overflow (5th Monday in 4-week month) → skip month
- End condition reached → mark reminder as completed, notify user

**Alternatives considered**:
- `rrule` pub.dev package: Exists but has limited maintenance; rolling our own subset parser is safer for the narrow scope needed
- Store as structured JSON fields: Loses interoperability with calendar standards; RRULE string is more compact and parseable

---

## R-005: Foldable Phone Detection via Jetpack WindowManager

**Context**: FR-032 requires overlay adaptation when a foldable phone unfolds mid-call. User input specifies Jetpack WindowManager FoldingFeature listener.

**Decision**: Use a Kotlin platform channel that wraps Jetpack WindowManager's `FoldingFeature` API and streams fold state changes to Flutter.

**Rationale**: Flutter does not have a first-party foldable API. Jetpack WindowManager provides `WindowInfoTracker.getOrCreate(activity).windowLayoutInfo(activity)` which emits `FoldingFeature` events. A Kotlin platform channel:
1. Registers a `WindowLayoutInfo` collector in the Activity
2. Filters for `FoldingFeature` events
3. Sends fold state (`FLAT`, `HALF_OPENED`), orientation, and bounds to Flutter via `EventChannel`
4. Flutter overlay widget listens and re-renders proportionally

The overlay re-render on unfold recalculates width/height based on new screen dimensions from `MediaQuery`, not from the fold event directly (fold event is the trigger, MediaQuery provides the new values).

**Alternatives considered**:
- Polling `MediaQuery` on a timer: Misses the fold event; wastes resources
- `dual_screen` Flutter package: Microsoft-specific (Surface Duo); doesn't cover Samsung Fold/Flip

---

## R-006: Home Screen Widget (AppWidgetProvider) from Flutter

**Context**: FR-039 specifies a 2×1 home screen widget showing last-interacted contact's avatar, note preview (60 chars), and quick-add button.

**Decision**: Native Android `AppWidgetProvider` with `RemoteViews`, communicating with Flutter via `SharedPreferences` (written by Flutter, read by widget) and deep links for navigation.

**Rationale**: Flutter cannot render widgets in the Android home screen widget system directly. The standard pattern is:
1. Flutter writes the latest contact data (name, avatar colour hash, note preview) to `SharedPreferences` on every interaction
2. `NoteWidgetProvider extends AppWidgetProvider` reads from `SharedPreferences` in `onUpdate()`
3. Widget layout is defined in `res/layout/widget_note.xml` using `RemoteViews`
4. Quick-add button uses a `PendingIntent` with a deep link URI (`interactnote://contact/{id}/note/new`)
5. Widget updates are triggered by Flutter calling `AppWidgetManager.notifyAppWidgetViewDataChanged()` via platform channel

**Alternatives considered**:
- `home_widget` Flutter package: Provides a convenience layer; worth evaluating but may add unnecessary abstraction for a single widget
- Jetpack Glance (Compose for widgets): Modern but requires Compose dependency; XML RemoteViews is simpler for a single 2×1 widget

---

## R-007: Firebase App Check with Play Integrity API

**Context**: FR-058 requires device integrity verification. User input specifies Play Integrity API.

**Decision**: Use `firebase_app_check` Flutter package with Play Integrity provider on Android, DeviceCheck on iOS, and reCAPTCHA Enterprise on web.

**Rationale**: Firebase App Check with Play Integrity is the recommended approach for Android:
1. Register the app in Firebase Console → App Check → Play Integrity
2. Initialise in `main.dart` before any Firebase calls:
   ```dart
   await FirebaseAppCheck.instance.activate(
     androidProvider: AndroidProvider.playIntegrity,
     appleProvider: AppleProvider.deviceCheck,
     webProvider: ReCaptchaEnterpriseProvider('site-key'),
   );
   ```
3. Firestore Security Rules enforce App Check: `allow read, write: if request.auth != null && request.appcheck.valid;`
4. Cloud Functions verify App Check token in the request context

Play Integrity replaces the deprecated SafetyNet attestation. It provides device verdict (MEETS_BASIC_INTEGRITY, MEETS_DEVICE_INTEGRITY, MEETS_STRONG_INTEGRITY) and app licensing verdict.

**Alternatives considered**:
- SafetyNet: Deprecated; Play Integrity is the successor
- Custom attestation: Unnecessary complexity when Firebase App Check handles it

---

## R-008: In-App Update Strategy (play-app-update)

**Context**: FR-038 requires unobtrusive banner for minor versions and blocking update for major versions with database migrations. User input specifies `play-app-update`.

**Decision**: Use a Flutter wrapper around the Google Play In-App Updates API (`play-app-update` / Play Core wrapper) with logic to select flexible vs. immediate mode based on version delta.

**Rationale**:
- **Flexible update** (minor version, e.g., 1.2.0 → 1.3.0): Download in background; show banner when ready; user installs at convenience
- **Immediate update** (major version with DB migration, e.g., 1.x → 2.x): Full-screen blocking UI; user must update before continuing
- Version comparison logic: Parse semver from `PackageInfo`; compare against remote config value for latest version and `requiresImmediateUpdate` flag
- Check frequency: On app foreground resume if last check was >7 days ago
- Remote config stores: `latestVersion`, `minimumVersion`, `requiresImmediateUpdate` flag

**Alternatives considered**:
- Firebase Remote Config only (no native update flow): User must go to Play Store manually; poor UX
- `upgrader` package: More opinionated; less control over flexible vs. immediate distinction

---

## R-009: RevenueCat Flutter Integration Patterns

**Context**: Constitution §III mandates RevenueCat as single entitlement source. FR-046 requires cross-platform subscription SDK.

**Decision**: Use `purchases_flutter` (RevenueCat SDK) with local entitlement caching and re-validation on sync cycle and app foreground.

**Rationale**:
- Initialise RevenueCat in `main.dart` with the app-specific API key
- `SubscriptionService` wraps RevenueCat: `isProUser()`, `purchasePro()`, `restorePurchases()`
- Entitlement state is cached locally in `SharedPreferences` for offline use
- Re-validate on: app foreground resume, sync cycle, subscription purchase/restore
- Free-tier checks (`canCreateNote()`, `canCreateRecording()`, `canCreateReminder()`) call `isProUser()` first, then check Isar counts
- Paywall is a reusable `PaywallSheet` bottom sheet widget in `lib/core/widgets/`
- Remote config (Firebase Remote Config) controls pricing tiers and limit thresholds for A/B testing (FR-047)

**Alternatives considered**:
- Custom backend entitlement: Constitution explicitly forbids this
- Qonversion: Less ecosystem support than RevenueCat for Flutter

---

## R-010: Edge-to-Edge Display (Android 15 / SDK 35)

**Context**: User input specifies edge-to-edge via `WindowInsetsCompat` with no hardcoded insets. Constitution §IV reinforces this.

**Decision**: Enable edge-to-edge in the Activity theme and use Flutter's `MediaQuery.viewPadding` / `SafeArea` / `Scaffold` for inset handling.

**Rationale**:
- Android 15 (SDK 35) makes edge-to-edge the default for apps targeting SDK 35
- In `styles.xml`: `<item name="android:windowOptOutEdgeToEdgeEnforcement">false</item>` (or simply don't opt out)
- Flutter handles system bar insets via `MediaQuery.viewPadding` and `SafeArea` widget
- The overlay uses `WindowInsetsCompat` on the native side to position correctly
- Never hardcode `24dp` for status bar or `48dp` for navigation bar
- All screens wrap content in `SafeArea` or use `Scaffold` (which handles it automatically)
- Overlay native code uses `WindowInsetsCompat.getInsets(WindowInsetsCompat.Type.systemBars())` for positioning

**Alternatives considered**:
- `SystemChrome.setEnabledSystemUIOverlays`: Deprecated approach; edge-to-edge is the modern standard

---

## R-011: RTL Support for Urdu and Arabic

**Context**: User input requires full RTL support for Urdu and Arabic with `Directionality` widget on all screens.

**Decision**: Use Flutter's built-in `Directionality` and `intl` package for locale-aware layout, with explicit RTL testing for all 12 screens.

**Rationale**:
- `MaterialApp` supports `locale` and `supportedLocales` which automatically set text direction
- All custom widgets must use `Directionality.of(context)` or `TextDirection` from the ambient locale
- Padding and alignment must use `EdgeInsetsDirectional` (not `EdgeInsets`) — `start`/`end` instead of `left`/`right`
- Icons that imply direction (arrows, swipe indicators) must be mirrored in RTL
- The overlay must also respect RTL — positioning logic uses `start`/`end` not `left`/`right`
- Testing: Run all 12 screens in both LTR and RTL locales during widget tests

**Alternatives considered**:
- Post-launch RTL: Would require retrofitting all screens; building RTL-first is cheaper

---

## R-012: Static App Shortcuts

**Context**: FR-040 specifies 3 static app shortcuts on long-press: Add Note, Recent Calls, Search Notes.

**Decision**: Define shortcuts in `res/xml/shortcuts.xml` with deep link intents to GoRouter routes.

**Rationale**:
- Static shortcuts are defined in XML and registered in `AndroidManifest.xml` via `<meta-data android:name="android.app.shortcuts" android:resource="@xml/shortcuts"/>`
- Each shortcut has a `targetPackage`, `targetClass`, and an `android:data` URI for the deep link:
  - Add Note: `interactnote://note/new` → opens NoteEditor with contact picker
  - Recent Calls: `interactnote://call-log` → opens Call Log tab
  - Search Notes: `interactnote://search` → opens search with keyboard focus
- GoRouter handles these deep link URIs and routes to the correct screen
- Maximum 4 static shortcuts allowed; we use 3

**Alternatives considered**:
- Dynamic shortcuts: Unnecessary for fixed actions; static is simpler and persists across app updates
