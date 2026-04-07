# Acceptance Test Plan: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `C:\Projects\InterActNote\specs\001-core-product-mvp\v-model\requirements.md`

## Overview

This document defines the acceptance test plan for the Core Product MVP. Every requirement in `requirements.md` is paired with one or more logical test cases (`ATP-*`) and one or more executable user scenarios (`SCN-*`) in BDD format. This file is being assembled incrementally in batches of 5 requirements.

## ID Schema

- **Test Case**: `ATP-{NNN}-{X}` — where `NNN` matches the parent REQ, `X` is a letter suffix
- **Scenario**: `SCN-{NNN}-{X}{#}` — nested under the parent ATP, with numeric suffix
- Example: `SCN-001-A1` → Scenario 1 of Test Case A validating `REQ-001`

## Acceptance Tests

### Requirement Validation: REQ-001 (Overlay appears for matched call)

#### Test Case: ATP-001-A (Matched incoming call shows overlay)
**Linked Requirement:** REQ-001  
**Description:** Validate that the system creates and displays the overlay when an incoming call is detected for a contact that matches local note data.  
**Validation Condition:** With call monitoring active and a locally matched contact present, an incoming call event results in a visible overlay instance for that contact.  
**Expected Result:** The overlay is visible on screen for the matched contact and is associated with the active incoming call.

* **User Scenario: SCN-001-A1**
  * **Given** call monitoring is active and local storage contains a contact whose normalized phone number matches the incoming caller number
  * **When** an incoming call is detected for that matched caller number
  * **Then** the system displays the floating overlay for that matched contact

#### Test Case: ATP-001-B (Matched outgoing call shows overlay)
**Linked Requirement:** REQ-001  
**Description:** Validate that the system also displays the overlay when an outgoing call is started for a contact that matches local note data.  
**Validation Condition:** With call monitoring active and a locally matched contact present, an outgoing call event results in a visible overlay instance for that contact.  
**Expected Result:** The overlay is visible on screen for the matched contact during the outgoing call flow.

* **User Scenario: SCN-001-B1**
  * **Given** call monitoring is active and local storage contains a contact whose normalized phone number matches the dialed caller number
  * **When** an outgoing call is initiated to that matched caller number
  * **Then** the system displays the floating overlay for that matched contact

### Requirement Validation: REQ-002 (All active notes appear in overlay)

#### Test Case: ATP-002-A (Overlay renders every active note)
**Linked Requirement:** REQ-002  
**Description:** Validate that the overlay includes all active notes for the matched contact rather than a partial subset.  
**Validation Condition:** When a matched contact has multiple active notes in local storage, each active note is present in the overlay note list.  
**Expected Result:** The overlay shows every active note linked to the matched contact with no active note omitted.

* **User Scenario: SCN-002-A1**
  * **Given** local storage contains a matched contact with three active notes
  * **When** a call for that contact triggers the overlay
  * **Then** the overlay displays all three active notes for that contact

#### Test Case: ATP-002-B (Overlay preserves completeness with scrollable note lists)
**Linked Requirement:** REQ-002  
**Description:** Validate that the overlay still exposes the full active-note set when the note count exceeds the initially visible area.  
**Validation Condition:** When the matched contact has more active notes than fit in the initial overlay viewport, the user can access the full active-note list within the overlay.  
**Expected Result:** Every active note remains accessible in the overlay even when scrolling is required.

* **User Scenario: SCN-002-B1**
  * **Given** local storage contains a matched contact with more active notes than the overlay can show without scrolling
  * **When** the overlay opens for that contact during a call
  * **Then** the user can access the full set of active notes from within the overlay

### Requirement Validation: REQ-003 (Overlay appears during ringing state)

#### Test Case: ATP-003-A (Incoming ringing state shows overlay before answer)
**Linked Requirement:** REQ-003  
**Description:** Validate that the overlay is shown during the ringing phase and does not wait for the call to connect.  
**Validation Condition:** For a matched incoming call that is still ringing, the overlay becomes visible before the call is answered.  
**Expected Result:** The overlay is visible while the phone is ringing and before the call transitions to the connected state.

* **User Scenario: SCN-003-A1**
  * **Given** a matched incoming call is in the ringing state and has not yet been answered
  * **When** the ringing state is detected by the system
  * **Then** the system shows the overlay before the call is answered

#### Test Case: ATP-003-B (Unanswered ringing call still triggers overlay)
**Linked Requirement:** REQ-003  
**Description:** Validate that the ringing-state trigger works even when the user never answers the call.  
**Validation Condition:** For a matched incoming call that rings and then ends unanswered, the overlay still appears during the ringing interval.  
**Expected Result:** The overlay is shown while the call is ringing even if the call disconnects before answer.

* **User Scenario: SCN-003-B1**
  * **Given** a matched incoming call begins ringing and the user does not answer it
  * **When** the system observes the ringing state before the call disconnects
  * **Then** the overlay is shown during that ringing interval

### Requirement Validation: REQ-004 (Overlay remains visible for active call duration)

#### Test Case: ATP-004-A (Connected call keeps overlay visible)
**Linked Requirement:** REQ-004  
**Description:** Validate that the overlay stays visible from call connection until call termination.  
**Validation Condition:** For a matched call that transitions from ringing to connected, the overlay remains displayed throughout the connected interval.  
**Expected Result:** The overlay stays visible for the full duration of the active call and does not dismiss before the call ends.

* **User Scenario: SCN-004-A1**
  * **Given** the overlay is already visible for a matched ringing call
  * **When** the user answers the call and the call enters the active state
  * **Then** the overlay remains visible until the call ends

#### Test Case: ATP-004-B (Foreground changes do not dismiss active-call overlay)
**Linked Requirement:** REQ-004  
**Description:** Validate that the overlay remains visible during an active call even when the user is interacting with another app.  
**Validation Condition:** During an active matched call, switching the device foreground to another application does not dismiss the overlay.  
**Expected Result:** The overlay remains visible during the active call despite foreground application changes.

* **User Scenario: SCN-004-B1**
  * **Given** a matched call is active and the overlay is visible
  * **When** the user brings another application to the foreground during the active call
  * **Then** the overlay remains visible for the duration of the active call

### Requirement Validation: REQ-005 (Overlay remains visible after call end for configured grace period)

#### Test Case: ATP-005-A (Default grace period is applied after normal call end)
**Linked Requirement:** REQ-005  
**Description:** Validate that the overlay remains available after a normal call ends for the currently configured grace duration.  
**Validation Condition:** After a normal matched call ends, the overlay remains visible for the configured grace-period value before dismissal.  
**Expected Result:** The overlay stays visible after call end for the configured grace interval and dismisses only after that interval expires.

* **User Scenario: SCN-005-A1**
  * **Given** the grace period is configured to 30 seconds and the overlay is visible for an active matched call
  * **When** the call ends normally
  * **Then** the overlay remains visible for 30 seconds before dismissal

#### Test Case: ATP-005-B (Updated grace period setting changes post-call visibility)
**Linked Requirement:** REQ-005  
**Description:** Validate that the grace period used after call end reflects the current user setting.  
**Validation Condition:** After the user changes the configured grace period, the next matched call uses the updated value for post-call overlay visibility.  
**Expected Result:** The overlay remains visible after the next matched call ends for the updated configured grace interval.

* **User Scenario: SCN-005-B1**
  * **Given** the user has changed the grace period setting from 30 seconds to 60 seconds
  * **When** the next matched call ends normally while the overlay is visible
  * **Then** the overlay remains visible for 60 seconds before dismissal

### Requirement Validation: REQ-006 (Inline note editing from overlay)

#### Test Case: ATP-006-A (Overlay saves note edit without leaving call screen)
**Linked Requirement:** REQ-006  
**Description:** Validate that the user can create or update note content directly from the overlay while remaining in the active call context.  
**Validation Condition:** During an active or grace-period overlay session, the user can submit note text and the note is persisted without navigating away from the call experience.  
**Expected Result:** The updated note is saved and the call overlay remains in context without forcing a full-screen screen change.

* **User Scenario: SCN-006-A1**
  * **Given** a matched call is active and the overlay note editor is visible
  * **When** the user enters note text and saves it from the overlay
  * **Then** the note is persisted and the user remains in the call overlay context

#### Test Case: ATP-006-B (Overlay edit survives active-call context)
**Linked Requirement:** REQ-006  
**Description:** Validate that inline editing does not require the user to leave the current foreground app or call screen.  
**Validation Condition:** While another app is foregrounded during a call, the user can edit and save note content from the overlay and no route change to the main app occurs.  
**Expected Result:** The note is saved from the overlay and the device remains in the original call/foreground-app context.

* **User Scenario: SCN-006-B1**
  * **Given** a matched call is active while another application is in the foreground and the overlay is visible
  * **When** the user edits and saves note text from the overlay
  * **Then** the note is saved without navigating to the full InterActNote application

### Requirement Validation: REQ-007 (Overlay can collapse into floating icon)

#### Test Case: ATP-007-A (User collapses visible overlay)
**Linked Requirement:** REQ-007  
**Description:** Validate that a visible overlay can be collapsed into the smaller floating icon state.  
**Validation Condition:** While the overlay is visible, invoking the collapse action changes the overlay to the minimized icon representation.  
**Expected Result:** The large overlay is replaced by the smaller floating icon and the call context remains active.

* **User Scenario: SCN-007-A1**
  * **Given** a matched call overlay is visible on screen
  * **When** the user invokes the collapse action on the overlay
  * **Then** the overlay changes to the smaller floating icon state

#### Test Case: ATP-007-B (Collapsed state preserves active call context)
**Linked Requirement:** REQ-007  
**Description:** Validate that collapsing the overlay does not terminate the underlying active-call context.  
**Validation Condition:** After collapse, the system still associates the floating icon with the same active call and matched contact until dismissal or call end.  
**Expected Result:** The floating icon remains visible for the same active call context after collapse.

* **User Scenario: SCN-007-B1**
  * **Given** a matched call overlay is visible for an active call
  * **When** the user collapses the overlay into the floating icon state
  * **Then** the floating icon remains active for that same call and contact context

### Requirement Validation: REQ-008 (Collapsed overlay can reopen)

#### Test Case: ATP-008-A (Tap on floating icon reopens overlay)
**Linked Requirement:** REQ-008  
**Description:** Validate that tapping the floating icon restores the full overlay view.  
**Validation Condition:** When the overlay is in the collapsed floating-icon state, a tap on that icon restores the expanded overlay for the same call.  
**Expected Result:** The full overlay is restored with the same contact and note context that existed before collapse.

* **User Scenario: SCN-008-A1**
  * **Given** the overlay is in the collapsed floating icon state for a matched call
  * **When** the user taps the floating icon
  * **Then** the full overlay reopens for that same call and contact

#### Test Case: ATP-008-B (Reopened overlay preserves note context)
**Linked Requirement:** REQ-008  
**Description:** Validate that reopening the overlay does not lose the active note content or call association.  
**Validation Condition:** After collapse and reopen, the expanded overlay contains the same matched contact and current note content state as before collapse.  
**Expected Result:** The reopened overlay preserves the active note context and call association.

* **User Scenario: SCN-008-B1**
  * **Given** the user has collapsed a matched call overlay after viewing existing note content
  * **When** the user reopens the overlay from the floating icon
  * **Then** the overlay shows the same matched contact and current note context that existed before collapse

### Requirement Validation: REQ-009 (Overlay suppressed during Android Auto)

#### Test Case: ATP-009-A (Android Auto blocks overlay display)
**Linked Requirement:** REQ-009  
**Description:** Validate that the system does not display the overlay while Android Auto mode is active.  
**Validation Condition:** When Android Auto mode is active and a matched call occurs, the overlay is not shown.  
**Expected Result:** No overlay window appears while Android Auto is active during the matched call.

* **User Scenario: SCN-009-A1**
  * **Given** Android Auto mode is active and local storage contains a matched contact for the incoming call
  * **When** the matched call is detected during Android Auto mode
  * **Then** the system does not display the overlay

#### Test Case: ATP-009-B (Android Auto suppression applies to outgoing calls)
**Linked Requirement:** REQ-009  
**Description:** Validate that Android Auto suppression also blocks the overlay for outgoing matched calls.  
**Validation Condition:** When Android Auto mode is active and a matched outgoing call begins, the overlay remains suppressed.  
**Expected Result:** No overlay window appears for the matched outgoing call while Android Auto mode is active.

* **User Scenario: SCN-009-B1**
  * **Given** Android Auto mode is active and local storage contains a matched contact for the dialed number
  * **When** the user initiates a matched outgoing call during Android Auto mode
  * **Then** the system does not display the overlay

### Requirement Validation: REQ-010 (Overlay suppressed during DND without override)

#### Test Case: ATP-010-A (DND without override suppresses overlay)
**Linked Requirement:** REQ-010  
**Description:** Validate that the overlay is suppressed when Do Not Disturb is active and the user has not enabled the DND override setting.  
**Validation Condition:** When the interruption filter indicates Do Not Disturb and the override setting is disabled, a matched call does not produce an overlay.  
**Expected Result:** No overlay appears while Do Not Disturb is active and the DND override setting is disabled.

* **User Scenario: SCN-010-A1**
  * **Given** Do Not Disturb is active and the DND override setting is disabled for the user
  * **When** a matched call is detected
  * **Then** the system does not display the overlay

#### Test Case: ATP-010-B (Suppression decision re-evaluates current DND setting)
**Linked Requirement:** REQ-010  
**Description:** Validate that suppression is based on the current user setting and current DND state at the time the call is detected.  
**Validation Condition:** When Do Not Disturb is active with override disabled at call-detection time, overlay suppression occurs even if the setting was previously enabled in an earlier session.  
**Expected Result:** Overlay suppression reflects the current DND state and current override setting at the moment the call is detected.

* **User Scenario: SCN-010-B1**
  * **Given** Do Not Disturb is active and the user has disabled the DND override setting before the next call begins
  * **When** the next matched call is detected
  * **Then** the system suppresses the overlay based on the current DND state and current override setting

### Requirement Validation: REQ-011 (Dropped-call draft auto-saves every 3 seconds)

#### Test Case: ATP-011-A (Grace-period draft persists on 3-second cadence)
**Linked Requirement:** REQ-011  
**Description:** Validate that draft note text entered during the dropped-call grace period is persisted at 3-second intervals.  
**Validation Condition:** During a dropped-call grace period with active typing, draft content is written to local storage every 3 seconds until the note is saved or the overlay is dismissed.  
**Expected Result:** A locally stored draft reflects the latest content entered at the next 3-second autosave interval.

* **User Scenario: SCN-011-A1**
  * **Given** a dropped-call grace period is active and the overlay draft editor contains unsaved text
  * **When** 3 seconds elapse while the user continues editing during the grace period
  * **Then** the current draft content is persisted to local storage

#### Test Case: ATP-011-B (Recovered draft contains last autosaved content)
**Linked Requirement:** REQ-011  
**Description:** Validate that the most recent 3-second autosave is available for recovery after interruption.  
**Validation Condition:** If the overlay session ends unexpectedly after at least one autosave interval, the stored draft content matches the most recently autosaved text.  
**Expected Result:** Draft recovery returns the latest autosaved content rather than an empty or stale draft.

* **User Scenario: SCN-011-B1**
  * **Given** a dropped-call grace period has already persisted draft content at a 3-second autosave interval
  * **When** the overlay session is interrupted before the note is explicitly saved
  * **Then** the recovered draft matches the most recently autosaved content

### Requirement Validation: REQ-012 (Grace timer pauses while typing and resumes after 10 seconds of inactivity)

#### Test Case: ATP-012-A (Typing pauses grace timer)
**Linked Requirement:** REQ-012  
**Description:** Validate that active typing halts grace-period countdown progression.  
**Validation Condition:** During the grace period, entering text causes the countdown to stop decreasing while typing remains active.  
**Expected Result:** The grace timer value does not decrease while the user is actively typing in the overlay editor.

* **User Scenario: SCN-012-A1**
  * **Given** a dropped-call grace period countdown is active and the overlay note editor is focused
  * **When** the user actively types in the note editor
  * **Then** the grace timer stops decreasing while typing continues

