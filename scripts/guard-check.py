#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Enforces the guards that a machine can check, for Claude Code hooks. The guards themselves are
# the notes in guards/: this script never relaxes them, it only blocks what it can recognise.
#
#   scripts/guard-check.py --pre-tool   PreToolUse: reads the tool call (JSON on stdin) and denies
#                                       it, or asks the owner, when it would break a guard
#
# Hooks call it through scripts/hook.sh, which blocks the tool call when Python cannot run.

import json
import re
import sys


# Private signing keys and secrets (tools/keys/create-signing-key, .gitignore). A "*.key" file is
# a path (with a "/"), or a bare name that says it is a key (private, secret, signing…): code such
# as `a.key` or `modelData.key` (a property, not a file) is not taken for one (owner, 2026-10-14).
KEY_FILE = re.compile(
    r"(?:secret[^/\s'\"]*\.(?:asc|gpg)|signing-subkey[^/\s'\"]*\.asc"
    r"|revocation-certificate[^/\s'\"]*\.asc|OwneetOS-signing-key/|(?:^|/)secrets/"
    r"|\.gnupg/private-keys"
    r"|(?:^|[\s'\"=<>:])[~.]{0,2}/(?:[\w.-]+/)*[\w.-]+\.key\b"
    r"|(?:^|[\s'\"=<>:/])[\w.-]*(?:private|secret|signing|priv|id_[a-z0-9]+|tls|ssl|gpg|pgp)[\w.-]*\.key\b)")

# Text before these markers runs on the developer's PC; after them it runs in the builder VM.
IN_VM = re.compile(r"tools/build-in-vm|vm/builder\.sh\s+ssh")
START = r"(?:^|[\s;&|(`]|\$\()"

DENY_ANYWHERE = [
    (re.compile(START + r"git\b[^;&|\n]*\spush\b"), "collaboration",
     "Never push to GitHub: commit locally, the owner pushes."),
    (re.compile(START + r"gh\s"), "collaboration",
     "Never act on GitHub (issues, PRs, settings): the owner does it."),
    (re.compile(r"\bgpg2?\b[^;&|]*--export-secret"), "secrets-and-signing",
     "Never read, copy or print private keys."),
    (re.compile(r"tools/sign-repo|tools/keys/(?:install-working-key|create-signing-key)"),
     "secrets-and-signing",
     "Key holders run the signing tools themselves, typing the passphrase."),
    (KEY_FILE, "secrets-and-signing", "Never read, copy or print private key files."),
]
DENY_ON_HOST = [
    (re.compile(START + r"(?:\./)?(?:tools/build-iso|tools/build-packages|tools/ci/build-iso)\b"
                r"|" + START + r"(?:mkarchiso|makepkg|makechrootpkg|pacstrap|arch-chroot)\b"),
     "host-safety",
     "Never build ISOs or packages on the developer's PC: run them through tools/build-in-vm."),
]
ASK_ON_HOST = [
    (re.compile(START + r"sudo\b"), "host-safety",
     "Root on the developer's PC: only with the owner's approval at this moment."),
    (re.compile(START + r"(?:apt(?:-get)?|dnf|yum|zypper|pacman|snap|flatpak|brew|port)\s+"
                r"(?:-\S+\s+)*(?:install|reinstall|upgrade|-S)\b"
                r"|" + START + r"(?:pip3?|pipx|gem|cargo|go)\s+install\b"
                r"|" + START + r"npm\s+(?:install|i)\s+(?:-g|--global)\b"),
     "host-safety",
     "Installs software on the developer's PC: only with the owner's approval at this moment."),
]


# Jira: the Atlassian connector may only reach the project "Owneet Dev Team" (guards/jira-scope.md,
# decisions/process/jira-connector.md). Everything not listed here is denied: to allow another
# operation the owner edits the guard note and this list together.
JIRA_SITES = {"owneetos", "owneetos.atlassian.net", "https://owneetos.atlassian.net",
              "8a617e34-46ee-45f4-b95e-dbede4127a5e"}
JIRA_PROJECT = {"scrum", "10000", "owneet dev team"}
ATLASSIAN_TOOL = re.compile(r"^mcp__.*atlassian", re.I)
ATLASSIAN_HOST = re.compile(r"atlassian\.(?:net|com)", re.I)
JIRA_DELETE = re.compile(r"delet|remov|archiv|purg|destroy", re.I)
# Read-only operations that always carry a project or an issue key.
JIRA_READ = {"searchJiraIssuesUsingJql", "getJiraIssue", "listJiraIssueComments",
             "listJiraIssueTransitions", "listJiraIssueChangelogs", "listJiraIssueAssignableUsers",
             "listJiraStatuses", "listJiraProjects", "listJiraProjectIssueTypesMetadata",
             "getJiraIssueTypeMetaWithFields", "listJiraProjectComponents",
             "getJiraProjectVersions", "listJiraBoards"}
