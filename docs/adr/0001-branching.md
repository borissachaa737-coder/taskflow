# ADR 0001: Branching Strategy

## Status

Accepted

## Context

The team develops a web service that is released regularly. It also maintains on-premises versions for two customers who may remain on older releases.

The branching strategy must support continuous development while allowing the team to fix bugs in older customer versions without disrupting the latest release.

## Decision

We will use **Trunk-Based Development with short-lived feature branches**, supported by separate maintenance branches for customer versions that require continued support.

Developers will:
- Keep `main` as the primary development branch.
- Create short-lived feature or fix branches from `main`.
- Merge changes frequently through pull requests.
- Use Conventional Commits to describe changes.
- Create maintenance branches for supported on-premises releases.
- Backport relevant bug fixes from `main` to the appropriate maintenance branches.

## Alternatives Considered

### Gitflow

Gitflow uses separate development, feature, release, and hotfix branches.

It provides structured release management but introduces more branches and merging overhead than necessary for this team.

### One Long-Lived Branch Per Customer

Each customer could have a permanently separate development branch.

This makes customer-specific maintenance possible but risks code duplication, inconsistent fixes, and increasing divergence between versions.

### Trunk-Based Development Without Maintenance Branches

This keeps development simple but makes it difficult to maintain older customer releases independently.

## Consequences

### Positive Consequences

- Frequent integration reduces long-running development conflicts.
- `main` remains the central source of current development.
- Maintenance branches allow older customer releases to receive important fixes.
- Short-lived branches make code review and collaboration easier.

### Negative Consequences

- Maintaining multiple release branches increases testing and maintenance work.
- Developers must carefully backport fixes to the correct customer versions.
- Older releases may gradually diverge from the main development branch.
- The team needs clear documentation about which customer versions are supported.

## Conclusion

Trunk-Based Development with short-lived feature branches and controlled maintenance branches provides a balance between continuous development and support for older on-premises releases.
