# Story splitting patterns

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

| Pattern | Split by | Example |
|---|---|---|
| Workflow steps | Steps in a user journey | Apply for loan → (1) enter details, (2) upload documents, (3) submit |
| Business rule variations | Different rules | Interest calculation → fixed rate first, variable rate later |
| Happy / unhappy path | Main flow first, exceptions later | Payment succeeds → then declined, timeout, duplicate |
| Data variations | Types of data | Import CSV first, then Excel, then API |
| Data entry methods | Simple UI first | Free-text date first, then date picker |
| Operations (CRUD) | Create / read / update / delete | View statements first, then download, then dispute |
| Interface / channel | One channel first | Mobile app first, then web |
| User roles / segments | One persona first | Retail customers first, then business customers |
| Performance / quality | Make it work, then fast | Basic search, then sub-second search |
| Defer complexity | Simple version, then sophistication | Manual approval first, automated rules later |
| Spike | Learning first | Time-boxed investigation, then build story |

Test for a good split: each resulting story is valuable to a user/stakeholder on its own, testable, and small enough to finish in a few days.

## Definition of Done — starter checklist
- Acceptance criteria met and demonstrated
- Code reviewed; automated tests written and passing
- Non-functional requirements met (performance, security, accessibility)
- Documentation and runbooks updated
- Control evidence captured automatically (regulated environments)
- Deployed to a production-like environment (or production)
- Product owner accepted