#### Test Case: ATP-012-B (Timer resumes after 10 seconds of inactivity)
**Linked Requirement:** REQ-012  
**Description:** Validate that the paused timer resumes exactly after 10 seconds without typing input.  
**Validation Condition:** After typing stops during the grace period, the timer remains paused for 10 seconds of inactivity and then resumes countdown.  
**Expected Result:** The countdown restarts only after 10 consecutive seconds with no typing activity.

* **User Scenario: SCN-012-B1**
  * **Given** the grace timer is paused because the user was typing in the overlay note editor
  * **When** 10 seconds pass with no further typing input
  * **Then** the grace timer resumes counting down

### Requirement Validation: REQ-013 (Persistent note prompt notification after dropped-call expiry)

#### Test Case: ATP-013-A (Persistent notification posted when grace expires without save)
**Linked Requirement:** REQ-013  
**Description:** Validate that the system posts a persistent note prompt if a dropped-call grace period ends without a saved note.  
**Validation Condition:** For a dropped-call grace period that reaches expiry without a note save event, the system posts a persistent notification prompting note creation.  
**Expected Result:** A persistent notification prompting note creation is visible immediately after grace-period expiry.

* **User Scenario: SCN-013-A1**
  * **Given** a dropped-call grace period is active and no note has been saved for that call
  * **When** the grace period reaches expiry
  * **Then** the system posts a persistent notification prompting note creation

#### Test Case: ATP-013-B (Saved note prevents persistent notification)
**Linked Requirement:** REQ-013  
**Description:** Validate that the notification is not posted when the user saves a note before grace expiry.  
**Validation Condition:** If a note save event occurs before dropped-call grace expiry, the persistent prompt notification is not posted.  
**Expected Result:** No persistent dropped-call note prompt notification is displayed after grace expiry when a note has already been saved.

* **User Scenario: SCN-013-B1**
  * **Given** a dropped-call grace period is active for a matched contact
  * **When** the user saves a note before the grace period expires
  * **Then** the system does not post the persistent dropped-call note prompt notification

### Requirement Validation: REQ-014 (No-notes state and Add Note prompt)

#### Test Case: ATP-014-A (Overlay shows empty-note state for matched contact)
**Linked Requirement:** REQ-014  
**Description:** Validate that the overlay displays an explicit empty-note state when a matched contact has no active notes.  
**Validation Condition:** When the matched contact has zero active notes, the overlay displays the no-notes message instead of a blank note area.  
**Expected Result:** The overlay shows a visible no-notes state for the matched contact.

* **User Scenario: SCN-014-A1**
  * **Given** local storage contains a matched contact with no active notes
  * **When** a call for that contact triggers the overlay
  * **Then** the overlay displays the no-notes state for that contact

#### Test Case: ATP-014-B (Empty-note state includes Add Note prompt)
**Linked Requirement:** REQ-014  
**Description:** Validate that the no-notes state includes a visible prompt for creating a note.  
**Validation Condition:** When the overlay displays the empty-note state for a matched contact, an Add Note prompt is present and actionable.  
**Expected Result:** The empty-note state includes a visible Add Note prompt for the matched contact.

* **User Scenario: SCN-014-B1**
  * **Given** the overlay is showing the no-notes state for a matched contact
  * **When** the user views the empty-note state during the call
  * **Then** the overlay displays an Add Note prompt for that contact

### Requirement Validation: REQ-015 (Overlay triggers even when app process was killed)

#### Test Case: ATP-015-A (Incoming matched call relaunches overlay after process death)
**Linked Requirement:** REQ-015  
**Description:** Validate that call detection and overlay display still work after the operating system has killed the app process.  
**Validation Condition:** With the app process killed and required permissions already granted, a matched incoming call still results in a visible overlay.  
**Expected Result:** The overlay is displayed for the matched incoming call even though the app process had previously been killed.

* **User Scenario: SCN-015-A1**
  * **Given** the operating system has killed the app process and all required overlay and call-monitoring permissions were previously granted
  * **When** a matched incoming call is detected
  * **Then** the system displays the overlay for that matched call

#### Test Case: ATP-015-B (Recovered overlay still uses local contact and note data)
**Linked Requirement:** REQ-015  
**Description:** Validate that the post-kill overlay path still resolves contact and note data from local storage.  
**Validation Condition:** After process death, the next matched incoming call resolves the contact and note data from local storage and displays them in the overlay.  
**Expected Result:** The overlay appears after process death with the correct locally stored matched contact and note context.

* **User Scenario: SCN-015-B1**
  * **Given** the app process was killed after a matched contact and its active notes had already been stored locally
  * **When** the next matched incoming call is detected
  * **Then** the overlay shows the correct locally stored contact and note context for that call

### Requirement Validation: REQ-016 (User can create a note for a selected contact)

#### Test Case: ATP-016-A (Create note from selected contact)
**Linked Requirement:** REQ-016  
**Description:** Validate that the user can create a new note for the currently selected contact.  
**Validation Condition:** From a selected contact context, submitting valid note content creates a new note linked to that contact.  
**Expected Result:** A new note is stored and appears in the selected contact note list.

* **User Scenario: SCN-016-A1**
  * **Given** the user is viewing a selected contact and no creation limit blocks note entry
  * **When** the user enters valid note content and saves it
  * **Then** the system creates a new note for that contact

#### Test Case: ATP-016-B (Created note remains linked to selected contact)
**Linked Requirement:** REQ-016  
**Description:** Validate that a created note is associated with the contact from which creation was started.  
**Validation Condition:** When the user creates a note from a selected contact screen, the resulting note is linked only to that contact record.  
**Expected Result:** The note is visible under the originating contact and is not assigned to a different contact.

* **User Scenario: SCN-016-B1**
  * **Given** the user starts note creation from a selected contact screen
  * **When** the user saves the new note
  * **Then** the saved note is linked to that selected contact

### Requirement Validation: REQ-017 (User can edit an existing note)

#### Test Case: ATP-017-A (Edit existing note content)
**Linked Requirement:** REQ-017  
**Description:** Validate that the user can update the content of an existing note.  
**Validation Condition:** When the user opens an existing note and saves modified text, the system persists the updated content for that same note.  
**Expected Result:** The note content is updated and the edited version is shown on subsequent reads.

* **User Scenario: SCN-017-A1**
  * **Given** an existing note is available for a contact
  * **When** the user changes the note text and saves the edit
  * **Then** the system stores the updated content for that note

#### Test Case: ATP-017-B (Edit preserves note identity)
**Linked Requirement:** REQ-017  
**Description:** Validate that editing a note changes its content without creating a duplicate note record.  
**Validation Condition:** After a note edit is saved, the original note identifier remains in use and no extra note is created.  
**Expected Result:** The existing note is updated in place and note count remains unchanged.

* **User Scenario: SCN-017-B1**
  * **Given** a contact has one existing note
  * **When** the user edits and saves that note
  * **Then** the system updates the existing note without creating an additional note

### Requirement Validation: REQ-018 (User can deactivate a note without deleting it)

#### Test Case: ATP-018-A (Deactivate active note)
**Linked Requirement:** REQ-018  
**Description:** Validate that the user can move an active note into the deactivated state without deleting it.  
**Validation Condition:** When the user selects the deactivate action on an active note, the note state changes to deactivated and the note remains stored.  
**Expected Result:** The note is marked deactivated and remains available for later viewing or restoration.

* **User Scenario: SCN-018-A1**
  * **Given** a contact has an active note
  * **When** the user chooses the deactivate action for that note
  * **Then** the system changes the note state to deactivated without deleting it

#### Test Case: ATP-018-B (Deactivated note can still be retrieved)
**Linked Requirement:** REQ-018  
**Description:** Validate that deactivation preserves the stored note record for later access.  
**Validation Condition:** After a note is deactivated, the note remains queryable through views that include deactivated notes.  
**Expected Result:** The note still exists in storage after deactivation.

* **User Scenario: SCN-018-B1**
  * **Given** a note has already been deactivated
  * **When** the user opens a view that includes deactivated notes
  * **Then** the deactivated note is still present

### Requirement Validation: REQ-019 (User can soft-delete a note)

#### Test Case: ATP-019-A (Soft-delete marks note deleted)
**Linked Requirement:** REQ-019  
**Description:** Validate that deleting a note moves it to a soft-deleted state rather than immediate permanent removal.  
**Validation Condition:** When the user selects delete for an existing note, the system marks the note as deleted with retention metadata instead of purging it immediately.  
**Expected Result:** The note enters the soft-deleted state and is removed from normal active views.

* **User Scenario: SCN-019-A1**
  * **Given** a contact has an existing note
  * **When** the user deletes that note
  * **Then** the system marks the note as soft-deleted instead of permanently purging it immediately

#### Test Case: ATP-019-B (Soft-deleted note leaves active list)
**Linked Requirement:** REQ-019  
**Description:** Validate that a soft-deleted note no longer appears in standard note lists.  
**Validation Condition:** After soft deletion, the note is excluded from normal active-note views for the contact.  
**Expected Result:** The deleted note is absent from the standard active note list.

* **User Scenario: SCN-019-B1**
  * **Given** a note has been soft-deleted
  * **When** the user views the standard note list for that contact
  * **Then** the soft-deleted note is not shown in the active list

### Requirement Validation: REQ-020 (User can search notes by keyword)

#### Test Case: ATP-020-A (Keyword search returns matching notes)
**Linked Requirement:** REQ-020  
**Description:** Validate that searching by keyword returns notes whose content matches the entered term.  
**Validation Condition:** When the user submits a keyword present in stored note content, matching notes are included in search results.  
**Expected Result:** Search results contain notes with content matching the keyword.

* **User Scenario: SCN-020-A1**
  * **Given** multiple notes exist and at least one contains the keyword "follow-up"
  * **When** the user searches notes for "follow-up"
  * **Then** the matching notes are returned in the search results

#### Test Case: ATP-020-B (Search excludes non-matching notes)
**Linked Requirement:** REQ-020  
**Description:** Validate that note search does not include notes that do not match the keyword.  
**Validation Condition:** When the user searches using a specific keyword, notes whose content does not match that keyword are excluded from results.  
**Expected Result:** Only matching notes appear in the search results.

* **User Scenario: SCN-020-B1**
  * **Given** stored notes include both matching and non-matching content for a search term
  * **When** the user executes the keyword search
  * **Then** the result list excludes notes that do not match the term

### Requirement Validation: REQ-021 (Note drafts auto-save to local storage every 3 seconds)

#### Test Case: ATP-021-A (Editor draft auto-saves on 3-second interval)
**Linked Requirement:** REQ-021  
**Description:** Validate that note drafts are persisted to local storage every 3 seconds while editing.  
**Validation Condition:** While the user edits a note draft, local draft state is written at each 3-second autosave interval.  
**Expected Result:** The latest draft content is present in local storage at the next 3-second autosave checkpoint.

* **User Scenario: SCN-021-A1**
  * **Given** the user is editing a note draft with unsaved changes
  * **When** 3 seconds elapse during editing
  * **Then** the current draft content is auto-saved to local storage

#### Test Case: ATP-021-B (Draft recovers from local autosave)
**Linked Requirement:** REQ-021  
**Description:** Validate that the editor can restore the most recent autosaved note draft from local storage.  
**Validation Condition:** After an editor interruption occurring after at least one autosave interval, reopening the draft restores the latest autosaved content.  
**Expected Result:** The recovered draft matches the most recent local autosave.

* **User Scenario: SCN-021-B1**
  * **Given** a note draft has been auto-saved locally during editing
  * **When** the editing session is interrupted and the user returns to the draft
  * **Then** the editor restores the latest auto-saved local content

### Requirement Validation: REQ-022 (Note content capped at 2000 characters)

#### Test Case: ATP-022-A (Valid note at character limit saves)
**Linked Requirement:** REQ-022  
**Description:** Validate that note content up to the 2000-character limit is accepted.  
**Validation Condition:** When the user saves a note whose content length is exactly 2000 characters, the note is accepted.  
**Expected Result:** The system saves the note successfully at the maximum allowed length.

* **User Scenario: SCN-022-A1**
  * **Given** the user has entered a note containing exactly 2000 characters
  * **When** the user saves the note
  * **Then** the system accepts and stores the note

#### Test Case: ATP-022-B (Note beyond limit is blocked)
**Linked Requirement:** REQ-022  
**Description:** Validate that note content longer than 2000 characters cannot be saved.  
**Validation Condition:** When note content exceeds 2000 characters, the system blocks completion of the save operation.  
**Expected Result:** The note is not saved with content beyond the allowed limit.

* **User Scenario: SCN-022-B1**
  * **Given** the user has entered a note containing more than 2000 characters
  * **When** the user attempts to save the note
  * **Then** the system prevents the save because the content exceeds the maximum length

### Requirement Validation: REQ-023 (Deactivated notes hidden from overlay by default)

#### Test Case: ATP-023-A (Overlay excludes deactivated notes by default)
**Linked Requirement:** REQ-023  
**Description:** Validate that deactivated notes are omitted from the overlay when the default visibility setting is in effect.  
**Validation Condition:** For a matched contact with both active and deactivated notes, the overlay default view includes only active notes.  
**Expected Result:** Deactivated notes do not appear in the overlay by default.

* **User Scenario: SCN-023-A1**
  * **Given** a matched contact has one active note and one deactivated note
  * **When** the overlay opens with default note visibility settings
  * **Then** only the active note is shown in the overlay

#### Test Case: ATP-023-B (Default hidden state persists across calls)
**Linked Requirement:** REQ-023  
**Description:** Validate that default suppression of deactivated notes is consistently applied on later overlays.  
**Validation Condition:** Across repeated overlay launches with default settings, deactivated notes remain excluded unless the user explicitly enables them.  
**Expected Result:** Deactivated notes stay hidden on subsequent overlay sessions by default.

* **User Scenario: SCN-023-B1**
  * **Given** a deactivated note exists for a matched contact and no setting to show deactivated notes has been enabled
  * **When** the contact triggers the overlay on a later call
  * **Then** the deactivated note remains hidden from the overlay

### Requirement Validation: REQ-024 (User toggle displays deactivated notes)

#### Test Case: ATP-024-A (Toggle reveals deactivated notes)
**Linked Requirement:** REQ-024  
**Description:** Validate that enabling the user-controlled visibility toggle causes deactivated notes to be shown.  
**Validation Condition:** When the deactivated-note visibility toggle is enabled, the overlay or note view includes deactivated notes in addition to active ones.  
**Expected Result:** Deactivated notes become visible after the user enables the toggle.

* **User Scenario: SCN-024-A1**
  * **Given** a contact has deactivated notes and the user can access the deactivated-note visibility toggle
  * **When** the user enables the toggle
  * **Then** the system displays the deactivated notes

#### Test Case: ATP-024-B (Toggle can be disabled again)
**Linked Requirement:** REQ-024  
**Description:** Validate that the user-controlled toggle can be turned off to hide deactivated notes again.  
**Validation Condition:** After the user enables deactivated-note visibility, disabling the toggle removes deactivated notes from the standard view.  
**Expected Result:** Deactivated notes are hidden again when the toggle is turned off.

* **User Scenario: SCN-024-B1**
  * **Given** the user previously enabled the deactivated-note visibility toggle
  * **When** the user disables that toggle
  * **Then** the system hides deactivated notes from the standard view again

### Requirement Validation: REQ-025 (Soft-deleted note purged after 30 days)

#### Test Case: ATP-025-A (Purge occurs at 30-day retention threshold)
**Linked Requirement:** REQ-025  
**Description:** Validate that soft-deleted notes are permanently removed once the 30-day retention period elapses.  
**Validation Condition:** When a soft-deleted note reaches 30 days since deletion, the purge process permanently removes it from storage.  
**Expected Result:** The soft-deleted note no longer exists after the 30-day purge point.

* **User Scenario: SCN-025-A1**
  * **Given** a note was soft-deleted 30 days ago
  * **When** the purge process runs
  * **Then** the note is permanently removed from storage

#### Test Case: ATP-025-B (Retention preserves note before threshold)
**Linked Requirement:** REQ-025  
**Description:** Validate that a soft-deleted note remains retained until the 30-day threshold is reached.  
**Validation Condition:** When a soft-deleted note is younger than 30 days, the purge process does not remove it permanently.  
**Expected Result:** The note remains retained until the configured purge window completes.

