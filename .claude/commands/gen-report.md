---
description: Generate and save a dated report to reports/
allowed-tools: Bash, Read, Write, Glob
---

# Generate Report

Save the current briefing/analysis as a dated report for future reference.

## Instructions

### 1. Determine Report Type

Check argument: `{{arg1}}`

Valid types:
- `brief` or empty - Morning briefing report
- `review` - Review status report
- `ci` - CI health report
- `full` - Comprehensive report (all of the above)

### 2. Check for Existing Report

```bash
ls ~/claude-tl-workspace/reports/$(date +%Y-%m-%d)*.md 2>/dev/null
```

If a report for today exists, ask if user wants to:
- Overwrite it
- Append to it (add a section)
- Create a new one with timestamp suffix

### 3. Generate Content

Based on report type, gather the relevant data (same as the respective commands).

For `full` report, structure as:

```markdown
# ROCm TL Daily Report - [DATE]

## Executive Summary
[2-3 bullet points on the most important things]

## Morning Briefing
[Full briefing content]

## Review Status
[Full review status content]

## CI Health
[Full CI health content]

## Action Items
[List of specific things that need attention]

## Notes
[Any observations or context for future reference]

---
Generated: [TIMESTAMP]
```

### 4. Save Report

Save to: `~/claude-tl-workspace/reports/YYYY-MM-DD.md`

Or with type suffix: `~/claude-tl-workspace/reports/YYYY-MM-DD-TYPE.md`

```bash
# Example
cat > ~/claude-tl-workspace/reports/$(date +%Y-%m-%d).md << 'EOF'
[report content]
EOF
```

### 5. Confirm

After saving, confirm the file was written:

```bash
ls -la ~/claude-tl-workspace/reports/$(date +%Y-%m-%d)*.md
```

Report back to user with the file path and a brief summary of what was captured.

## Notes

- Reports serve as context for future briefings
- The morning-brief command will read the most recent report
- Keep reports factual and concise - they're reference material, not prose
- Include timestamps so it's clear when data was captured
