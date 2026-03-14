# AI-PM Demo: Target Project

This is a simulated software project managed by AI agents from the [ai-pm-demo-github](../ai-pm-demo-github/) demo environment. It serves as the "managed project" where:

- **Coding agents** (Claude Code, Cursor) execute PIV (Plan-Implement-Validate) cycles
- **Human developers** review agent output, handle complex tasks, and provide course corrections
- **PM automation agents** create issues, assign tasks, track progress, and generate reports

## What Happens Here

This repo receives automated actions from the PM demo environment:

| Action | Created By | Example |
|--------|-----------|---------|
| Issues created | PM backlog/triage agents | Feature requests, bug reports, epics |
| Branches created | Coding agents (simulated) | `agent/piv/42-add-auth-endpoint` |
| Pull Requests opened | Bug fix / feature agents | Fix PRs with structured descriptions |
| Review comments posted | Code review agent | Inline + summary review comments |
| Labels applied | Triage / resource agents | Priority, PIV status, routing labels |
| Milestones managed | Sprint planning agent | Sprint 1, Sprint 2, Sprint 3 |
| Project board updated | Tracking agent | PIV status column moves |
| Reports committed | Reporting / EVM agents | `reports/status/`, `reports/evm/` |
| Docs generated | Documentation agent | `docs/generated/` |

## Project Structure

```
ai-pm-demo-target/
├── src/                        # Sample application code
│   ├── api/                    # API endpoints
│   ├── models/                 # Data models
│   ├── services/               # Business logic
│   └── utils/                  # Utilities
├── tests/
│   ├── unit/                   # Unit tests
│   └── integration/            # Integration tests
├── .github/
│   ├── workflows/              # CI/CD pipelines (GitHub Actions)
│   │   ├── ci.yml              # Test + lint on PR
│   │   └── deploy.yml          # Deploy stub
│   └── ISSUE_TEMPLATE/         # Structured issue templates
│       ├── bug_report.yml      # Bug report template
│       ├── feature_request.yml # Feature request template
│       ├── epic.yml            # Epic template
│       └── config.yml          # Template chooser config
├── docs/                       # Project documentation
├── reports/                    # Agent-generated reports (auto-committed)
├── pyproject.toml              # Project dependencies
└── README.md                   # This file
```

## For Workshop Participants

You don't need to modify this repo directly. Instead:

1. **Fork this repo** to your own GitHub account
2. Point `ai-pm-demo-github` at your fork (set `GITHUB_OWNER` and `GITHUB_REPO` in `.env`)
3. **Watch this repo in GitHub's web UI** as agents create issues, open PRs, and generate reports
4. The PM demo tool manages this project — you observe and learn to orchestrate

## Reset

To reset this repo to its initial state:
```bash
# From the ai-pm-demo-github directory
python -m scripts.seed_demo_data --reset
```

This removes all agent-created issues, PRs, branches, labels, and reports, then re-seeds the demo data.