* **User Scenario: SCN-025-B1**
  * **Given** a note was soft-deleted fewer than 30 days ago
  * **When** the purge process runs before the retention threshold is reached
  * **Then** the note remains stored in the soft-deleted state

### Requirement Validation: REQ-026 (Note search runs entirely from local storage)

#### Test Case: ATP-026-A (Search succeeds offline from local data)
**Linked Requirement:** REQ-026  
**Description:** Validate that note search can be executed with no network connectivity by using local storage only.  
**Validation Condition:** When the device is offline, a keyword search against stored notes still returns local matches.  
**Expected Result:** Search results are returned while offline without requiring network access.

* **User Scenario: SCN-026-A1**
  * **Given** notes are stored locally and the device has no network connectivity
  * **When** the user searches notes by keyword
  * **Then** the system returns matching results from local storage

#### Test Case: ATP-026-B (Search does not depend on network request)
**Linked Requirement:** REQ-026  
**Description:** Validate that note search remains available even when cloud services cannot be reached.  
**Validation Condition:** During a network outage or backend failure, the search operation completes from local data without requiring a cloud response.  
**Expected Result:** Search remains functional independently of cloud availability.

* **User Scenario: SCN-026-B1**
  * **Given** cloud services are unreachable but local notes exist on the device
  * **When** the user initiates a note search
  * **Then** the system completes the search without waiting for a network response

### Requirement Validation: REQ-027 (Paywall appears before 51st active note on free tier)

#### Test Case: ATP-027-A (Free-tier note limit blocks 51st active note)
**Linked Requirement:** REQ-027  
**Description:** Validate that a free-tier user is shown a paywall before a 51st active note is created.  
**Validation Condition:** When a free-tier user already has 50 active notes and attempts to create another active note, the paywall is presented before creation completes.  
**Expected Result:** The paywall appears and the 51st active note is not created.

* **User Scenario: SCN-027-A1**
  * **Given** a free-tier user already has 50 active notes
  * **When** the user attempts to create another active note
  * **Then** the system shows a paywall before creating note 51

#### Test Case: ATP-027-B (Existing notes remain accessible at limit)
**Linked Requirement:** REQ-027  
**Description:** Validate that reaching the free-tier limit does not hide or lock existing notes.  
**Validation Condition:** After the paywall is shown for a 51st note attempt, the user's existing 50 active notes remain visible and usable.  
**Expected Result:** Existing notes stay accessible even though new note creation is blocked.

* **User Scenario: SCN-027-B1**
  * **Given** a free-tier user was blocked from creating note 51 by the paywall
  * **When** the user returns to their existing notes
  * **Then** all previously created notes remain accessible

### Requirement Validation: REQ-028 (Email/password account creation and sign-in)

#### Test Case: ATP-028-A (User signs up with email and password)
**Linked Requirement:** REQ-028  
**Description:** Validate that a new account can be created using email and password credentials.  
**Validation Condition:** When a new user submits valid email and password values through the sign-up flow, an account is created successfully.  
**Expected Result:** The user account is created and the user is signed in.

* **User Scenario: SCN-028-A1**
  * **Given** a new user is on the authentication screen
  * **When** the user submits valid email and password credentials through sign-up
  * **Then** the system creates the account and signs the user in

#### Test Case: ATP-028-B (Returning user signs in with email and password)
**Linked Requirement:** REQ-028  
**Description:** Validate that an existing user can sign in using email and password.  
**Validation Condition:** When an existing account holder submits valid email and password credentials through sign-in, authenticated access is granted.  
**Expected Result:** The existing user is signed in successfully.

* **User Scenario: SCN-028-B1**
  * **Given** an existing user account has already been created with email and password
  * **When** the user submits valid sign-in credentials
  * **Then** the system signs the user in successfully

### Requirement Validation: REQ-029 (Google sign-in support)

#### Test Case: ATP-029-A (Google account sign-in completes)
**Linked Requirement:** REQ-029  
**Description:** Validate that the user can authenticate by selecting a Google account.  
**Validation Condition:** When the user completes the Google account chooser with a valid Google identity, sign-in succeeds without requiring a password entry step.  
**Expected Result:** The user is authenticated through Google sign-in.

* **User Scenario: SCN-029-A1**
  * **Given** the user is on the authentication screen and Google sign-in is available
  * **When** the user selects a valid Google account
  * **Then** the system signs the user in through Google

#### Test Case: ATP-029-B (Google sign-in reuses existing Google account)
**Linked Requirement:** REQ-029  
**Description:** Validate that a returning user can sign in again using Google without a password flow.  
**Validation Condition:** When a previously registered Google-backed user signs in again with the same Google account, authentication completes directly through Google.  
**Expected Result:** The returning user regains access without a password prompt.

* **User Scenario: SCN-029-B1**
  * **Given** a user previously registered with Google sign-in
  * **When** the user selects the same Google account on a later sign-in attempt
  * **Then** the system signs the user in without a password step

### Requirement Validation: REQ-030 (First-time signed-in user completes permission onboarding before home)

#### Test Case: ATP-030-A (Newly signed-in user is routed to onboarding)
**Linked Requirement:** REQ-030  
**Description:** Validate that first-time authenticated users enter permission onboarding before reaching the home screen.  
**Validation Condition:** After first successful sign-in, a user with no completed onboarding state is routed into permission onboarding instead of the home screen.  
**Expected Result:** Permission onboarding starts before home-screen access is granted.

* **User Scenario: SCN-030-A1**
  * **Given** a user has just signed in for the first time and onboarding is incomplete
  * **When** authentication succeeds
  * **Then** the system opens permission onboarding before the home screen

#### Test Case: ATP-030-B (Home screen waits for onboarding completion)
**Linked Requirement:** REQ-030  
**Description:** Validate that home-screen access is withheld until first-time permission onboarding has been completed or resolved.  
**Validation Condition:** While onboarding remains incomplete for a first-time signed-in user, navigation to the home screen does not occur.  
**Expected Result:** The user remains in onboarding until the flow is completed.

* **User Scenario: SCN-030-B1**
  * **Given** a first-time signed-in user is still in the permission onboarding flow
  * **When** the user has not yet completed the required onboarding steps
  * **Then** the system does not show the home screen yet

### Requirement Validation: REQ-031 (Permissions requested individually when first needed)

#### Test Case: ATP-031-A (Single permission requested for first-needed feature)
**Linked Requirement:** REQ-031  
**Description:** Validate that only the permission needed by the selected feature is requested at the time that feature is first used.  
**Validation Condition:** When the user first enters a feature that requires a not-yet-granted permission, the app requests only that single permission.  
**Expected Result:** Exactly one relevant permission request is initiated.

* **User Scenario: SCN-031-A1**
  * **Given** a required permission has not yet been granted for a feature the user is opening for the first time
  * **When** the user attempts to use that feature
  * **Then** the system requests only the single permission needed for that feature

#### Test Case: ATP-031-B (Unrelated permissions are not requested early)
**Linked Requirement:** REQ-031  
**Description:** Validate that unrelated permissions are not requested before their associated features are used.  
**Validation Condition:** When the user uses one feature that requires a specific permission, other feature permissions remain unrequested until their own first-use event.  
**Expected Result:** The app does not batch or pre-emptively request unrelated permissions.

* **User Scenario: SCN-031-B1**
  * **Given** multiple app features each require different permissions and only one feature is being used
  * **When** the first feature triggers its first permission request
  * **Then** the system does not request the unrelated permissions at the same time

### Requirement Validation: REQ-032 (Explanation screen shown before each first-time permission request)

#### Test Case: ATP-032-A (Rationale screen precedes OS permission dialog)
**Linked Requirement:** REQ-032  
**Description:** Validate that the app shows an explanation screen before a first-time permission request.  
**Validation Condition:** For a not-yet-requested permission, the app presents an explanation screen before invoking the operating-system permission dialog.  
**Expected Result:** The rationale screen appears before the OS permission prompt.

* **User Scenario: SCN-032-A1**
  * **Given** the user is about to request a permission for the first time
  * **When** the permission flow begins
  * **Then** the app first shows an explanation screen before the OS prompt

#### Test Case: ATP-032-B (Each first-time permission has its own explanation)
**Linked Requirement:** REQ-032  
**Description:** Validate that each permission receives its own rationale step the first time it is requested.  
**Validation Condition:** When different permissions are requested at separate times, each first-time request is preceded by a matching explanation screen.  
**Expected Result:** Every first-time permission request is individually explained.

* **User Scenario: SCN-032-B1**
  * **Given** the user later reaches a second feature that needs a different permission for the first time
  * **When** that second permission flow starts
  * **Then** the app shows a separate explanation screen for that permission before the OS prompt

### Requirement Validation: REQ-033 (Signed-in user data available on second signed-in device)

#### Test Case: ATP-033-A (Synced data appears on second device)
**Linked Requirement:** REQ-033  
**Description:** Validate that a signed-in user can access synced data after signing in on a second device.  
**Validation Condition:** When a user signs into a second device with the same account after data was synced from the first device, the second device loads that synced data.  
**Expected Result:** The signed-in user sees their synced data on the second device.

* **User Scenario: SCN-033-A1**
  * **Given** a user has synced notes and other account data from the first device
  * **When** the same user signs in on a second device
  * **Then** the second device loads that synced data for the account

#### Test Case: ATP-033-B (Second-device data matches account scope)
**Linked Requirement:** REQ-033  
**Description:** Validate that only data belonging to the signed-in account becomes available on the second device.  
**Validation Condition:** After second-device sign-in, loaded data is limited to the authenticated user's synchronized dataset.  
**Expected Result:** The second device displays only the signed-in user's data.

* **User Scenario: SCN-033-B1**
  * **Given** the user signs in on a second device with their own account
  * **When** synchronized data is downloaded to that device
  * **Then** only data belonging to that account is shown

### Requirement Validation: REQ-034 (User can delete their account)

#### Test Case: ATP-034-A (Account deletion can be initiated by user)
**Linked Requirement:** REQ-034  
**Description:** Validate that a signed-in user can initiate the account deletion flow.  
**Validation Condition:** When the user chooses the account deletion action and confirms it, the system starts the deletion workflow.  
**Expected Result:** The account deletion process is initiated successfully.

* **User Scenario: SCN-034-A1**
  * **Given** a user is signed in and has access to account management
  * **When** the user confirms the delete account action
  * **Then** the system initiates account deletion

#### Test Case: ATP-034-B (Deleted account cannot continue as signed in)
**Linked Requirement:** REQ-034  
**Description:** Validate that the deleted account no longer remains in an authenticated app session.  
**Validation Condition:** After account deletion completes, the previous authenticated session is no longer valid.  
**Expected Result:** The deleted account is no longer signed in to the app.

* **User Scenario: SCN-034-B1**
  * **Given** the account deletion workflow has completed for the current user
  * **When** the app checks the previous session state
  * **Then** the user is no longer authenticated with the deleted account

### Requirement Validation: REQ-035 (Account deletion removes cloud data and stored recordings)

#### Test Case: ATP-035-A (Cloud data removed on account deletion)
**Linked Requirement:** REQ-035  
**Description:** Validate that cloud-hosted user data is permanently removed as part of account deletion.  
**Validation Condition:** When account deletion completes, the user's cloud data records are no longer retrievable.  
**Expected Result:** The user's cloud data is permanently removed.

* **User Scenario: SCN-035-A1**
  * **Given** a signed-in user has synchronized cloud data
  * **When** the user deletes the account and the deletion completes
  * **Then** the cloud data for that user is permanently removed

#### Test Case: ATP-035-B (Stored recordings removed on account deletion)
**Linked Requirement:** REQ-035  
**Description:** Validate that stored recordings linked to the account are permanently removed during account deletion.  
**Validation Condition:** When account deletion completes, account-owned recordings are no longer available in storage.  
**Expected Result:** The user's stored recordings are permanently deleted.

* **User Scenario: SCN-035-B1**
  * **Given** a signed-in user has recordings stored for the account
  * **When** account deletion completes
  * **Then** the account's stored recordings are permanently removed

### Requirement Validation: REQ-036 (User can export notes and call metadata)

#### Test Case: ATP-036-A (Export file includes notes and call metadata)
**Linked Requirement:** REQ-036  
**Description:** Validate that the export workflow produces a downloadable file containing notes and call metadata for the user.  
**Validation Condition:** When the user runs data export, the generated file contains the user's note records and call metadata.  
**Expected Result:** A downloadable export file is produced with notes and call metadata.

* **User Scenario: SCN-036-A1**
  * **Given** a signed-in user has notes and call metadata stored in the account
  * **When** the user chooses the export data action
  * **Then** the system generates a downloadable file containing the notes and call metadata

#### Test Case: ATP-036-B (Export available to signed-in user on demand)
**Linked Requirement:** REQ-036  
**Description:** Validate that export can be initiated by the user from the account area without additional platform-specific tooling.  
**Validation Condition:** A signed-in user can trigger the export flow on demand from the app's account-management area.  
**Expected Result:** The export flow starts and provides a downloadable result to the user.

* **User Scenario: SCN-036-B1**
  * **Given** a signed-in user is in the account-management area
  * **When** the user requests a data export
  * **Then** the export flow starts and returns a downloadable result

### Requirement Validation: REQ-037 (Unified contact screen with header and tabs)

#### Test Case: ATP-037-A (Contact screen shows header and three tabs)
**Linked Requirement:** REQ-037  
**Description:** Validate that the contact screen provides the unified layout with a header and the Notes, Recordings, and Call History tabs.  
**Validation Condition:** When the user opens a contact screen, the header and all three required tabs are rendered together.  
**Expected Result:** The contact screen shows the header plus Notes, Recordings, and Call History tabs.

* **User Scenario: SCN-037-A1**
  * **Given** the user selects a contact from the app
  * **When** the contact screen opens
  * **Then** the screen shows the header and the Notes, Recordings, and Call History tabs

#### Test Case: ATP-037-B (Tabs remain within same unified contact screen)
**Linked Requirement:** REQ-037  
**Description:** Validate that switching between the three content areas stays within the same contact screen context.  
**Validation Condition:** When the user changes from one contact tab to another, the contact header remains in place and the screen remains scoped to the selected contact.  
**Expected Result:** The user stays in one unified contact screen while switching tabs.

* **User Scenario: SCN-037-B1**
  * **Given** the user is on an open contact screen
  * **When** the user switches between Notes, Recordings, and Call History tabs
  * **Then** the app keeps the same contact screen context active

### Requirement Validation: REQ-038 (Contact header displays required summary fields)

#### Test Case: ATP-038-A (Header shows identity and counts)
**Linked Requirement:** REQ-038  
**Description:** Validate that the contact header includes avatar, contact name, primary phone number, note count, recording count, and call count.  
**Validation Condition:** When the contact screen loads, the header renders the required identity and count fields for the selected contact.  
**Expected Result:** The header shows avatar, name, primary phone number, note count, recording count, and call count.

* **User Scenario: SCN-038-A1**
  * **Given** a contact has profile data, notes, recordings, and call history
  * **When** the user opens the contact screen
  * **Then** the header shows the avatar, name, primary phone number, and the note, recording, and call counts

#### Test Case: ATP-038-B (Header shows quick actions and last-contact indicator)
**Linked Requirement:** REQ-038  
**Description:** Validate that the header also includes quick actions and the last-contact indicator.  
**Validation Condition:** When the contact screen loads, the header displays quick actions and the relative last-contact indicator for the selected contact.  
**Expected Result:** Quick actions and the last-contact indicator are visible in the header.

* **User Scenario: SCN-038-B1**
  * **Given** the selected contact has prior call activity and quick actions are enabled on the contact screen
  * **When** the contact screen header is displayed
  * **Then** the header includes quick actions and the last-contact indicator

### Requirement Validation: REQ-039 (Long-press note shows Pin, Set Reminder, Deactivate, Delete)

#### Test Case: ATP-039-A (Long-press menu contains all required note actions)
**Linked Requirement:** REQ-039  
**Description:** Validate that long-pressing a note on the contact screen exposes the required note actions.  
**Validation Condition:** When the user long-presses a note in the contact screen, the action menu includes Pin, Set Reminder, Deactivate, and Delete.  
**Expected Result:** All four required actions are shown in the note action menu.

* **User Scenario: SCN-039-A1**
  * **Given** the Notes tab is open for a contact with at least one note
  * **When** the user long-presses the note
  * **Then** the action menu shows Pin, Set Reminder, Deactivate, and Delete

