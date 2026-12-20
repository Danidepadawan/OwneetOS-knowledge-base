---
type: guard
description: "Never touch Atlassian outside the Jira project Owneet Dev Team (SCRUM): no other project, no Confluence, nothing ever deleted."
tags: [guard, jira]
---
# Guard: Jira — only the project Owneet Dev Team

> [!danger] Binding guard — never broken, whatever the request. Rules: [[guards/INDEX|guards]].

- **Never read, search, create or change anything in Atlassian outside the Jira project "Owneet
  Dev Team"** (key `SCRUM`, site `owneetos.atlassian.net`): no other project, other site,
  Confluence, site-wide search or other product. ([[jira-connector]])
- **Never delete anything in Jira** (issues, epics, stories, tasks, subtasks, bugs, nor comments,
  links, attachments, versions): the connector's destructive operations are never used.
  ([[jira-connector]])
- **Never write in Jira beyond issues** (epics, stories, tasks, subtasks, bugs, with their
  comments): no project settings, workflows, boards, sprints or users. ([[jira-connector]])
- **Never reach Atlassian by another route** (browser, web fetch, `curl`, a script): only through
  the connector, where `scripts/guard-check.py` checks every call. ([[jira-connector]])