# Create and change issues (epics, stories, tasks, subtasks, bugs) and their comments: nothing else.
JIRA_WRITE = {"createJiraIssue", "editJiraIssue", "transitionJiraIssue",
              "addOrEditJiraIssueComment"}
# No project or site content: allowed without a scope.
JIRA_META = {"discover", "atlassianUserInfo", "getAccessibleAtlassianResources"}
JIRA_PROJECT_PARAMS = {"project", "projectkey", "projectidorkey", "projectkeyorid", "projectid",
                       "projectkeys", "projectids"}
JIRA_ISSUE_PARAMS = {"issuekey", "issueidorkey", "issuekeys", "issueidsorkeys", "issueids",
                     "parent", "parentkey", "inwardissue", "outwardissue", "issue"}
JIRA_TEXT_PARAMS = {"description", "body", "summary", "comment", "commentbody", "text", "content",
                    "query", "jql", "name", "inputs"}
PROJECT_CLAUSE = re.compile(r"\bproject\s*(=|!=|in|not\s+in)\s*(\([^)]*\)|\"[^\"]*\"|'[^']*'|[^\s,()]+)",
                            re.I)
JIRA_NETWORK = re.compile(START + r"(?:curl|wget|xh|ncat?|telnet|python3?|node|ruby|perl|php)\b"
                          r"[^\n]*atlassian\.(?:net|com)", re.I)


def jira_values(value):
    """The strings a parameter holds: a string, a list, or an object with a key or an id."""
    if isinstance(value, dict):
        value = [value.get("key"), value.get("id")]
    if not isinstance(value, list):
        value = [value]
    out = []
    for item in value:
        if item is None:
            continue
        for part in str(item).split(","):
            part = part.strip().strip("\"'()")
            if part:
                out.append(part)
    return out