#### Test Case: ATP-039-B (Actions are scoped to selected note)
**Linked Requirement:** REQ-039  
**Description:** Validate that the action set applies to the note that was long-pressed.  
**Validation Condition:** After long-pressing a specific note, any shown actions target that same note rather than a different list item.  
**Expected Result:** The action menu is scoped to the selected note.

* **User Scenario: SCN-039-B1**
  * **Given** a contact has multiple notes in the Notes tab
  * **When** the user long-presses one specific note
  * **Then** the actions shown apply to that selected note

### Requirement Validation: REQ-040 (Call quick action starts call)

#### Test Case: ATP-040-A (Call quick action initiates contact call)
**Linked Requirement:** REQ-040  
**Description:** Validate that tapping the Call quick action starts a call to the selected contact.  
**Validation Condition:** When the user taps Call from the contact screen header, the device call flow is started for that contact's primary callable number.  
**Expected Result:** The device starts a call to the selected contact.

* **User Scenario: SCN-040-A1**
  * **Given** the user is viewing a contact that has a callable primary phone number
  * **When** the user taps the Call quick action
  * **Then** the device begins a call to that contact

#### Test Case: ATP-040-B (Call action uses selected contact context)
**Linked Requirement:** REQ-040  
**Description:** Validate that the initiated call uses the contact currently open in the contact screen.  
**Validation Condition:** When the Call quick action is tapped, the dialed number belongs to the selected contact currently in view.  
**Expected Result:** The call action is bound to the selected contact and not another record.

* **User Scenario: SCN-040-B1**
  * **Given** the user has opened a specific contact screen
  * **When** the user taps the Call quick action from that screen
  * **Then** the dialed number belongs to the currently selected contact

### Requirement Validation: REQ-041 (Call from contact screen shows selected contact notes in overlay)

#### Test Case: ATP-041-A (Contact-screen call opens overlay with contact notes)
**Linked Requirement:** REQ-041  
**Description:** Validate that a call initiated from the contact screen causes the overlay to show that contact's notes.  
**Validation Condition:** When the user starts a call from the contact screen, the overlay resolves and displays the selected contact's notes for the resulting call.  
**Expected Result:** The overlay opens with the selected contact's note context.

* **User Scenario: SCN-041-A1**
  * **Given** the selected contact has active notes and the user is on that contact's screen
  * **When** the user starts a call from the contact screen
  * **Then** the overlay displays that contact's notes

#### Test Case: ATP-041-B (Overlay context matches contact used to start call)
**Linked Requirement:** REQ-041  
**Description:** Validate that the overlay note context matches the contact from which the call was launched.  
**Validation Condition:** After starting a call from a contact screen, the overlay data maps to the same selected contact rather than another matching record.  
**Expected Result:** The overlay remains aligned with the contact screen that launched the call.

* **User Scenario: SCN-041-B1**
  * **Given** the user initiates a call from a specific contact screen
  * **When** the overlay appears for that call
  * **Then** the overlay context matches the same contact that launched the call

### Requirement Validation: REQ-042 (Pro users can create custom colored tags)

#### Test Case: ATP-042-A (Pro-tier user creates custom colored tag)
**Linked Requirement:** REQ-042  
**Description:** Validate that a Pro-tier user can create a custom colored tag for a contact.  
**Validation Condition:** When a Pro-tier user enters valid tag details and saves them, a new custom colored tag is created for the contact.  
**Expected Result:** The contact receives the newly created custom colored tag.

* **User Scenario: SCN-042-A1**
  * **Given** the signed-in user has an active Pro entitlement and is viewing a contact
  * **When** the user creates a custom colored tag and saves it
  * **Then** the system adds the new colored tag to that contact

#### Test Case: ATP-042-B (Created tag is visible after save)
**Linked Requirement:** REQ-042  
**Description:** Validate that a newly created custom colored tag remains visible on the tagged contact after creation.  
**Validation Condition:** After a Pro-tier user creates a custom colored tag, the tag is rendered in the contact UI.  
**Expected Result:** The new tag is shown for the contact after save.

* **User Scenario: SCN-042-B1**
  * **Given** a Pro-tier user has just created a custom colored tag for a contact
  * **When** the contact view refreshes after save
  * **Then** the new tag is displayed on that contact

### Requirement Validation: REQ-043 (Free users can view existing tags read-only)

#### Test Case: ATP-043-A (Free-tier user sees existing tags)
**Linked Requirement:** REQ-043  
**Description:** Validate that free-tier users can view tags that already exist on contacts.  
**Validation Condition:** When a free-tier user opens a contact that already has tags, those tags are displayed in read-only form.  
**Expected Result:** Existing tags are visible to the free-tier user.

* **User Scenario: SCN-043-A1**
  * **Given** a contact already has tags and the signed-in user is on the free tier
  * **When** the user opens that contact
  * **Then** the existing tags are displayed

#### Test Case: ATP-043-B (Free-tier user cannot modify read-only tags)
**Linked Requirement:** REQ-043  
**Description:** Validate that tag visibility for free-tier users is read-only rather than editable.  
**Validation Condition:** When a free-tier user views existing tags, creation or edit controls are not offered for those tags.  
**Expected Result:** Tags remain visible but not editable for the free-tier user.

* **User Scenario: SCN-043-B1**
  * **Given** a free-tier user is viewing a contact with existing tags
  * **When** the user inspects the tag controls
  * **Then** the tags are read-only and cannot be edited from that screen

### Requirement Validation: REQ-044 (User can pin notes to top of contact note list)

#### Test Case: ATP-044-A (Pin action moves note to top)
**Linked Requirement:** REQ-044  
**Description:** Validate that pinning a note places it at the top of the contact note list.  
**Validation Condition:** When the user pins a note, that note is ordered above unpinned notes in the contact note list.  
**Expected Result:** The pinned note appears at the top of the list.

* **User Scenario: SCN-044-A1**
  * **Given** a contact has multiple notes and at least one is not pinned
  * **When** the user pins one of the notes
  * **Then** that note moves to the top of the contact note list

#### Test Case: ATP-044-B (Pinned state persists on later view)
**Linked Requirement:** REQ-044  
**Description:** Validate that the pinned ordering persists when the contact note list is revisited.  
**Validation Condition:** After a note is pinned and the user leaves and returns to the note list, the pinned note remains ordered at the top.  
**Expected Result:** The note stays pinned at the top on subsequent views.

* **User Scenario: SCN-044-B1**
  * **Given** a note was previously pinned for a contact
  * **When** the user leaves and later reopens the contact note list
  * **Then** the pinned note still appears at the top of the list

### Requirement Validation: REQ-045 (User can set reminder on any note for date and time)

#### Test Case: ATP-045-A (Reminder can be created for selected note)
**Linked Requirement:** REQ-045  
**Description:** Validate that the user can attach a reminder to a note for a chosen date and time.  
**Validation Condition:** When the user selects a note and saves a valid reminder date-time, the system creates a reminder linked to that note.  
**Expected Result:** A reminder is created for the selected note with the chosen schedule.

* **User Scenario: SCN-045-A1**
  * **Given** the user is viewing a note that can accept reminders
  * **When** the user selects a specific date and time and confirms the reminder
  * **Then** the system creates the reminder for that note

#### Test Case: ATP-045-B (Reminder remains linked to the source note)
**Linked Requirement:** REQ-045  
**Description:** Validate that a created reminder remains associated with the note from which it was created.  
**Validation Condition:** After reminder creation, the reminder record references the same source note chosen by the user.  
**Expected Result:** The reminder is linked to the intended note.

* **User Scenario: SCN-045-B1**
  * **Given** the user creates a reminder from a specific note
  * **When** the reminder is saved
  * **Then** the reminder remains linked to that note

### Requirement Validation: REQ-046 (Reminder repeat values include None, Daily, Weekly, Custom)

#### Test Case: ATP-046-A (Standard repeat values selectable)
**Linked Requirement:** REQ-046  
**Description:** Validate that the reminder creation flow offers None, Daily, and Weekly repeat values.  
**Validation Condition:** When the user opens the reminder repeat selector, the standard repeat options are available for selection.  
**Expected Result:** None, Daily, and Weekly are available in the repeat selector.

* **User Scenario: SCN-046-A1**
  * **Given** the user is creating or editing a reminder
  * **When** the user opens the repeat selector
  * **Then** the selector offers None, Daily, and Weekly options

#### Test Case: ATP-046-B (Custom repeat value selectable)
**Linked Requirement:** REQ-046  
**Description:** Validate that Custom is also provided as a supported reminder repeat value.  
**Validation Condition:** When the user opens the reminder repeat selector, the Custom repeat option is present and selectable.  
**Expected Result:** The user can choose Custom as the repeat value.

* **User Scenario: SCN-046-B1**
  * **Given** the user is in the reminder repeat selection flow
  * **When** the user views all available repeat values
  * **Then** Custom is present as a selectable option

### Requirement Validation: REQ-047 (Reminder preview shows scheduled day, date, and time)

#### Test Case: ATP-047-A (Reminder preview rendered before confirmation)
**Linked Requirement:** REQ-047  
**Description:** Validate that the app shows a reminder preview before the reminder is confirmed.  
**Validation Condition:** After the user selects a reminder date and time and before final confirmation, a preview summary is displayed.  
**Expected Result:** The preview is shown before the reminder is finalized.

* **User Scenario: SCN-047-A1**
  * **Given** the user has selected a valid reminder date and time
  * **When** the user reaches the confirmation step
  * **Then** the app shows a reminder preview before confirmation

#### Test Case: ATP-047-B (Preview includes day, date, and time)
**Linked Requirement:** REQ-047  
**Description:** Validate that the reminder preview contains the scheduled day, date, and time values.  
**Validation Condition:** When the preview is displayed, it includes the scheduled day, calendar date, and time for the reminder.  
**Expected Result:** The preview text includes day, date, and time.

* **User Scenario: SCN-047-B1**
  * **Given** the reminder preview screen is visible before confirmation
  * **When** the user reads the preview details
  * **Then** the preview shows the scheduled day, date, and time

### Requirement Validation: REQ-048 (Reminder notifications delivered when app not running)

#### Test Case: ATP-048-A (Reminder fires while app is closed)
**Linked Requirement:** REQ-048  
**Description:** Validate that a scheduled reminder notification is delivered even when the app is not running.  
**Validation Condition:** When the app process is not active at reminder time, the scheduled reminder still produces a notification.  
**Expected Result:** The reminder notification appears even though the app is not running.

* **User Scenario: SCN-048-A1**
  * **Given** a reminder has been scheduled and the app is not running
  * **When** the scheduled reminder time is reached
  * **Then** the system delivers the reminder notification

#### Test Case: ATP-048-B (Notification includes reminder context when app closed)
**Linked Requirement:** REQ-048  
**Description:** Validate that the delivered notification still carries the reminder's contact or note context when the app is closed.  
**Validation Condition:** When the reminder notification fires while the app is closed, the notification content reflects the reminder that was scheduled.  
**Expected Result:** The notification identifies the reminder context correctly.

* **User Scenario: SCN-048-B1**
  * **Given** the app is closed and a reminder was scheduled for a specific note
  * **When** the notification fires at the scheduled time
  * **Then** the notification content reflects that reminder's context

### Requirement Validation: REQ-049 (Reminder snooze uses configurable duration defaulting to 10 minutes)

#### Test Case: ATP-049-A (Default snooze duration is 10 minutes)
**Linked Requirement:** REQ-049  
**Description:** Validate that reminder snooze defaults to 10 minutes when the user has not customized the value.  
**Validation Condition:** When a reminder notification is snoozed with default settings, the reminder is rescheduled for 10 minutes later.  
**Expected Result:** The snoozed reminder re-fires after 10 minutes by default.

* **User Scenario: SCN-049-A1**
  * **Given** the user has not changed the snooze-duration setting from its default value
  * **When** the user taps snooze on a reminder notification
  * **Then** the reminder is rescheduled for 10 minutes later

#### Test Case: ATP-049-B (Configured snooze duration is respected)
**Linked Requirement:** REQ-049  
**Description:** Validate that a user-configured snooze duration overrides the default.  
**Validation Condition:** When the user has changed the snooze duration setting, snoozing a reminder uses the configured value instead of 10 minutes.  
**Expected Result:** The reminder re-fires after the configured snooze interval.

* **User Scenario: SCN-049-B1**
  * **Given** the user configured the snooze duration to 15 minutes
  * **When** the user taps snooze on a reminder notification
  * **Then** the reminder is rescheduled for 15 minutes later

### Requirement Validation: REQ-050 (Pending reminders re-registered after reboot)

#### Test Case: ATP-050-A (Pending reminders restored on reboot)
**Linked Requirement:** REQ-050  
**Description:** Validate that pending reminders are re-registered after the device finishes rebooting.  
**Validation Condition:** When the device restarts while pending reminders exist, reminder registration is restored for future scheduled deliveries.  
**Expected Result:** Pending reminders remain scheduled after reboot.

* **User Scenario: SCN-050-A1**
  * **Given** one or more reminders are pending on the device
  * **When** the device reboots and startup completes
  * **Then** the system re-registers those pending reminders

#### Test Case: ATP-050-B (Re-registered reminder still fires at scheduled time)
**Linked Requirement:** REQ-050  
**Description:** Validate that a reboot-restored reminder still triggers at its scheduled time.  
**Validation Condition:** After the device reboots and reminders are re-registered, the pending reminder still fires according to schedule.  
**Expected Result:** The reminder notification is delivered after reboot at the expected scheduled time.

* **User Scenario: SCN-050-B1**
  * **Given** a pending reminder was re-registered after device reboot
  * **When** the reminder's scheduled time arrives
  * **Then** the notification is delivered as scheduled

### Requirement Validation: REQ-051 (Paywall appears before 6th active reminder on free tier)

#### Test Case: ATP-051-A (Free-tier reminder limit blocks 6th reminder)
**Linked Requirement:** REQ-051  
**Description:** Validate that a free-tier user is shown a paywall before a 6th active reminder is created.  
**Validation Condition:** When a free-tier user already has 5 active reminders and attempts to create another, the paywall appears before creation completes.  
**Expected Result:** The paywall is shown and the 6th active reminder is not created.

* **User Scenario: SCN-051-A1**
  * **Given** a free-tier user already has 5 active reminders
  * **When** the user attempts to create a 6th reminder
  * **Then** the system presents a paywall before creating the reminder

#### Test Case: ATP-051-B (Existing reminders remain available at limit)
**Linked Requirement:** REQ-051  
**Description:** Validate that hitting the reminder creation limit does not affect reminders that already exist.  
**Validation Condition:** After the paywall blocks creation of a 6th reminder, the 5 existing reminders remain visible and active.  
**Expected Result:** Existing reminders remain accessible after the limit is enforced.

* **User Scenario: SCN-051-B1**
  * **Given** a free-tier user was blocked from creating a 6th reminder
  * **When** the user returns to the reminder list
  * **Then** the previously existing reminders remain available

### Requirement Validation: REQ-052 (Call log combines device call history with note indicators)

#### Test Case: ATP-052-A (Call log loads device call history entries)
**Linked Requirement:** REQ-052  
**Description:** Validate that the call log shows entries sourced from device call history.  
**Validation Condition:** When the call-log screen loads with call-log access available, device history entries are displayed in the app.  
**Expected Result:** The call log shows device call history entries.

* **User Scenario: SCN-052-A1**
  * **Given** the device contains call history entries and the app has access to them
  * **When** the user opens the call log screen
  * **Then** the app displays those call history entries

#### Test Case: ATP-052-B (Call log includes note indicator context)
**Linked Requirement:** REQ-052  
**Description:** Validate that the call log augments call history entries with note-indicator context from InterActNote data.  
**Validation Condition:** For call-log entries linked to contacts with notes, the entry includes the related note-indicator state.  
**Expected Result:** The call log combines device history with note-indicator information.

* **User Scenario: SCN-052-B1**
  * **Given** at least one call-log entry belongs to a contact that has notes in InterActNote
  * **When** the user views the call log
  * **Then** the corresponding entry includes the note-indicator context

### Requirement Validation: REQ-053 (Call-log filtering by required fields)

