---
type: best-practice
description: "Jira project Owneet Dev Team (SCRUM): assignable developers, workflow, priorities, issue types, fields and how to refresh them; read before creating or changing an issue."
scope: project
tags: [best-practice, jira]
---
# Jira: the Owneet Dev Team project

Comes from: [[jira-connector]] (terms agreed 2026-12-20). Guard: [[jira-scope]]. Data read from
Jira on **2026-12-20** (transitions added 2026-12-21); the API returns status names in Italian: use them
exactly as written.

## Project

- Site `owneetos.atlassian.net` (cloud id `8a617e34-46ee-45f4-b95e-dbede4127a5e`), project
  **Owneet Dev Team**, key **`SCRUM`** (id `10000`), team-managed software project, one board
  ("SCRUM board", id 1, estimation by *Story point estimate*). Project lead: Daniele De Padova.

## Developers (can be assigned issues)

| Name | Account id |
|---|---|
| Daniele De Padova | `5f782e3ebd1298006fd6058b` |
| Marco De Franco | `712020:7ba9fc91-9603-4d29-9ade-fd6d93ff3a58` |

Only these two are assignable in the project. Do not record e-mail addresses here.

## Workflow

Statuses, in board order (the board columns are named To Do, In Progress, Test Cage, Test
Hardware, Done):

| Status | Category | Id |
|---|---|---|
| Da completare | to do | 10000 |
| In corso | in progress | 3 |
| Test Cage | in progress | 10001 |
| Test Hardware | in progress | 10002 |
| Completata | done | 10003 |

All issue types use the same five statuses and one workflow. Its transitions, from the workflow
editor (shown to the assistant by the owner, 2026-12-21; the connector cannot read the workflow:
`getJiraWorkflows` is disabled on the site):

| Transition (id) | From | To |
|---|---|---|
| Create (1) | start | Da completare |
| Da completare (11) | **any status** | Da completare |
| In corso (21) | Da completare, Test Cage, Test Hardware | In corso |
| Test Cage (31) | In corso | Test Cage |
| Test Hardware (41) | In corso, Test Cage | Test Hardware |
| Completata (51) | Test Hardware **only** | Completata |

So the normal path is *Da completare → In corso → Test Cage → Test Hardware → Completata*;
*Test Cage* may be skipped; *Completata* can only be reached from *Test Hardware*; any issue can
be reopened to *Da completare*; there is no way back from *Test Hardware* or *Test Cage* except
to *In corso* (or *Da completare*). The workflow editor shows the statuses in English (To Do, In
Progress, Done) while the API returns them in Italian: the ids above are the same, so match by id.
Before moving an issue, still read its transitions with `listJiraIssueTransitions` and use the
transition id whose target status is wanted.

## Priorities

`Highest` (1), `High` (2), `Medium` (3, the default), `Low` (4), `Lowest` (5).

## Issue types

`Epic` (10001) > `Story` (10004) and `Task` (10003) > `Subtask` (10002, needs a parent). **There is
no `Bug` type in the project**: ask the owner before using another type or adding it.

## Fields

Assignee, reporter (required), priority, labels, due date, start date (`customfield_10015`), story
point estimate (`customfield_10016`), sprint (`customfield_10020`), team (`customfield_10001`),
flagged "Impediment" (`customfield_10021`), parent, linked issues, attachments.

## Working rules

- Everything goes through the connector, inside the project, never deleting
  ([[jira-scope]]); a call without `SCRUM` or a `SCRUM-n` key is blocked by the hook.
- Write issue text in English ([[collaboration]]).
- Use the issue key (`SCRUM-n`), never the numeric id.
- Creating or changing issues is done when the owner asks; it does not replace the vault, which
  stays the source of truth ([[kb-rules]]).

## Refreshing this note

When a developer, status, priority or issue type changes in Jira, read again with the connector
(project `SCRUM` only): `listJiraIssueAssignableUsers`, `listJiraStatuses` (mode project),
`getJiraIssueTypeMetaWithFields` (priority values), `listJiraProjectIssueTypesMetadata`,
`getJiraBoardConfig` (column order), and update this note with the new date.
