---
type: best-practice
description: "Jira project Owneet Dev Team (SCRUM): assignable developers, workflow, priorities, issue types, fields and how to refresh them; read before creating or changing an issue."
scope: project
tags: [best-practice, jira]
---
# Jira: the Owneet Dev Team project

Comes from: [[jira-connector]] (terms agreed 2026-12-20). Guard: [[jira-scope]]. Data read from
Jira on **2026-12-20**; names of statuses are Italian because the Jira site is in Italian: use them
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

All issue types use the same five statuses. The transitions seen from *Da completare* are to
*In corso* (id 21) and back to *Da completare* (id 11). The other transitions were **not
checked** (no issue was in another status); before moving an issue, read its transitions with
`listJiraIssueTransitions` and pick the one whose target status is wanted. The workflow
definition itself is not readable (the `getJiraWorkflows` operation is disabled on the site).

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