#### Test Case: ATP-053-A (Filter controls available for all required fields)
**Linked Requirement:** REQ-053  
**Description:** Validate that the call log offers filtering by name, number, date range, call type, duration, and has-notes state.  
**Validation Condition:** When the user opens call-log filtering controls, each required filter field is available.  
**Expected Result:** The filter UI includes name, number, date range, call type, duration, and has-notes controls.

* **User Scenario: SCN-053-A1**
  * **Given** the user is on the call log screen
  * **When** the user opens the filter controls
  * **Then** the UI offers filters for name, number, date range, call type, duration, and has-notes state

#### Test Case: ATP-053-B (Applied filter narrows result set correctly)
**Linked Requirement:** REQ-053  
**Description:** Validate that applying one of the supported filters narrows the result set to matching entries.  
**Validation Condition:** When the user applies a supported call-log filter, only entries matching the selected criteria remain in the result list.  
**Expected Result:** The filtered result set matches the applied criteria.

* **User Scenario: SCN-053-B1**
  * **Given** the call log contains entries with different call types
  * **When** the user applies the Missed call type filter
  * **Then** only missed-call entries remain in the result set

### Requirement Validation: REQ-054 (Call-log pagination returns 20 results per page)

#### Test Case: ATP-054-A (First page returns 20 entries)
**Linked Requirement:** REQ-054  
**Description:** Validate that the call log returns 20 results on a populated page.  
**Validation Condition:** When at least 20 call-log entries exist, opening the first page displays 20 results.  
**Expected Result:** The first page contains 20 call-log entries.

* **User Scenario: SCN-054-A1**
  * **Given** the call log has more than 20 stored entries
  * **When** the user opens the first page of the call log
  * **Then** exactly 20 results are displayed on that page

#### Test Case: ATP-054-B (Later page also uses 20-entry page size)
**Linked Requirement:** REQ-054  
**Description:** Validate that the configured page size remains 20 for later full pages as well.  
**Validation Condition:** When the user advances to another full page of results, that page also contains 20 entries.  
**Expected Result:** Each full page contains 20 entries.

* **User Scenario: SCN-054-B1**
  * **Given** the call log has enough entries to populate multiple full pages
  * **When** the user navigates to the second page
  * **Then** that page also displays 20 results

### Requirement Validation: REQ-055 (Call-log entry shows note badge when contact has notes)

#### Test Case: ATP-055-A (Contact with notes shows badge)
**Linked Requirement:** REQ-055  
**Description:** Validate that a call-log entry displays a note badge when the related contact has notes.  
**Validation Condition:** When a call-log entry is associated with a contact that has notes, the entry displays a note badge.  
**Expected Result:** The note badge appears on the associated call-log entry.

* **User Scenario: SCN-055-A1**
  * **Given** a call-log entry belongs to a contact that has notes
  * **When** the user views that entry in the call log
  * **Then** a note badge appears on the entry

#### Test Case: ATP-055-B (Contact without notes does not show badge)
**Linked Requirement:** REQ-055  
**Description:** Validate that the note badge is omitted when the related contact has no notes.  
**Validation Condition:** When a call-log entry is associated with a contact that has no notes, the note badge is not displayed.  
**Expected Result:** No note badge is shown on entries for contacts without notes.

* **User Scenario: SCN-055-B1**
  * **Given** a call-log entry belongs to a contact that has no notes
  * **When** the user views that entry in the call log
  * **Then** the entry does not show a note badge

### Requirement Validation: REQ-056 (Offline call log uses locally cached entries)

#### Test Case: ATP-056-A (Offline call log displays cached entries)
**Linked Requirement:** REQ-056  
**Description:** Validate that locally cached call-log entries are displayed when network connectivity is unavailable.  
**Validation Condition:** When the device is offline and cached call-log entries exist locally, opening the call log displays those cached entries.  
**Expected Result:** Cached call-log entries are available offline.

* **User Scenario: SCN-056-A1**
  * **Given** call-log entries have already been cached locally and the device is offline
  * **When** the user opens the call log
  * **Then** the app displays the cached entries

#### Test Case: ATP-056-B (Offline cache display avoids connectivity error)
**Linked Requirement:** REQ-056  
**Description:** Validate that the cached offline call-log path does not fail when the network is unavailable.  
**Validation Condition:** During offline call-log access, the app serves cached entries instead of blocking on network connectivity.  
**Expected Result:** The user can view cached call-log data offline without a network dependency.

* **User Scenario: SCN-056-B1**
  * **Given** the network is unavailable and cached call-log data exists locally
  * **When** the user opens the call log screen
  * **Then** the app shows the local cache instead of requiring a network response

### Requirement Validation: REQ-057 (Recording capability detection)

#### Test Case: ATP-057-A (System identifies native or speakerphone capability)
**Linked Requirement:** REQ-057  
**Description:** Validate that the system can classify a device as supporting native recording or speakerphone recording where applicable.  
**Validation Condition:** On supported devices, the recording capability check reports the correct available capability mode.  
**Expected Result:** The device is correctly classified as native or speakerphone capable when appropriate.

* **User Scenario: SCN-057-A1**
  * **Given** the app is running on a device with recording support
  * **When** the system evaluates recording capability
  * **Then** it reports the correct supported mode for that device

#### Test Case: ATP-057-B (System identifies no-recording devices)
**Linked Requirement:** REQ-057  
**Description:** Validate that devices without call-recording support are classified as unsupported.  
**Validation Condition:** On unsupported devices, the capability check returns no recording capability.  
**Expected Result:** Unsupported devices are classified as having no call-recording capability.

* **User Scenario: SCN-057-B1**
  * **Given** the app is running on a device without supported call-recording capability
  * **When** the system evaluates recording capability
  * **Then** it reports that call recording is unsupported on that device

### Requirement Validation: REQ-058 (User can start recording from overlay on supported devices)

#### Test Case: ATP-058-A (Overlay starts recording on supported device)
**Linked Requirement:** REQ-058  
**Description:** Validate that the user can start call recording from the overlay on a supported device.  
**Validation Condition:** During an active call on a recording-capable device, invoking the overlay recording control starts recording.  
**Expected Result:** Recording begins from the overlay on the supported device.

* **User Scenario: SCN-058-A1**
  * **Given** the device supports call recording and an active call overlay is visible
  * **When** the user taps the recording control in the overlay
  * **Then** the system starts call recording

#### Test Case: ATP-058-B (Recording control remains unavailable on unsupported device)
**Linked Requirement:** REQ-058  
**Description:** Validate that recording cannot be started from the overlay on unsupported devices.  
**Validation Condition:** When the device is not recording-capable, the overlay does not start a recording session from the recording control.  
**Expected Result:** Recording does not start from the overlay on unsupported devices.

* **User Scenario: SCN-058-B1**
  * **Given** the overlay is visible during a call on a device that is not recording-capable
  * **When** the user attempts to use recording from the overlay
  * **Then** the system does not start recording

### Requirement Validation: REQ-059 (Recording indicator and live duration while active)

#### Test Case: ATP-059-A (Recording indicator shown while recording active)
**Linked Requirement:** REQ-059  
**Description:** Validate that the UI shows a red recording indicator during active recording.  
**Validation Condition:** Once call recording starts, the recording indicator remains visible while recording is active.  
**Expected Result:** A red recording indicator is visible during the recording session.

* **User Scenario: SCN-059-A1**
  * **Given** call recording has started during an active call
  * **When** the user views the overlay recording state
  * **Then** a red recording indicator is visible

#### Test Case: ATP-059-B (Live duration counter increments while recording active)
**Linked Requirement:** REQ-059  
**Description:** Validate that the UI presents a live duration counter while recording is in progress.  
**Validation Condition:** During an active recording session, the displayed recording duration increases over time.  
**Expected Result:** The live duration counter is shown and updates while recording continues.

* **User Scenario: SCN-059-B1**
  * **Given** recording is actively running during a call
  * **When** time passes while the recording remains active
  * **Then** the displayed duration counter increases accordingly

### Requirement Validation: REQ-060 (Speakerphone enabled before recording on speakerphone-only devices)

#### Test Case: ATP-060-A (Speakerphone turns on before recording starts)
**Linked Requirement:** REQ-060  
**Description:** Validate that the system enables speakerphone before starting recording on speakerphone-only devices.  
**Validation Condition:** On a speakerphone-only recording device, starting recording first enables speakerphone and then begins recording.  
**Expected Result:** Speakerphone is enabled before recording begins.

* **User Scenario: SCN-060-A1**
  * **Given** the device supports only speakerphone-based recording and a call is active
  * **When** the user starts recording from the overlay
  * **Then** the system enables speakerphone before beginning the recording session

#### Test Case: ATP-060-B (Recording does not begin before required speakerphone state)
**Linked Requirement:** REQ-060  
**Description:** Validate that recording start is ordered after the speakerphone prerequisite on speakerphone-only devices.  
**Validation Condition:** During the start sequence on a speakerphone-only device, recording is not marked active until speakerphone state is enabled.  
**Expected Result:** Recording activation follows successful speakerphone enablement.

* **User Scenario: SCN-060-B1**
  * **Given** a speakerphone-only recording device is in an active call
  * **When** the recording start flow executes
  * **Then** the recording session is not marked active until speakerphone has been enabled

### Requirement Validation: REQ-061 (Unsupported devices show explanation and disabled recording actions)

#### Test Case: ATP-061-A (Unsupported device shows explanation)
**Linked Requirement:** REQ-061  
**Description:** Validate that unsupported devices display an explanation about unavailable recording capability.  
**Validation Condition:** When recording is not supported on the current device, the user is shown an explanation instead of an active recording workflow.  
**Expected Result:** The UI displays an explanation that recording is unavailable on the device.

* **User Scenario: SCN-061-A1**
  * **Given** the device has no call-recording capability
  * **When** the user opens the recording feature
  * **Then** the app shows an explanation that recording is unavailable

#### Test Case: ATP-061-B (Unsupported device disables recording actions)
**Linked Requirement:** REQ-061  
**Description:** Validate that recording actions are disabled when the device does not support recording.  
**Validation Condition:** On unsupported devices, controls that would start recording are disabled or unavailable.  
**Expected Result:** The user cannot start recording on unsupported devices.

* **User Scenario: SCN-061-B1**
  * **Given** the device does not support call recording
  * **When** the user views recording controls
  * **Then** the start-recording action is disabled or unavailable

### Requirement Validation: REQ-062 (Recordings saved locally)

#### Test Case: ATP-062-A (Recording file stored locally after capture)
**Linked Requirement:** REQ-062  
**Description:** Validate that completed recordings are saved to local storage.  
**Validation Condition:** After a recording session finishes successfully, a local recording artifact is stored on the device.  
**Expected Result:** The recording is saved locally.

* **User Scenario: SCN-062-A1**
  * **Given** a recording session completed successfully during a call
  * **When** the app finalizes the recording
  * **Then** the recording file is saved to local storage

#### Test Case: ATP-062-B (Local save remains available before cloud sync)
**Linked Requirement:** REQ-062  
**Description:** Validate that local save exists independently of later cloud upload.  
**Validation Condition:** Immediately after recording completion and before any upload outcome, the local recording remains present on device storage.  
**Expected Result:** The recording is available locally even before cloud sync completes.

* **User Scenario: SCN-062-B1**
  * **Given** a recording has just ended and cloud upload has not yet completed
  * **When** the app checks the recording storage state
  * **Then** the local recording file is already present on the device

### Requirement Validation: REQ-063 (Recordings uploaded to cloud storage)

#### Test Case: ATP-063-A (Completed recording uploads to cloud)
**Linked Requirement:** REQ-063  
**Description:** Validate that a completed recording is uploaded to cloud storage.  
**Validation Condition:** When network conditions allow and upload processing runs, a completed recording is transferred to configured cloud storage.  
**Expected Result:** The recording is uploaded to cloud storage successfully.

* **User Scenario: SCN-063-A1**
  * **Given** a call recording has been saved locally and network connectivity is available
  * **When** the recording upload process runs
  * **Then** the recording is uploaded to cloud storage

#### Test Case: ATP-063-B (Cloud upload does not replace local recording)
**Linked Requirement:** REQ-063  
**Description:** Validate that cloud upload supplements local recording storage rather than replacing it.  
**Validation Condition:** After upload completion, the recording still exists locally and also has a cloud-backed copy.  
**Expected Result:** The recording is available both locally and in cloud storage.

* **User Scenario: SCN-063-B1**
  * **Given** a recording upload completed successfully
  * **When** the app checks both storage states for that recording
  * **Then** the recording remains local and also exists in cloud storage

### Requirement Validation: REQ-064 (Playback speeds from 0.75× to 2.0×)

#### Test Case: ATP-064-A (Minimum playback speed available)
**Linked Requirement:** REQ-064  
**Description:** Validate that recording playback supports the minimum speed value of 0.75×.  
**Validation Condition:** When the user opens playback speed controls, 0.75× is available and can be applied.  
**Expected Result:** Recording playback can run at 0.75× speed.

* **User Scenario: SCN-064-A1**
  * **Given** a recording is available for playback
  * **When** the user selects the lowest supported playback speed
  * **Then** playback runs at 0.75×

#### Test Case: ATP-064-B (Maximum playback speed available)
**Linked Requirement:** REQ-064  
**Description:** Validate that recording playback supports the maximum speed value of 2.0×.  
**Validation Condition:** When the user opens playback speed controls, 2.0× is available and can be applied.  
**Expected Result:** Recording playback can run at 2.0× speed.

* **User Scenario: SCN-064-B1**
  * **Given** a recording is available for playback
  * **When** the user selects the highest supported playback speed
  * **Then** playback runs at 2.0×

### Requirement Validation: REQ-065 (Playback scrub timeline)

#### Test Case: ATP-065-A (Playback UI shows scrub timeline)
**Linked Requirement:** REQ-065  
**Description:** Validate that the playback interface includes a scrub timeline.  
**Validation Condition:** When the user opens a recording for playback, a timeline control is shown for position navigation.  
**Expected Result:** The playback screen includes a scrub timeline.

* **User Scenario: SCN-065-A1**
  * **Given** a recording is open in the playback screen
  * **When** the playback controls are displayed
  * **Then** a scrub timeline is visible

#### Test Case: ATP-065-B (User can seek by scrubbing timeline)
**Linked Requirement:** REQ-065  
**Description:** Validate that the playback timeline can be used to seek within the recording.  
**Validation Condition:** When the user moves the scrub control to a new position, playback position changes to the selected point.  
**Expected Result:** The recording seeks to the scrubbed position.

* **User Scenario: SCN-065-B1**
  * **Given** a recording is playing or paused in the playback screen
  * **When** the user drags the scrub timeline to a later point
  * **Then** playback position moves to the selected point

### Requirement Validation: REQ-066 (Storage warning at configured threshold, default 80%)

#### Test Case: ATP-066-A (Default storage warning appears at 80 percent)
**Linked Requirement:** REQ-066  
**Description:** Validate that the storage warning appears when storage reaches the default threshold of 80 percent.  
**Validation Condition:** With the threshold left at its default value, reaching 80 percent storage usage causes the warning to be shown.  
**Expected Result:** The app displays a storage warning at 80 percent usage by default.

* **User Scenario: SCN-066-A1**
  * **Given** the user has not changed the storage warning threshold from its default value
  * **When** storage usage reaches 80 percent
  * **Then** the app displays a storage warning

#### Test Case: ATP-066-B (Configured threshold overrides default)
**Linked Requirement:** REQ-066  
**Description:** Validate that a custom warning threshold is applied instead of the default.  
**Validation Condition:** After the user changes the storage warning threshold, the warning appears at the configured value rather than 80 percent.  
**Expected Result:** The app shows the storage warning at the user's configured threshold.

* **User Scenario: SCN-066-B1**
  * **Given** the user changed the storage warning threshold to 70 percent
  * **When** storage usage reaches 70 percent
  * **Then** the app displays the storage warning at that configured threshold

### Requirement Validation: REQ-067 (Paywall appears before 4th recording on free tier)

#### Test Case: ATP-067-A (Free-tier recording limit blocks 4th recording)
**Linked Requirement:** REQ-067  
**Description:** Validate that a free-tier user is shown a paywall before a 4th recording is created.  
**Validation Condition:** When a free-tier user already has 3 recordings and attempts to create another, the paywall is shown before recording creation completes.  
**Expected Result:** The paywall appears and the 4th recording is not created.

