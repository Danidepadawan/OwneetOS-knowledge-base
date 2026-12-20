---
type: decision
description: "Terms of use of the Atlassian connector: Jira project Owneet Dev Team only, what may be read and written, never delete; how the guard is enforced."
area: process
status: active
decided: 2026-12-20
updated: 2026-12-20
tags: [decision, process, jira]
---
# Jira connector: terms and conditions

The assistant is connected to Atlassian (Jira) through an MCP connector. Terms agreed with the
owner on 2026-12-20:

1. **Scope: only the Jira project "Owneet Dev Team"** (key `SCRUM`, site
   `owneetos.atlassian.net`). Nothing is read, searched or changed anywhere else (other projects,
   Confluence, other products).
2. **What is known and kept here:** the developers who can be assigned issues, the workflow
   (statuses and their order), the priority levels, the issue types and the fields. They live in
   [[jira-usage]], the single place to look them up and to refresh them.
3. **Allowed:** read, create and change **epics, stories, tasks, subtasks and bugs**
   (create, edit, assign, set priority, move through the workflow, comment).
4. **Never allowed: deleting** any of them (or anything else in Jira).

## How it is enforced

- A guard note: [[jira-scope]].
- A real hook, not only a rule: `scripts/guard-check.py` (a `PreToolUse` hook that now also covers
  every `mcp__*` tool, `WebFetch` and the browser tools) checks each Atlassian call **before it
  runs** and blocks it unless it stays inside the project:
  - the site must be `owneetos.atlassian.net`;
  - only an allow-list of operations passes (read: JQL search, issue, comments, transitions,
    changelog, assignable users, project statuses, issue types and fields, components, versions,
    boards of the project; write: create, edit, transition, comment); anything else is denied,
    deleting and `executeDestructive` always;
  - every call must name the project (`SCRUM`) or an issue (`SCRUM-n`, not a numeric id); a JQL
    must say `project = SCRUM` and use no `OR`, `NOT (…)`, saved filter or other project or key;
  - Confluence, site-wide search and user lookup outside the project are denied;
  - Atlassian addresses in `WebFetch`, the browser tools and network commands (`curl` and
    similar) are denied, so there is no way round the connector.
- Limits: the hook cannot see inside a browser tab that is already open, or what a script does
  internally; the guard note forbids those routes anyway ([[collaboration]]: never work around a
  guard).
- To allow one more operation, the owner edits [[jira-scope]] and the allow-list in the script
  together; the checks are never narrowed ([[knowledge-base]]), only extended.

## Why

The connector reaches the whole Atlassian site of the account. Limiting it to one project, with no
deletion, keeps a wrong query or a wrong command from touching or losing anything else; and a hook
makes the limit independent of the assistant's own judgement.

## Creates

- Guards: [[jira-scope]].
- Best practices: [[jira-usage]].

## History

| Date | Decision |
|---|---|
| 2026-12-20 | Terms agreed (owner): project Owneet Dev Team only; developers, workflow and priorities recorded; read, write, create and edit issues, never delete; a guard note and a blocking hook. |
