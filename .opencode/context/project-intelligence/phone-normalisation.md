<!--
title: Phone Number Normalisation
priority: 2
version: 1.0.0
created: 2026-04-05
sources:
  - docs/interactnote_prd.md (Section 6.3, Section 8 S8, Section 15 Part B Step 3)
  - AGENTS.md
-->

# Phone Number Normalisation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

All phone numbers in InterActNote must be normalised to E.164 format before
storage, comparison, or matching. Use `libphonenumber_plugin` exclusively.

## Normalisation Pattern

```dart
final normalised = await PhoneNumberUtil.normalizePhoneNumber(
  phoneNumber: rawNumber,
  isoCode: deviceSimCountryCode ?? 'PK',  // PK is the project's home market
);
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Matching Rules

Never compare raw strings. Always normalise both sides:

- **Incoming call number**: normalise with device SIM country code as hint
- **Stored contact numbers**: normalised at import time, stored in
  `normalisedNumber` field
- **Fallback**: if E.164 normalisation fails, match on last 7 digits

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Storage Schema

Every Contact document stores both:

- `rawNumbers: List<String>` — as entered by user or imported from device
- `normalisedNumbers: List<String>` — E.164 format, used for all lookups

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Codebase References

- Repository: `lib/features/contacts/data/` — contact repo normalises on save
- Service: `lib/core/services/` — phone normalisation service wraps libphonenumber
- Overlay lookup: `lib/features/call_overlay/` — normalises incoming number before DB query

## Non-Negotiable Rules

1. Never store un-normalised numbers in `normalisedNumbers` field
2. Never compare `rawNumber` directly for call matching
3. Always provide SIM country code hint for accurate parsing
4. Fall back to last-7-digit matching only when E.164 parsing fails
5. Re-normalise all stored numbers if the user changes their default country