* **User Scenario: SCN-067-A1**
  * **Given** a free-tier user already has 3 recordings
  * **When** the user attempts to create a 4th recording
  * **Then** the system shows a paywall before creating the recording

#### Test Case: ATP-067-B (Existing recordings remain accessible at limit)
**Linked Requirement:** REQ-067  
**Description:** Validate that hitting the recording limit does not affect access to recordings already saved.  
**Validation Condition:** After the paywall blocks creation of a 4th recording, the 3 existing recordings remain available to the user.  
**Expected Result:** Existing recordings stay accessible after limit enforcement.

* **User Scenario: SCN-067-B1**
  * **Given** a free-tier user was blocked from creating a 4th recording
  * **When** the user opens the existing recordings list
  * **Then** the previously saved recordings remain accessible

### Requirement Validation: REQ-068 (Settings available for required configuration list)

#### Test Case: ATP-068-A (Settings screen includes required options)
**Linked Requirement:** REQ-068  
**Description:** Validate that the settings screen exposes the required list of configurable options.  
**Validation Condition:** When the user opens settings, the screen includes controls for theme, popup position, popup size, grace period duration, deactivated-note visibility, auto-popup trigger, snooze duration, recording quality, storage warning threshold, sync frequency, contact sort order, language, DND behavior, app lock, and auto-lock timeout.  
**Expected Result:** All required settings are available in the settings area.

* **User Scenario: SCN-068-A1**
  * **Given** the user opens the app settings screen
  * **When** the settings options are displayed
  * **Then** all required configuration options are available

#### Test Case: ATP-068-B (Each required setting can be individually reached)
**Linked Requirement:** REQ-068  
**Description:** Validate that the user can individually access each required setting without hidden dependencies.  
**Validation Condition:** From the settings area, each required option can be reached and adjusted through its own control or sub-screen.  
**Expected Result:** Every required configuration area is individually accessible.

* **User Scenario: SCN-068-B1**
  * **Given** the user is on the settings screen
  * **When** the user navigates through the available settings controls
  * **Then** each required setting can be individually accessed

### Requirement Validation: REQ-069 (Settings persist across app restarts)

#### Test Case: ATP-069-A (Changed setting persists after restart)
**Linked Requirement:** REQ-069  
**Description:** Validate that a modified setting value is retained across app restarts.  
**Validation Condition:** After the user changes a setting and restarts the app, the selected value remains stored and applied.  
**Expected Result:** The updated setting value persists after restart.

* **User Scenario: SCN-069-A1**
  * **Given** the user changed a setting value in the app
  * **When** the app is closed and restarted
  * **Then** the previously selected setting value is still present

#### Test Case: ATP-069-B (Multiple settings persist together)
**Linked Requirement:** REQ-069  
**Description:** Validate that persistence applies to more than one setting at the same time.  
**Validation Condition:** After the user changes multiple settings before restart, those values remain stored together when the app reopens.  
**Expected Result:** Multiple changed settings persist across restart.

* **User Scenario: SCN-069-B1**
  * **Given** the user changed both theme and grace period settings
  * **When** the app restarts
  * **Then** both changed values remain persisted

### Requirement Validation: REQ-070 (Configured grace period used after call ends)

#### Test Case: ATP-070-A (Custom grace duration applied after call end)
**Linked Requirement:** REQ-070  
**Description:** Validate that the overlay uses the configured grace period duration after a call ends.  
**Validation Condition:** When the grace period setting is changed and a call ends, overlay dismissal uses the configured duration value.  
**Expected Result:** The overlay remains visible for the configured post-call grace duration.

* **User Scenario: SCN-070-A1**
  * **Given** the user configured a custom grace period duration
  * **When** a call ends while the overlay is visible
  * **Then** the overlay stays visible for that configured duration

#### Test Case: ATP-070-B (Later grace period change updates future dismissals)
**Linked Requirement:** REQ-070  
**Description:** Validate that future post-call dismissals use the most recently configured grace value.  
**Validation Condition:** After the user updates the grace setting again, the next call-end overlay uses the new configured duration.  
**Expected Result:** Post-call overlay timing reflects the latest configured grace setting.

* **User Scenario: SCN-070-B1**
  * **Given** the user changed the grace period setting to a new value before the next call
  * **When** the next call ends
  * **Then** the overlay uses the newly configured grace duration

### Requirement Validation: REQ-071 (Biometric authentication required for main app when app lock enabled)

#### Test Case: ATP-071-A (Main app prompts for biometric when lock enabled)
**Linked Requirement:** REQ-071  
**Description:** Validate that enabling app lock requires biometric authentication before opening the main app UI.  
**Validation Condition:** When app lock is enabled and the user attempts to open the main app, the biometric prompt is shown before main content access.  
**Expected Result:** Biometric authentication is required before the main app UI opens.

* **User Scenario: SCN-071-A1**
  * **Given** app lock is enabled for the signed-in user
  * **When** the user opens the main application UI
  * **Then** the app requires biometric authentication before granting access

#### Test Case: ATP-071-B (Unlocked app grants access after successful biometric)
**Linked Requirement:** REQ-071  
**Description:** Validate that successful biometric authentication unlocks the protected main app UI.  
**Validation Condition:** When the biometric prompt succeeds while app lock is enabled, the main app UI becomes accessible.  
**Expected Result:** The main app opens after successful biometric authentication.

* **User Scenario: SCN-071-B1**
  * **Given** app lock is enabled and the biometric prompt has been shown
  * **When** the user passes biometric authentication
  * **Then** the main app UI opens successfully

### Requirement Validation: REQ-072 (Call overlay accessible while app lock enabled)

#### Test Case: ATP-072-A (Overlay remains available with app lock enabled)
**Linked Requirement:** REQ-072  
**Description:** Validate that the active call overlay remains accessible even when main-app lock is enabled.  
**Validation Condition:** When app lock is enabled and a qualifying call occurs, the call overlay is still displayed and usable.  
**Expected Result:** The overlay remains accessible despite the main-app lock setting.

* **User Scenario: SCN-072-A1**
  * **Given** app lock is enabled and overlay permissions are already granted
  * **When** a matched call occurs
  * **Then** the call overlay is still displayed and usable

#### Test Case: ATP-072-B (Overlay use does not require prior app unlock)
**Linked Requirement:** REQ-072  
**Description:** Validate that the user can access the overlay during a call without first unlocking the main app UI.  
**Validation Condition:** During a call while app lock is active, the overlay remains operable even if the main app has not been unlocked in the current session.  
**Expected Result:** Overlay access is exempt from main-app unlock requirements.

* **User Scenario: SCN-072-B1**
  * **Given** the main app has not been unlocked in the current session and app lock is enabled
  * **When** a qualifying call triggers the overlay
  * **Then** the user can interact with the overlay without first unlocking the main app

### Requirement Validation: REQ-073 (Overlay shown during DND when override enabled)

#### Test Case: ATP-073-A (DND override allows overlay display)
**Linked Requirement:** REQ-073  
**Description:** Validate that enabling the DND override causes the overlay to appear during Do Not Disturb.  
**Validation Condition:** When Do Not Disturb is active and the user has enabled the DND override setting, a matched call produces the overlay.  
**Expected Result:** The overlay appears during Do Not Disturb when override is enabled.

* **User Scenario: SCN-073-A1**
  * **Given** Do Not Disturb is active and the user enabled the DND override setting
  * **When** a matched call is detected
  * **Then** the system displays the overlay

#### Test Case: ATP-073-B (Override decision uses current setting at call time)
**Linked Requirement:** REQ-073  
**Description:** Validate that overlay allowance during Do Not Disturb follows the current override value at the moment of call detection.  
**Validation Condition:** If the user enables the DND override before the next matched call arrives, the overlay is allowed for that call during DND.  
**Expected Result:** The overlay behavior reflects the active override setting at call time.

* **User Scenario: SCN-073-B1**
  * **Given** Do Not Disturb is active and the user enabled the override before the next call begins
  * **When** the next matched call is detected
  * **Then** the overlay appears according to the enabled override setting

### Requirement Validation: REQ-074 (Manual sync stores new notes locally until user initiates sync)

#### Test Case: ATP-074-A (Manual sync mode keeps new note local initially)
**Linked Requirement:** REQ-074  
**Description:** Validate that new notes remain local-only when sync frequency is set to Manual.  
**Validation Condition:** When sync frequency is Manual and the user creates a new note, the note is stored locally without immediate cloud synchronization.  
**Expected Result:** The new note is stored locally and not synced automatically.

* **User Scenario: SCN-074-A1**
  * **Given** the user set sync frequency to Manual
  * **When** the user creates a new note
  * **Then** the note is stored locally without automatic cloud sync

#### Test Case: ATP-074-B (Manual sync uploads only after user action)
**Linked Requirement:** REQ-074  
**Description:** Validate that cloud synchronization occurs only after the user explicitly initiates sync in Manual mode.  
**Validation Condition:** After a note is created in Manual mode, cloud sync is deferred until the user triggers a manual sync action.  
**Expected Result:** The note remains unsynced until the user initiates synchronization.

* **User Scenario: SCN-074-B1**
  * **Given** a newly created note exists locally while sync frequency is set to Manual
  * **When** the user has not yet initiated sync
  * **Then** the note remains local-only until manual sync is triggered

### Requirement Validation: REQ-075 (Unknown-number calls show Add Contact and Add Note prompt)

#### Test Case: ATP-075-A (Unknown call shows Add Contact prompt)
**Linked Requirement:** REQ-075  
**Description:** Validate that calls from numbers not matched to known contacts display an Add Contact prompt.  
**Validation Condition:** When an incoming or outgoing call uses an unknown number, the call UI presents an Add Contact prompt.  
**Expected Result:** The unknown-number flow displays an Add Contact prompt.

* **User Scenario: SCN-075-A1**
  * **Given** the caller number does not match any known contact
  * **When** the call context UI is shown for that number
  * **Then** the interface presents an Add Contact prompt

#### Test Case: ATP-075-B (Unknown call shows Add Note prompt)
**Linked Requirement:** REQ-075  
**Description:** Validate that unknown-number calls also offer note creation directly from the call context.  
**Validation Condition:** When an unknown number triggers the call context UI, an Add Note prompt is available alongside unknown-caller handling.  
**Expected Result:** The unknown-number flow includes an Add Note prompt.

* **User Scenario: SCN-075-B1**
  * **Given** the caller number is unknown to the app
  * **When** the call context UI is displayed
  * **Then** the interface also presents an Add Note prompt

### Requirement Validation: REQ-076 (Conference or simultaneous calls show first caller notes)

#### Test Case: ATP-076-A (First caller notes shown during simultaneous call state)
**Linked Requirement:** REQ-076  
**Description:** Validate that when multiple callers are present, the overlay initially shows notes for the first caller.  
**Validation Condition:** In a conference or simultaneous-call scenario, the overlay defaults to the first caller context until switched.  
**Expected Result:** The overlay initially shows notes for the first caller.

* **User Scenario: SCN-076-A1**
  * **Given** two callers are present in a simultaneous or conference-call scenario
  * **When** the overlay first resolves call context
  * **Then** it shows notes for the first caller

#### Test Case: ATP-076-B (Call-waiting arrival does not automatically replace first caller context)
**Linked Requirement:** REQ-076  
**Description:** Validate that the overlay keeps the first caller context until the user or active-call state changes it.  
**Validation Condition:** When another caller appears while the first caller context is active, the overlay initially remains on the first caller notes.  
**Expected Result:** The first caller remains the initial note context during multi-caller conditions.

* **User Scenario: SCN-076-B1**
  * **Given** the overlay is currently showing notes for the first caller in a multi-caller situation
  * **When** another caller is added before the user switches context
  * **Then** the overlay initially continues showing the first caller notes

### Requirement Validation: REQ-077 (Switch control changes active caller context)

#### Test Case: ATP-077-A (Switch control available in multi-caller state)
**Linked Requirement:** REQ-077  
**Description:** Validate that the overlay offers a Switch control when multiple callers are present or call waiting changes active caller state.  
**Validation Condition:** In a multi-caller context, the overlay exposes a Switch control to change caller context.  
**Expected Result:** The Switch control is visible when multiple caller contexts exist.

* **User Scenario: SCN-077-A1**
  * **Given** multiple caller contexts are present in the overlay
  * **When** the user views the multi-caller overlay state
  * **Then** the overlay shows a Switch control

#### Test Case: ATP-077-B (Switch control changes displayed caller notes)
**Linked Requirement:** REQ-077  
**Description:** Validate that using the Switch control changes the active caller note context.  
**Validation Condition:** When the user selects the Switch control and chooses another caller, the overlay updates to that caller's context.  
**Expected Result:** The overlay displays notes for the newly selected caller.

* **User Scenario: SCN-077-B1**
  * **Given** the overlay is showing the first caller in a multi-caller situation
  * **When** the user uses the Switch control to select another caller
  * **Then** the overlay updates to show notes for the selected caller

### Requirement Validation: REQ-078 (User can change password)

#### Test Case: ATP-078-A (Password change initiated from account area)
**Linked Requirement:** REQ-078  
**Description:** Validate that the user can change their password from account management.  
**Validation Condition:** When an eligible signed-in user submits a valid password-change request from the account area, the account password is updated.  
**Expected Result:** The password is changed successfully.

* **User Scenario: SCN-078-A1**
  * **Given** the user is signed in and has access to password management
  * **When** the user submits a valid password change
  * **Then** the system updates the account password

#### Test Case: ATP-078-B (New password works for later authentication)
**Linked Requirement:** REQ-078  
**Description:** Validate that the updated password becomes the valid credential for later sign-in.  
**Validation Condition:** After a successful password change, a later sign-in using the new password succeeds.  
**Expected Result:** The new password is accepted for subsequent authentication.

* **User Scenario: SCN-078-B1**
  * **Given** the user successfully changed the account password
  * **When** the user later signs in with the new password
  * **Then** the system authenticates the user successfully

### Requirement Validation: REQ-079 (User can sign out)

#### Test Case: ATP-079-A (Sign-out action ends authenticated session)
**Linked Requirement:** REQ-079  
**Description:** Validate that the user can sign out of the app from account controls.  
**Validation Condition:** When the user selects sign out, the current authenticated session is terminated.  
**Expected Result:** The user is signed out of the app.

* **User Scenario: SCN-079-A1**
  * **Given** the user is currently signed in to the app
  * **When** the user chooses the sign-out action
  * **Then** the system signs the user out

#### Test Case: ATP-079-B (Signed-out user returns to unauthenticated flow)
**Linked Requirement:** REQ-079  
**Description:** Validate that signing out returns the app to an unauthenticated entry state.  
**Validation Condition:** After sign-out completes, protected signed-in screens are no longer directly accessible without re-authentication.  
**Expected Result:** The app returns to the unauthenticated flow after sign-out.

* **User Scenario: SCN-079-B1**
  * **Given** the user has just signed out
  * **When** the app resolves the post-sign-out state
  * **Then** the user is returned to an unauthenticated entry flow

### Requirement Validation: REQ-080 (PIN entry offered when biometric authentication fails)

#### Test Case: ATP-080-A (Failed biometric prompts PIN fallback)
**Linked Requirement:** REQ-080  
**Description:** Validate that a failed biometric attempt leads to PIN entry as the next authentication option.  
**Validation Condition:** When biometric authentication fails for an app-locked user, the app offers PIN entry instead of stopping the user at the failed biometric prompt.  
**Expected Result:** PIN entry is offered after biometric failure.

* **User Scenario: SCN-080-A1**
  * **Given** app lock is enabled and biometric authentication is attempted
  * **When** biometric authentication fails
  * **Then** the app offers PIN entry as a fallback

#### Test Case: ATP-080-B (Successful PIN grants access after biometric failure)
**Linked Requirement:** REQ-080  
**Description:** Validate that a valid PIN can unlock access after biometric failure.  
**Validation Condition:** After biometric authentication fails, entering the correct PIN grants access to the protected main app UI.  
**Expected Result:** The app unlocks successfully with a valid PIN after biometric failure.

* **User Scenario: SCN-080-B1**
  * **Given** biometric authentication failed and the PIN fallback screen is displayed
  * **When** the user enters the correct PIN
  * **Then** the app grants access to the protected UI

