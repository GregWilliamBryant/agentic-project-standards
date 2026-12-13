<!-- standards-version: v0.5 -->
# Repeat adoption

Reconcile the repository against the canonical standards bundled with the installed
skill. Do not fetch an assumed latest version from the internet. The bundled asset
and derived references define the target; the installed copies describe the baseline.

## Establish the delta

- WHEN repeat adoption begins, the agent SHALL compare the installed canonical
  standard with the bundled asset, including the version and content.
- WHEN derived guidance is present, the agent SHALL compare it with the current
  reference, even if the standard version is unchanged.
- WHEN installed files are missing, locally modified or partially adopted, the
  agent SHALL establish what knowledge and structure already exist before replacing
  anything.
- WHEN differences or conformance findings are identified, the agent SHALL inspect
  the affected artefacts and present the proposed changes for approval.
- WHEN the repository is already conforming, the agent SHALL leave it unchanged.

Run the read-only conformance check. Inspect relevant rules, guidance, specification
workspaces and the active prompt against the target standards. Expand into the full
audit only when the findings warrant it. Do not repeat the design interview or
reclassify unrelated documents merely because a version changed.

## Reconcile

- Install the approved canonical asset verbatim and refresh the derived loop
  guidance as described in [scaffold.md](scaffold.md).
- Preserve unique local knowledge in its appropriate durable location before
  replacing managed guidance. Preserve unrelated repository-specific standards.
- Reconcile conflicting or duplicated rules and pointers with the target standard;
  retain tool-specific triggers and valid local instructions.
- Review existing specifications against the current spec-new template and task
  conventions. Preserve identifiers, intent, requirements, supporting task files,
  outcomes and delivery state. Never infer completion from code presence alone.
- Where task markers change, preserve their meaning. For the four-state lifecycle,
  retain unfinished states; normalise legacy checked items to the target done
  marker without inventing intermediate states. Resolve uncertain state with
  the user rather than silently marking work complete.
- If an active prompt needs refreshing, use spec-set with the same specification.
  Do not activate a different specification or create a prompt where none existed.
- Preserve the approved design; seek approval for material changes to project
  intent, governance or destructive migration. Batch routine changes for approval
  under the adoption skill's existing ground rules.

Do not add version-specific migration scripts, a separate upgrade skill or a
second execution-state store.

## Verify

WHEN reconciliation concludes, the agent SHALL check conformance against the
bundled target, including managed copies, affected rules and guidance, migrated
specifications and the active prompt. Run the mechanical checks and relevant
manual checks in [conformance.md](conformance.md). Report unresolved differences
rather than claiming conformance. Report the previous and target versions, changes,
preserved knowledge and whether the active specification was retained.
