# TeleOS Source Moves 1

A shop may ask a player to follow a game to a new public GitHub repository or package folder. The player can keep the installed game, review the listing later and continue browsing the rest of the shop. Moving the installed game and its update channel is a second decision.

## Authoring

Keep `TeleOS-Shop.xml` at format 1. Increment the shop version, change all placements of the game together and include `TeleOS-Source-Moves.xml` at the repository root in that **same commit**. Supply the stable game ID, repository, numeric identity and exact reviewed destination commit in the catalog. Keep any release policy and access requirements accurate. Omit `subdirectory` for a repository root.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<sourceMoves format="1" shop="studio.shop">
  <move id="studio.stars" kind="cartridge">
    <from url="https://github.com/studio/old" owner="11" repository="31" subdirectory="Games/Stars"/>
    <to url="https://github.com/studio/stars" owner="11" repository="32"/>
    <reason>Stars moved to a separate repository.</reason>
  </move>
</sourceMoves>
```

The IDs here are examples. Verify the original and replacement repositories and their numeric GitHub identifiers independently. Check the destination's tree, game manifest, permissions, version and save handling. Test with a disposable library that has the old version. A game author must provide any needed [save migration](save-migration.md).

- Use one move per transition, even for a game on several shelves. After A → B, append B → C. A player who skipped B can review A → C with both steps visible. Keep the entire chain, including when an item leaves the catalog. Do not change old endpoints to repair a mistake.
- Put a short explanation in `reason` if useful. TeleOS attributes it to the shop. The message has no authority to grant access, launch links, install software or change trust.
- Use the regular shop release process. Publish both files together. Older clients can read the unchanged catalog schema. A client with old evidence may keep its earlier catalog until upgraded. Avoid asking players to delete their subscription or cache.
- When an older reader saved the destination but omitted this file, restore only from the exact previously verified revision. Check the manifest, retained keys, IDs, kinds, pins and any numeric identities or package reviews, including the original media digest when available. An identical verified bundle can supply missing files. Never use this recovery path to accept a different listing source or revise a saved decision.
- This optional feature is for reviewed GitHub shops. An offline folder has no verified shop revision. A shop without moves continues to use the original validation and update rules.

See the [reference validator](../contract/source_moves.py) and [shared examples and rejection cases](../contract/fixtures/source-moves.json). Call `validate(bytes, shop_id, listings, previous)` with one row per merged listing and the last returned path map when available. Publisher checks cannot verify a player's evidence.

## Wire contract

The only supported document is UTF-8 XML 1.0 (optional BOM and XML declaration). Maximum 65,536 bytes. Use only the elements and attributes shown, in the child order shown. No namespaces, DTD, CDATA, comments, processing instructions, mixed content or extra fields. Normal XML character references are permitted. Between elements use only XML whitespace (space, tab, carriage return or line feed). Other invisible characters, including an additional byte order mark, are invalid. Text such as `xmlns=` inside an explanation has no markup authority. Root `shop` exactly matches the catalog ID. One to 128 moves, up to eight per game. Only `cartridge` is supported. IDs use the existing game identifier grammar. Never include a commit, branch, permission or action in a move.

Each endpoint must have all three identity attributes. The optional path distinguishes packages in one repository.

| Field | Rules |
| --- | --- |
| `url` | Direct `https://github.com/owner/repo`, no credentials, port, suffix `.git`, escapes, extra slash, query or fragment. Owner uses 1–39 ASCII letters, digits or single internal hyphens. Repository uses 1–100 ASCII letters, digits, periods, hyphens or underscores, with no initial or trailing period. Compare ASCII case-insensitively. |
| `owner`, `repository` | Positive decimal integers through 9223372036854775807, no signs or leading zeros. Preserve precision. A login and owner ID must agree in both directions. A repository address and its pair of IDs must agree in both directions. A repository recreated under an old address is ineligible. |
| `subdirectory` | Case-sensitive NFC relative path, up to 1,024 UTF-8 bytes and 64 slash-separated components of 1–255 bytes. No blank or untrimmed components, initial period or tilde, backslash, colon, percent, question mark or hash. Never encode the root as an empty value, dot or slash. Apply all normal package and checkout path restrictions too. |
| `reason` | Optional plain text, 1–240 Unicode scalars, trimmed. No controls, format characters or line or paragraph separators in paths or explanations. Treat all publisher text as data. |

For each ID, the first source and subsequent destinations form a simple ordered path. Reject disconnected paths, duplicates, forks, cycles, reuse across IDs, changes of kind and conflicts with known identities. No previously recorded path may shrink, change or disappear. Active entries of a moved game must resolve to the final endpoint, carry its numeric IDs and use a nonzero 40-character lowercase hexadecimal catalog pin. Repeated placements must agree. A removed game may have a retained path without a listing. Moving a folder inside the same repository still requires normal forward commit history. A distinct, approved repository starts its own history.

## Reader and recovery requirements

1. Verify the shop address, numeric identity, branch, policy, previous tag where applicable, forward ancestry, exact revision and ordinary version checks. Inspect that immutable tree for the single root file. Never fetch a companion from a moving branch or treat a download failure as absence. Reject links, aliasing, invalid or oversized data. Preserve the raw manifest digest for legacy records and bind the companion bytes separately to the same snapshot. Retain the previous verified snapshot on failure.
2. Compare independently saved source history against the path. Match kind, stable ID, address, **both** numeric IDs, folder and prior reviewed pin. A retained package review must agree with the history. Recover missing evidence only from verified prior data, such as a matching immutable catalog and saved digest. When proof is insufficient keep the previous identity and explain how to recheck the original source. The proposed file alone cannot supply missing evidence. No prior record means normal first-use checks.
3. Keep the candidate listing distinct from the player's accepted identity. Verify the destination through the host's ordinary package checks, including the advertised ID, kind, ownership, branch, exact commit, manifest, release policy, access and compatibility. Recheck history within each repository. A pending move affects only its listing. Background checks may save it and update other listings. Never display an unsolicited consent dialog. Preserve the decision and previous source across restarts and offline use. A cancelled review remains available from Discover.
4. At review, identify the shop, game, source paths, numeric IDs, owner continuity, steps, publisher explanation, versions, permission requests and commit. Trusted shops with the **same verified owner across the route** may use the native controller flow in full screen. Start on Cancel. Require release, navigation and a fresh confirmation from the initiating controller. X shows details and B cancels. Invalidate on focus loss, input change, controller transfer or disconnect. An untrusted shop or any change of owner requires a windowed keyboard or mouse review with explicit acknowledgement. Provide independently built links to both repositories and the exact destination commit. Open only on request. Honor revocation and the verified Gallery default. Per-version approvals have no bearing on source approval. Keep separate desktop protections for restricted actions.
5. Immediately before accepting, revalidate the complete decision including live catalog and package, saved evidence, trust, installed copy and access. Persist the accepted source atomically. Preserve visits, wishlist, notifications and trust. Discard obsolete version grants. Reopening the same revision must never grant or request consent again for an accepted move. Accepting a listing leaves installed files, receipts, saves, permissions and update channels untouched.
6. Offer a separate, explicit installation review only for an intact installation with a verified receipt and channel bound to this shop and a previously accepted source. Explain the future update source. Revalidate the destination and installation, version and access before replacement. Stage and activate transactionally, retain rollback and recovery information, and commit the new receipt and channel only on success. Exclude direct installs, forks, edits and unknown provenance. Never infer save compatibility from an ID or copy a grant to a new source.

Controller profiles, system updates and changes of shop origin fall outside this contract. Hosts that cannot present the required review must leave the action pending.