### Requirement Validation: REQ-081 (Recovery path exists when both biometric and PIN fail)

#### Test Case: ATP-081-A (Recovery option shown after repeated authentication failure)
**Linked Requirement:** REQ-081  
**Description:** Validate that a recovery path is presented when both biometric and PIN authentication fail.  
**Validation Condition:** When the user cannot authenticate successfully with either biometric or PIN, the app exposes a recovery flow rather than leaving the user blocked with no next step.  
**Expected Result:** A recovery path is available after both biometric and PIN failure.

* **User Scenario: SCN-081-A1**
  * **Given** biometric authentication failed and the user also failed PIN authentication
  * **When** the app evaluates available access options
  * **Then** the app presents a recovery path instead of ending the flow

#### Test Case: ATP-081-B (Recovery path can restore main-app access)
**Linked Requirement:** REQ-081  
**Description:** Validate that the available recovery path can eventually restore main-app access.  
**Validation Condition:** When the user follows the provided recovery path successfully, access to the main app can be re-established.  
**Expected Result:** The recovery path enables restoration of main-app access.

* **User Scenario: SCN-081-B1**
  * **Given** the user reached the recovery flow after failed biometric and PIN authentication
  * **When** the user completes the offered recovery path successfully
  * **Then** the user regains access to the main application UI

### Requirement Validation: REQ-NF-001 (Overlay note display within 1.0 second of call arrival)

#### Test Case: ATP-NF-001-A (Matched overlay appears within 1.0 second)
**Linked Requirement:** REQ-NF-001  
**Description:** Validate that matched contact notes are displayed in the overlay within 1.0 second of call arrival.  
**Validation Condition:** For a matched call under acceptance test conditions, elapsed time between call arrival and overlay note display is no greater than 1.0 second.  
**Expected Result:** Overlay note content becomes visible within 1.0 second of call arrival.

* **User Scenario: SCN-NF-001-A1**
  * **Given** a matched contact and notes are already stored locally on the device
  * **When** a call arrives for that contact
  * **Then** the overlay displays the contact notes within 1.0 second

#### Test Case: ATP-NF-001-B (Repeated matched calls stay within timing threshold)
**Linked Requirement:** REQ-NF-001  
**Description:** Validate that the overlay timing threshold is sustained across repeated matched call arrivals.  
**Validation Condition:** Across repeated matched call trials in the same acceptance environment, overlay note display remains within 1.0 second per trial.  
**Expected Result:** Repeated matched calls continue to meet the 1.0-second threshold.

* **User Scenario: SCN-NF-001-B1**
  * **Given** the same device repeatedly receives matched calls under the same test conditions
  * **When** each call arrival is measured for overlay note display time
  * **Then** every measured trial remains within the 1.0-second threshold

### Requirement Validation: REQ-NF-002 (Post-call note persisted within 5.0 seconds of hang-up)

#### Test Case: ATP-NF-002-A (Post-call note save completes within 5.0 seconds)
**Linked Requirement:** REQ-NF-002  
**Description:** Validate that a user-submitted post-call note is persisted within 5.0 seconds of call hang-up.  
**Validation Condition:** When the user submits a post-call note immediately after hang-up, note persistence completes within 5.0 seconds.  
**Expected Result:** The post-call note is saved within 5.0 seconds of hang-up.

* **User Scenario: SCN-NF-002-A1**
  * **Given** a call has just ended and the post-call note editor is available
  * **When** the user submits the post-call note
  * **Then** the system persists the note within 5.0 seconds of hang-up

#### Test Case: ATP-NF-002-B (Repeated post-call saves meet timing threshold)
**Linked Requirement:** REQ-NF-002  
**Description:** Validate that the post-call persistence timing threshold is maintained over repeated saves.  
**Validation Condition:** Across repeated post-call note submissions, note persistence completes within 5.0 seconds for each measured save.  
**Expected Result:** Repeated post-call note submissions remain within the 5.0-second threshold.

* **User Scenario: SCN-NF-002-B1**
  * **Given** multiple post-call save trials are executed under the same acceptance environment
  * **When** each post-call note submission is timed from hang-up to persistence
  * **Then** every measured save completes within 5.0 seconds

### Requirement Validation: REQ-NF-003 (Core workflows supported without network connectivity)

#### Test Case: ATP-NF-003-A (Offline core workflows execute successfully)
**Linked Requirement:** REQ-NF-003  
**Description:** Validate that overlay display, note CRUD, note search, and reminder workflows function without network connectivity.  
**Validation Condition:** With the device offline, each named core workflow can be executed using local data and services.  
**Expected Result:** Overlay, note CRUD, note search, and reminder workflows all remain functional offline.

* **User Scenario: SCN-NF-003-A1**
  * **Given** the device has no network connectivity and local data already exists
  * **When** the user exercises overlay, note CRUD, note search, and reminder workflows
  * **Then** all of those workflows complete successfully offline

#### Test Case: ATP-NF-003-B (Offline execution does not require cloud fallback to succeed)
**Linked Requirement:** REQ-NF-003  
**Description:** Validate that the targeted offline workflows do not block on cloud availability.  
**Validation Condition:** During a cloud outage or airplane-mode session, the named workflows still complete from local capability paths.  
**Expected Result:** The workflows succeed without needing cloud access.

* **User Scenario: SCN-NF-003-B1**
  * **Given** cloud services are unreachable during acceptance testing
  * **When** the user runs the core offline workflows
  * **Then** those workflows complete without requiring cloud connectivity

### Requirement Validation: REQ-NF-004 (Correct contact-note match for at least 99 percent of matched calls)

#### Test Case: ATP-NF-004-A (Matched-call accuracy reaches 99 percent threshold)
**Linked Requirement:** REQ-NF-004  
**Description:** Validate that contact-note matching reaches at least 99 percent accuracy for calls whose caller number exists in stored contacts.  
**Validation Condition:** Across a measured acceptance sample of matched calls, correct contact-note association occurs in at least 99 percent of cases.  
**Expected Result:** Matching accuracy meets or exceeds 99 percent.

* **User Scenario: SCN-NF-004-A1**
  * **Given** a measured acceptance sample of calls whose caller numbers exist in stored contacts
  * **When** the system resolves overlay note context for each call
  * **Then** at least 99 percent of those calls show the correct contact's notes

#### Test Case: ATP-NF-004-B (Normalization-driven edge cases stay within error budget)
**Linked Requirement:** REQ-NF-004  
**Description:** Validate that number-format variations still remain within the allowed matching error budget.  
**Validation Condition:** Across a representative sample containing number-format variations, total matching failures remain below the 1 percent allowance.  
**Expected Result:** The acceptance sample remains at or above 99 percent correct matching.

* **User Scenario: SCN-NF-004-B1**
  * **Given** the acceptance sample includes caller numbers represented in varying valid formats for the same contacts
  * **When** those calls are processed for note matching
  * **Then** overall matching accuracy remains at or above 99 percent

### Requirement Validation: REQ-NF-005 (Most recent autosaved draft restored after crash or OS kill with no loss beyond 3 seconds)

#### Test Case: ATP-NF-005-A (Draft restored after crash or kill)
**Linked Requirement:** REQ-NF-005  
**Description:** Validate that the most recent autosaved draft is restored after an app crash or operating-system kill.  
**Validation Condition:** After a crash or OS kill occurring after autosave has run, reopening the draft restores the latest autosaved content.  
**Expected Result:** The draft is recovered from the most recent autosave.

* **User Scenario: SCN-NF-005-A1**
  * **Given** a note draft was autosaved and the app then crashed or was killed by the operating system
  * **When** the user reopens the draft
  * **Then** the system restores the most recent autosaved content

#### Test Case: ATP-NF-005-B (Recovered draft loses no more than latest 3-second interval)
**Linked Requirement:** REQ-NF-005  
**Description:** Validate that unrecovered draft loss does not exceed the latest 3-second autosave interval.  
**Validation Condition:** After a crash or OS kill during editing, any missing unsaved content is limited to what occurred after the last 3-second autosave checkpoint.  
**Expected Result:** Data loss, if any, does not exceed the latest 3-second interval.

* **User Scenario: SCN-NF-005-B1**
  * **Given** a draft was being edited continuously with 3-second autosave enabled
  * **When** the app crashes or is killed between autosave checkpoints
  * **Then** any unrecovered content is limited to the interval since the latest autosave

### Requirement Validation: REQ-NF-006 (Free-tier thresholds enforced with zero false positives and zero false negatives)

#### Test Case: ATP-NF-006-A (Threshold enforcement blocks only real over-limit attempts)
**Linked Requirement:** REQ-NF-006  
**Description:** Validate that free-tier enforcement blocks creation only when the actual note, recording, or reminder threshold has been exceeded.  
**Validation Condition:** For notes, recordings, and reminders, limit enforcement triggers on true over-limit attempts and does not trigger below threshold.  
**Expected Result:** No false positive or false negative occurs across the free-tier thresholds.

* **User Scenario: SCN-NF-006-A1**
  * **Given** measured test accounts are prepared at, below, and above each free-tier threshold
  * **When** each account attempts to create the next resource
  * **Then** enforcement triggers only on true over-limit attempts and never on valid in-limit attempts

#### Test Case: ATP-NF-006-B (All three free-tier resource thresholds are enforced consistently)
**Linked Requirement:** REQ-NF-006  
**Description:** Validate that notes, recordings, and reminders all honor the exact configured thresholds with no misclassification.  
**Validation Condition:** Acceptance tests across all three free-tier resource types show exact threshold behavior without erroneous allowance or erroneous blocking.  
**Expected Result:** All three free-tier thresholds are enforced with zero false positives and zero false negatives.

* **User Scenario: SCN-NF-006-B1**
  * **Given** acceptance data sets exist for note, recording, and reminder threshold boundaries
  * **When** threshold-boundary creation attempts are executed for each resource type
  * **Then** every result matches the exact configured threshold behavior

### Requirement Validation: REQ-NF-007 (Reminder delivery within 5.0 seconds, including after reboot)

#### Test Case: ATP-NF-007-A (Scheduled reminder delivered within 5.0 seconds)
**Linked Requirement:** REQ-NF-007  
**Description:** Validate that a scheduled reminder notification is delivered within 5.0 seconds of the scheduled time.  
**Validation Condition:** Under acceptance test conditions, measured reminder delivery occurs no more than 5.0 seconds after the scheduled reminder time.  
**Expected Result:** Reminder delivery occurs within the 5.0-second window.

* **User Scenario: SCN-NF-007-A1**
  * **Given** a reminder is scheduled under stable test conditions
  * **When** the scheduled reminder time is reached
  * **Then** the notification is delivered within 5.0 seconds

#### Test Case: ATP-NF-007-B (Post-reboot reminder delivery also meets timing threshold)
**Linked Requirement:** REQ-NF-007  
**Description:** Validate that reminders still meet the delivery threshold after device reboot and re-registration.  
**Validation Condition:** For reminders that survive a reboot, measured delivery still occurs within 5.0 seconds of the scheduled time.  
**Expected Result:** Reboot-restored reminders also meet the 5.0-second delivery threshold.

* **User Scenario: SCN-NF-007-B1**
  * **Given** a pending reminder exists and the device is rebooted before its schedule time
  * **When** the restored reminder reaches its scheduled time after reboot
  * **Then** the notification is delivered within 5.0 seconds

### Requirement Validation: REQ-NF-008 (Onboarding completed within 180 seconds by at least 90 percent of first-time participants)

#### Test Case: ATP-NF-008-A (Participant completion time under 180 seconds)
**Linked Requirement:** REQ-NF-008  
**Description:** Validate that first-time participants can complete onboarding within 180 seconds.  
**Validation Condition:** In observed onboarding trials, participant completion time from first sign-up step to home-screen access is measured against the 180-second threshold.  
**Expected Result:** Successful participant completions can be achieved within 180 seconds.

* **User Scenario: SCN-NF-008-A1**
  * **Given** a first-time participant starts the onboarding flow from sign-up
  * **When** the participant proceeds through onboarding to home-screen access
  * **Then** the measured completion time can be under 180 seconds

#### Test Case: ATP-NF-008-B (At least 90 percent of first-time participants complete within threshold)
**Linked Requirement:** REQ-NF-008  
**Description:** Validate that at least 90 percent of first-time test participants complete onboarding within the 180-second threshold.  
**Validation Condition:** Across an acceptance test participant sample, at least 90 percent of first-time users reach the home screen in 180 seconds or less.  
**Expected Result:** The observed completion rate meets or exceeds 90 percent within the threshold.

* **User Scenario: SCN-NF-008-B1**
  * **Given** a representative sample of first-time onboarding participants is under observation
  * **When** completion times are measured from sign-up start to home-screen access
  * **Then** at least 90 percent of participants complete within 180 seconds

### Requirement Validation: REQ-NF-009 (Queued cloud sync completes within 30 seconds of connectivity restoration)

#### Test Case: ATP-NF-009-A (Queued sync completes within 30 seconds after reconnect)
**Linked Requirement:** REQ-NF-009  
**Description:** Validate that queued synchronization completes within 30 seconds of connectivity restoration on a stable connection.  
**Validation Condition:** When connectivity is restored under stable network conditions, queued sync work finishes within 30 seconds.  
**Expected Result:** Queued cloud synchronization completes within 30 seconds of reconnect.

* **User Scenario: SCN-NF-009-A1**
  * **Given** unsynced local changes are queued while the device is offline
  * **When** stable network connectivity is restored
  * **Then** queued cloud sync completes within 30 seconds

#### Test Case: ATP-NF-009-B (Repeated reconnects continue to meet timing threshold)
**Linked Requirement:** REQ-NF-009  
**Description:** Validate that the reconnect timing threshold is maintained across repeated sync recovery trials on stable connections.  
**Validation Condition:** In repeated acceptance reconnect trials with queued changes and stable connectivity, completion time remains within 30 seconds.  
**Expected Result:** Repeated sync recovery trials remain within the 30-second threshold.

* **User Scenario: SCN-NF-009-B1**
  * **Given** multiple acceptance trials each begin with queued local changes waiting for network restoration
  * **When** stable connectivity is restored during each trial
  * **Then** each queued sync run completes within 30 seconds

### Requirement Validation: REQ-NF-010 (Local storage under 200 MB for defined dataset)

#### Test Case: ATP-NF-010-A (Defined dataset stays below 200 MB)
**Linked Requirement:** REQ-NF-010  
**Description:** Validate that the defined dataset footprint remains below 200 MB in local storage.  
**Validation Condition:** With a dataset containing 500 contacts, 200 notes, and 10 recordings, measured local storage usage remains under 200 MB.  
**Expected Result:** Local storage consumption stays below 200 MB for the defined dataset.

* **User Scenario: SCN-NF-010-A1**
  * **Given** the device contains 500 contacts, 200 notes, and 10 recordings in the app dataset
  * **When** local storage footprint is measured
  * **Then** the total usage is below 200 MB

#### Test Case: ATP-NF-010-B (Storage calculation includes all defined artifact types)
**Linked Requirement:** REQ-NF-010  
**Description:** Validate that the measured footprint accounts for contacts, notes, and recordings together under the stated dataset.  
**Validation Condition:** Acceptance analysis measures aggregate local usage across all defined entity types in the dataset and confirms the total remains under threshold.  
**Expected Result:** The combined dataset remains below the 200 MB ceiling.

* **User Scenario: SCN-NF-010-B1**
  * **Given** the acceptance dataset is populated with the required numbers of contacts, notes, and recordings
  * **When** total local storage usage is measured across the complete dataset
  * **Then** the combined footprint remains below 200 MB

### Requirement Validation: REQ-CN-001 (Phone numbers stored and compared only in E.164 format)

#### Test Case: ATP-CN-001-A (Stored normalized numbers use E.164 format)
**Linked Requirement:** REQ-CN-001  
**Description:** Validate that stored normalized phone numbers use E.164 format.  
**Validation Condition:** When contact numbers are saved into normalized storage fields, the stored comparison values are in E.164 format only.  
**Expected Result:** Normalized stored numbers conform to E.164 format.

* **User Scenario: SCN-CN-001-A1**
  * **Given** a contact number is being stored for lookup and matching
  * **When** the normalized comparison value is persisted
  * **Then** that stored value is in E.164 format

