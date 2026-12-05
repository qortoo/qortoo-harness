---
description: Create a pull request for the current branch, optimized for squash-merge workflows.
---

## Steps

### Step 1 — Gather branch information

Run the following commands:
```
git log main..HEAD --format="%H %s"   # list commits ahead of main (subject only)
git log main..HEAD --format="%B"      # full commit messages with bodies
git status --short                    # check for uncommitted changes
```

Include pending changes that are in scope when preparing the summary. If
there are neither in-scope changes nor commits ahead of main, stop and inform
the user.

### Step 2 — Determine PR title and body

Because this repository uses **squash-merge**, the PR title and body become the final commit message on main. Structure them accordingly:

**Title**: The subject line of the single most significant commit among those ahead of main.
- "Most significant" means the one introducing the primary new capability or the largest behavior change.
- Use the same `<emoji><type>(<scope>): <description>` format as the commit convention.
- If there is only one commit, use its subject line directly.

**Body**: A bullet list built from all commits ahead of main:
- Start with the body of the most significant commit (the one used as title), if it has one.
- Then add one bullet per remaining commit using its subject line.
- Label the section clearly so reviewers understand the commit breakdown.

Example body structure:
```
<body of the primary commit, if any>

## Commits included
- <subject of commit 2>
- <subject of commit 3>
- ...
```

If there is only one commit, omit the "Commits included" section and use only its body.

### Step 3 — Obtain user approval

Present the changes, validation results, and proposed PR title and body to the
user for review. Wait for explicit instruction to open the PR, including a
draft. That instruction authorizes the required local commits and push of the
PR branch.

### Step 4 — Commit, push and create the PR

1. Commit the reviewed in-scope changes if they are still pending.
2. Push the branch if its remote head does not contain the PR commits:
   ```
   git push -u origin HEAD
   ```

3. Create the PR:
   ```
   gh pr create --title "<title>" --body "<body>"
   ```

4. Print the PR URL on success.

## Notes

- Target branch is always `main`.
- All content (title and body) must be in **English**.