def jira_walk(obj):
    """(name, value) of every parameter that names a project or an issue, at any depth."""
    if isinstance(obj, dict):
        for key, value in obj.items():
            name = str(key).lower().replace("_", "")
            if name in JIRA_PROJECT_PARAMS or name in JIRA_ISSUE_PARAMS:
                yield name, value
            elif name not in JIRA_TEXT_PARAMS:
                yield from jira_walk(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from jira_walk(item)


def jira_bad_jql(jql):
    """Why this JQL could reach outside the project, or None. Quoted text is masked first."""
    masked = re.sub(r"\"[^\"]*\"|'[^']*'",
                    lambda m: m.group(0)[0] + "x" * (len(m.group(0)) - 2) + m.group(0)[-1], jql)
    if re.search(r"\bor\b", masked, re.I):
        return "JQL must not use OR (it could widen the search beyond the project): use IN."
    if re.search(r"\bnot\s*\(|\bnot\s+project\b|\bfilter\b\s*(?:=|in|!=)", masked, re.I):
        return "JQL must not use NOT (...) or saved filters: they can leave the project."
    clauses = list(PROJECT_CLAUSE.finditer(masked))
    if not clauses or len(clauses) != len(re.findall(r"\bproject\b", masked, re.I)):
        return "JQL must restrict the search with `project = SCRUM` (and use no other project clause)."
    for clause in clauses:
        if re.sub(r"\s+", " ", clause.group(1).lower()) not in ("=", "in"):
            return "JQL may only say `project = SCRUM` or `project in (SCRUM)`."
        for value in jira_values(jql[clause.start(2):clause.end(2)]):
            if value.lower() not in JIRA_PROJECT:
                return f"JQL names the project {value!r}: only SCRUM (Owneet Dev Team) is allowed."
    for key in re.findall(r"\b[A-Za-z][A-Za-z0-9_]*-\d+\b", masked):
        if not re.fullmatch(r"SCRUM-\d+", key, re.I):
            return f"JQL names the issue {key}: only SCRUM-n issues are allowed."
    return None


def jira_check(tool, args):
    """None when the Atlassian call stays inside the project, else the reason it is denied."""
    inputs = args.get("inputs") if isinstance(args.get("inputs"), dict) else {}
    scope = {**inputs, **{k: v for k, v in args.items() if k != "inputs"}}
    via = tool.split("__")[-1]
    operation = str(args.get("name", "")) if via.startswith("execute") else via
    if via == "executeDestructive" or JIRA_DELETE.search(operation):
        return "Never delete anything in Jira (issues, comments, links, attachments, versions…)."
    if operation in JIRA_META:
        return None
    if operation not in JIRA_READ and operation not in JIRA_WRITE:
        return (f"The Atlassian operation {operation!r} is not allowed: only Jira issues of the "
                f"project Owneet Dev Team (SCRUM) may be read, created or changed (no Confluence, "
                f"no site-wide search, no other products).")
    site = scope.get("cloudId")
    if site is not None and str(site).strip().rstrip("/").lower() not in JIRA_SITES:
        return f"The site {site!r} is not the Owneet site (owneetos.atlassian.net)."
    found = False
    jql = scope.get("jql")
    if jql is not None:
        bad = jira_bad_jql(str(jql))
        if bad:
            return bad
        found = True
    if operation == "listJiraProjects":
        if str(scope.get("query", "")).strip().lower() not in JIRA_PROJECT - {"10000"}:
            return "Listing projects is only allowed with query SCRUM or 'Owneet Dev Team'."
        found = True
    if operation == "listJiraStatuses" and scope.get("mode") != "project":
        return "Statuses may only be listed for the project (mode project, projectKey SCRUM)."
    for name, value in jira_walk(scope):
        for item in jira_values(value):
            ok = (item.lower() in JIRA_PROJECT if name in JIRA_PROJECT_PARAMS
                  else re.fullmatch(r"SCRUM-\d+", item, re.I))
            if not ok:
                return (f"{item!r} is not in the project Owneet Dev Team: only the project SCRUM "
                        f"and issues SCRUM-n are allowed (numeric issue ids cannot be checked: "
                        f"use the SCRUM-n key).")
            found = True
    if not found:
        return ("The call names no project or issue, so it cannot be checked: give the project "
                "(SCRUM) or the issue key (SCRUM-n), or a JQL with `project = SCRUM`.")
    return None


def jira_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from jira_strings(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from jira_strings(item)


def verdict(decision, guard, why):
    reason = (f"GUARD [{guard}] ({'blocked' if decision == 'deny' else 'needs the owner'}): {why} "
              f"See guards/{guard}.md. Do not look for another way to do it: stop and tell the owner.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": decision,
                                             "permissionDecisionReason": reason}}))
    return 0


def pre_tool(data):
    tool = data.get("tool_name", "")
    args = data.get("tool_input") or {}
    if ATLASSIAN_TOOL.match(tool):
        why = jira_check(tool, args)
        return verdict("deny", "jira-scope", why) if why else 0
    if tool == "WebFetch" or tool.startswith("mcp__claude-in-chrome__"):
        # No way round the connector's checks through a browser or a web fetch.
        if any(ATLASSIAN_HOST.search(s) for s in jira_strings(args)):
            return verdict("deny", "jira-scope",
                           "Atlassian pages are reached only through the Atlassian connector, "
                           "inside the project Owneet Dev Team.")
    if tool == "Bash":
        cmd = args.get("command", "")
        if JIRA_NETWORK.search(cmd):
            return verdict("deny", "jira-scope",
                           "Atlassian is reached only through the Atlassian connector, inside "
                           "the project Owneet Dev Team.")
        host = IN_VM.split(cmd)[0]
        # Quoted text (commit messages, echo) is not a command: blank it for the checks.
        unquoted = re.sub(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"", "''", cmd)
        for rx, guard, why in DENY_ANYWHERE:
            if rx.search(unquoted if guard == "collaboration" else cmd):
                return verdict("deny", guard, why)
        for rx, guard, why in DENY_ON_HOST:
            if rx.search(host):
                return verdict("deny", guard, why)
        for rx, guard, why in ASK_ON_HOST:
            if rx.search(host):
                return verdict("ask", guard, why)
        return 0
    for key in ("file_path", "path", "notebook_path", "pattern"):
        value = args.get(key)
        if isinstance(value, str) and KEY_FILE.search(value):
            return verdict("deny", "secrets-and-signing",
                           "Never read, copy or print private key files.")
    return 0



def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--pre-tool":
        try:
            data = json.load(sys.stdin)
        except ValueError:
            return 0
        return pre_tool(data)
    print(__doc__ or "usage: guard-check.py --pre-tool", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