#### Test Case: ATP-CN-001-B (Phone comparisons use E.164 values only)
**Linked Requirement:** REQ-CN-001  
**Description:** Validate that comparison logic uses only E.164-normalized numbers rather than raw strings.  
**Validation Condition:** During contact lookup and call matching, comparison inputs are normalized E.164 values.  
**Expected Result:** Number comparisons are performed exclusively on E.164 values.

* **User Scenario: SCN-CN-001-B1**
  * **Given** the system is matching a caller number against stored contacts
  * **When** the comparison is executed
  * **Then** the comparison uses E.164-normalized values rather than raw phone strings

### Requirement Validation: REQ-CN-002 (Free-tier limits enforced locally before network call)

#### Test Case: ATP-CN-002-A (Local limit check occurs before remote request)
**Linked Requirement:** REQ-CN-002  
**Description:** Validate that free-tier limit enforcement is evaluated locally before any network call is made.  
**Validation Condition:** When a free-tier user attempts to create a limited resource at or beyond threshold, the local limit check runs before any remote dependency is contacted.  
**Expected Result:** Local enforcement occurs before any network request.

* **User Scenario: SCN-CN-002-A1**
  * **Given** a free-tier user is at a creation threshold for a limited resource
  * **When** the user attempts to create one more resource
  * **Then** the app evaluates the limit locally before any network call is made

#### Test Case: ATP-CN-002-B (Offline limit enforcement still works)
**Linked Requirement:** REQ-CN-002  
**Description:** Validate that local pre-network limit enforcement continues to work when the device is offline.  
**Validation Condition:** With no network available, attempting an over-limit creation still triggers local enforcement.  
**Expected Result:** Free-tier limits are enforced offline without needing network access.

* **User Scenario: SCN-CN-002-B1**
  * **Given** a free-tier user is offline and already at the relevant resource limit
  * **When** the user attempts another creation
  * **Then** the app blocks the attempt through local limit enforcement

### Requirement Validation: REQ-CN-003 (Subscription status determined solely from RevenueCat)

#### Test Case: ATP-CN-003-A (Entitlement source uses RevenueCat)
**Linked Requirement:** REQ-CN-003  
**Description:** Validate that subscription state is resolved from RevenueCat as the entitlement source.  
**Validation Condition:** When the app evaluates user subscription status, the entitlement decision path is based on RevenueCat state.  
**Expected Result:** Subscription determination is sourced from RevenueCat.

* **User Scenario: SCN-CN-003-A1**
  * **Given** the app needs to determine the current user's subscription status
  * **When** entitlement evaluation runs
  * **Then** the decision is based on RevenueCat subscription state

#### Test Case: ATP-CN-003-B (Cloud backend is not used as entitlement authority)
**Linked Requirement:** REQ-CN-003  
**Description:** Validate that the cloud backend is not treated as the subscription source of truth.  
**Validation Condition:** When entitlement state is resolved, the app does not derive final subscription authority from the cloud backend.  
**Expected Result:** RevenueCat remains the sole entitlement authority.

* **User Scenario: SCN-CN-003-B1**
  * **Given** both backend profile data and RevenueCat entitlement data are available
  * **When** the app decides the subscription state to use
  * **Then** the app uses RevenueCat rather than backend data as the final authority

### Requirement Validation: REQ-CN-004 (SMS-based authentication excluded)

#### Test Case: ATP-CN-004-A (Authentication UI excludes SMS sign-in)
**Linked Requirement:** REQ-CN-004  
**Description:** Validate that the authentication experience does not offer SMS-based sign-in or sign-up.  
**Validation Condition:** When the user opens authentication options, SMS-based authentication is not available as a method.  
**Expected Result:** No SMS authentication option is presented.

* **User Scenario: SCN-CN-004-A1**
  * **Given** the user is viewing the authentication options
  * **When** the user inspects the available sign-in methods
  * **Then** no SMS-based authentication option is offered

#### Test Case: ATP-CN-004-B (Authentication requirements remain limited to supported methods)
**Linked Requirement:** REQ-CN-004  
**Description:** Validate that only supported authentication methods are used in the MVP.  
**Validation Condition:** Authentication flows are limited to the supported non-SMS methods defined for the product.  
**Expected Result:** SMS is excluded from the supported authentication set.

* **User Scenario: SCN-CN-004-B1**
  * **Given** the app is running the supported authentication flows for the MVP
  * **When** the user progresses through sign-in and sign-up options
  * **Then** all offered methods exclude SMS authentication

### Requirement Validation: REQ-CN-005 (All user-affecting errors surface as visible messages)

#### Test Case: ATP-CN-005-A (Operational error shown to user)
**Linked Requirement:** REQ-CN-005  
**Description:** Validate that a user-affecting operation failure is surfaced as a visible message.  
**Validation Condition:** When a user-facing operation fails, the UI shows a visible error message instead of failing silently.  
**Expected Result:** The user receives a visible message describing the failure.

* **User Scenario: SCN-CN-005-A1**
  * **Given** the user performs an operation that encounters an error
  * **When** the operation fails
  * **Then** the app displays a visible error message to the user

#### Test Case: ATP-CN-005-B (Silent failure path is not allowed)
**Linked Requirement:** REQ-CN-005  
**Description:** Validate that user-affecting failures do not end without visible feedback.  
**Validation Condition:** For a failing user-facing workflow, visible feedback is always produced before the flow ends.  
**Expected Result:** No user-affecting failure ends silently.

* **User Scenario: SCN-CN-005-B1**
  * **Given** a user-facing workflow encounters a failure condition
  * **When** the workflow ends in error
  * **Then** the user has been shown visible failure feedback before the flow completes

### Requirement Validation: REQ-CN-006 (Cloud failure falls back transparently to local storage)

#### Test Case: ATP-CN-006-A (Cloud operation failure preserves local save)
**Linked Requirement:** REQ-CN-006  
**Description:** Validate that local storage remains the fallback path when a cloud operation fails.  
**Validation Condition:** If a cloud write or sync operation fails, the user's data remains saved locally without loss.  
**Expected Result:** The operation falls back to local storage and preserves the user's data.

* **User Scenario: SCN-CN-006-A1**
  * **Given** a user action triggers both local persistence and a cloud operation
  * **When** the cloud operation fails
  * **Then** the data remains preserved locally through fallback behavior

#### Test Case: ATP-CN-006-B (Fallback does not block the user workflow)
**Linked Requirement:** REQ-CN-006  
**Description:** Validate that cloud failure fallback keeps the user's workflow progressing with local state.  
**Validation Condition:** When cloud sync fails during a user action, the user can continue with locally stored data rather than being blocked from the workflow.  
**Expected Result:** The workflow continues against local storage after cloud failure.

* **User Scenario: SCN-CN-006-B1**
  * **Given** a cloud-backed operation fails during an otherwise valid user workflow
  * **When** the app applies fallback behavior
  * **Then** the user can continue using the locally stored result

### Requirement Validation: REQ-CN-007 (Notification channels declared before posting)

#### Test Case: ATP-CN-007-A (Notification channel exists before first notification post)
**Linked Requirement:** REQ-CN-007  
**Description:** Validate that required notification channels are declared before any notification is posted.  
**Validation Condition:** Before the app posts a notification on a given channel, that channel has already been declared.  
**Expected Result:** Notifications are posted only after their channels exist.

* **User Scenario: SCN-CN-007-A1**
  * **Given** the app is about to post a notification on a configured channel
  * **When** the posting path runs
  * **Then** the channel has already been declared before the notification is posted

#### Test Case: ATP-CN-007-B (All used channels are predeclared)
**Linked Requirement:** REQ-CN-007  
**Description:** Validate that every notification channel used by the app follows the same predeclaration rule.  
**Validation Condition:** For each notification type used in acceptance scope, the corresponding channel is declared before posting occurs.  
**Expected Result:** All posted notifications use channels that were created first.

* **User Scenario: SCN-CN-007-B1**
  * **Given** the app may post call, reminder, sync, or update notifications
  * **When** each notification type is exercised in acceptance scope
  * **Then** its channel has already been declared before the post occurs

### Requirement Validation: REQ-CN-008 (Safe-area insets used instead of hardcoded system-bar heights)

#### Test Case: ATP-CN-008-A (Insets-aware layout avoids hardcoded system bars)
**Linked Requirement:** REQ-CN-008  
**Description:** Validate that overlay and UI layout use safe-area insets instead of hardcoded system-bar values.  
**Validation Condition:** On devices with varying system-bar dimensions, UI placement respects runtime safe-area insets.  
**Expected Result:** Layout adapts to device insets rather than hardcoded system-bar heights.

* **User Scenario: SCN-CN-008-A1**
  * **Given** the app is running on a device with system-bar dimensions different from another test device
  * **When** the relevant UI surface is rendered
  * **Then** positioning follows the device safe-area insets rather than a hardcoded bar height

#### Test Case: ATP-CN-008-B (Inset changes are reflected in layout behavior)
**Linked Requirement:** REQ-CN-008  
**Description:** Validate that UI layout adjusts when safe-area conditions differ across devices or orientations.  
**Validation Condition:** When safe-area insets change between acceptance environments, layout continues to align correctly without requiring hardcoded dimensions.  
**Expected Result:** Layout remains correct under differing inset conditions.

* **User Scenario: SCN-CN-008-B1**
  * **Given** two acceptance environments have different safe-area inset values
  * **When** the same UI is rendered in both environments
  * **Then** the layout remains correct in each environment without hardcoded system-bar assumptions

### Requirement Validation: REQ-CN-009 (Overlay text fields remain visible and editable above keyboard)

#### Test Case: ATP-CN-009-A (Keyboard does not obscure overlay text field)
**Linked Requirement:** REQ-CN-009  
**Description:** Validate that the soft keyboard does not hide the overlay text field while editing.  
**Validation Condition:** When the user focuses an overlay text field and the keyboard opens, the field remains visible above the keyboard.  
**Expected Result:** The overlay text field remains visible while the keyboard is open.

* **User Scenario: SCN-CN-009-A1**
  * **Given** an overlay text field is available for editing during a call or grace period
  * **When** the user focuses the field and the keyboard opens
  * **Then** the text field remains visible above the keyboard

#### Test Case: ATP-CN-009-B (User can continue editing with keyboard open)
**Linked Requirement:** REQ-CN-009  
**Description:** Validate that the overlay text field remains editable while visible above the keyboard.  
**Validation Condition:** With the keyboard open and the overlay text field visible, user input can still be entered and edited in that field.  
**Expected Result:** The user can continue editing the overlay text field while the keyboard is open.

* **User Scenario: SCN-CN-009-B1**
  * **Given** the overlay text field is visible above the open keyboard
  * **When** the user continues typing in the field
  * **Then** the field remains editable and accepts input

### Requirement Validation: REQ-CN-010 (MVP excludes AI-generated suggestions, transcriptions, and summaries)

#### Test Case: ATP-CN-010-A (UI excludes AI-generated suggestions and summaries)
**Linked Requirement:** REQ-CN-010  
**Description:** Validate that the MVP does not expose AI-generated suggestions or summaries.  
**Validation Condition:** When the user navigates the MVP feature set, no AI-generated suggestion or summary feature is presented.  
**Expected Result:** The MVP UI excludes AI-generated suggestion and summary features.

* **User Scenario: SCN-CN-010-A1**
  * **Given** the user explores the MVP feature set
  * **When** the user navigates note, overlay, reminder, and settings features
  * **Then** no AI-generated suggestion or summary feature is presented

#### Test Case: ATP-CN-010-B (MVP excludes transcription features)
**Linked Requirement:** REQ-CN-010  
**Description:** Validate that the MVP does not provide call transcription capabilities.  
**Validation Condition:** When the user accesses recording-related features, no transcription generation option is available in MVP scope.  
**Expected Result:** Transcription features are absent from the MVP.

* **User Scenario: SCN-CN-010-B1**
  * **Given** the user accesses the recording and note-related areas of the MVP
  * **When** the user inspects available actions and outputs
  * **Then** no transcription capability is offered

### Requirement Validation: REQ-CN-011 (MVP excludes WhatsApp and VoIP call support)

#### Test Case: ATP-CN-011-A (Standard phone call scope only)
**Linked Requirement:** REQ-CN-011  
**Description:** Validate that MVP call handling scope is limited to standard phone calls.  
**Validation Condition:** During MVP acceptance testing, call-context features are exercised only for standard phone calls and do not integrate WhatsApp or other VoIP providers.  
**Expected Result:** MVP call support remains limited to standard phone calls.

* **User Scenario: SCN-CN-011-A1**
  * **Given** the user is using the MVP call-context features
  * **When** the user checks supported call sources
  * **Then** support is limited to standard phone calls

#### Test Case: ATP-CN-011-B (No WhatsApp or VoIP-specific integration exposed)
**Linked Requirement:** REQ-CN-011  
**Description:** Validate that the MVP does not expose dedicated WhatsApp or VoIP integration paths.  
**Validation Condition:** In the visible MVP feature set, no WhatsApp- or VoIP-specific call integration option is available.  
**Expected Result:** WhatsApp and VoIP support are absent from the MVP.

* **User Scenario: SCN-CN-011-B1**
  * **Given** the user explores call-related settings and features in the MVP
  * **When** the user looks for third-party calling integrations
  * **Then** no WhatsApp or VoIP support option is available

### Requirement Validation: REQ-CN-012 (Android full experience; companion platforms documented with limitations)

#### Test Case: ATP-CN-012-A (Android provides full overlay, recording, and call-log experience)
**Linked Requirement:** REQ-CN-012  
**Description:** Validate that Android is the platform receiving the full overlay, recording, and call-log feature set.  
**Validation Condition:** On Android, the acceptance environment exposes overlay, recording, and call-log capabilities as part of the full product experience.  
**Expected Result:** Android provides the full experience for these capabilities.

* **User Scenario: SCN-CN-012-A1**
  * **Given** the app is running on Android
  * **When** the user exercises overlay, recording, and call-log features
  * **Then** the full feature experience is available on that platform

#### Test Case: ATP-CN-012-B (Companion platforms are limited and documented)
**Linked Requirement:** REQ-CN-012  
**Description:** Validate that iOS, Web, and Tablet remain companion experiences with documented limitations.  
**Validation Condition:** On companion platforms, unsupported live-call capabilities are limited and the product documentation or UI explains those limitations.  
**Expected Result:** Companion platforms expose only their allowed scope with limitations documented.

* **User Scenario: SCN-CN-012-B1**
  * **Given** the app is accessed on iOS, Web, or Tablet as a companion experience
  * **When** the user reaches a capability that is Android-only
  * **Then** the limitation is documented or explained instead of offering the full Android behavior

### Requirement Validation: REQ-CN-013 (Only one signed-in user per device)

#### Test Case: ATP-CN-013-A (Single active signed-in user maintained per device)
**Linked Requirement:** REQ-CN-013  
**Description:** Validate that only one signed-in user session is maintained on a device at a time.  
**Validation Condition:** When a device has an authenticated session, the app maintains that session as the sole active user context for the device.  
**Expected Result:** Only one signed-in user is active on the device.

* **User Scenario: SCN-CN-013-A1**
  * **Given** a user is already signed in on a device
  * **When** the app resolves the current device user context
  * **Then** only that single signed-in user session is active on the device

#### Test Case: ATP-CN-013-B (Changing users requires ending prior device session)
**Linked Requirement:** REQ-CN-013  
**Description:** Validate that using a different account on the device requires replacing the prior active session rather than running simultaneous signed-in users.  
**Validation Condition:** When a different account is used on the same device, the prior signed-in session is ended or replaced before the new one becomes active.  
**Expected Result:** The device never maintains simultaneous signed-in users.

* **User Scenario: SCN-CN-013-B1**
  * **Given** one account was previously active on the device
  * **When** a different account becomes the signed-in device user
  * **Then** the prior account session is no longer simultaneously active on that device

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total Requirements (REQ) | 104 |
| Total Test Cases (ATP) | 208 |
| Total Scenarios (SCN) | 208 |
| Requirements with ≥1 ATP | 104 / 104 (100%) |
| Test Cases with ≥1 SCN | 208 / 208 (100%) |
| **Overall Coverage** | **100%** |

## Uncovered Requirements

None — full coverage achieved.
