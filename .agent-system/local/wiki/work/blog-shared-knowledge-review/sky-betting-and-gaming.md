# Sky Betting & Gaming engineering articles

Reviewed 31 December 2026. The supplied [author index](https://sbg-technology.starsquare.co.uk/authors/paul-brabban/)
lists two articles and attributes both to Paul Brabban. Both article bodies
were available and read through their conclusions. Charts, screenshots,
downloadable templates, related articles and current vendor documentation
were not inspected. The observations below are claims made in the published
accounts, not independently reproduced results.

## Fixing Agile in International Data Engineering

[Published 28 July 2017](https://sbg-technology.starsquare.co.uk/2017/07/28/intl-data-agile/).

**Evidence.** The squad moved from uneven delivery and unrecorded
retrospectives to smaller tickets, explicit planning buffer and retrospective
actions that made it into the next sprint (sections “Sprint #2”, “Sprint #8”
and “Sprint #14”). The author frames the goal as predictability rather than
speed. The later account reports weekly deployments, but also a missed sprint
commitment after an offsite was omitted from planning, a delivery that used
overtime, and cycle time beginning to creep back up (“Sprint #20” and
“Cycle Times”). These are useful limits on the success story: there were
several simultaneous changes, and no evidence that one practice caused the
improvement.

**Alignment and gap.** The emphasis on observed outcomes aligns with shared
evidence-first steering, and turning retrospective observations into work
aligns with correction-driven improvement. The article adds a distinct
team-planning lesson: plan from what the team has actually completed, leave
room for interruptions, and check whether agreed improvements are carried
into the next iteration. It does not establish a universal 20% buffer, a
specific sizing scale, or a recommendation to copy this team's Scrum roles.

**Proposed disposition.** Keep as an off-site case study. Consider shared
planning guidance only if this team-level lesson should shape how agents
help plan delivery across repositories. If promoted, describe the decision
rule and evidence, not the specific ceremonies or numerical buffer.

## Avoid CloudFormation Distress with this One Weird Trick!

[Published 18 July 2017](https://sbg-technology.starsquare.co.uk/2017/07/18/aws-cf-race-condition/).

**Evidence.** A fresh deployment worked, but adding a second event source to
an existing stack failed even after its permission change was reported
complete (“A Little Context” and “The problem”). The post attributes that
to the runtime continuing to use previously issued credentials, based on
investigation with vendor support. It reports a successful deployment
after replacing the role rather than updating it in place (“The Bug” and
“The Workaround”). The article describes a 2017 service behaviour and
workaround, not a verified property of the service today. The visible
download link in the workaround section points to the same template as
the failing example; the download itself was not inspected.

**Alignment and gap.** This independently illustrates the same verification
gap as the [dbt 1.8 update incident](../../../../../docs/posts/2024-05-12-dbt-1.8-breaks-on-update/index.md):
a fresh setup can succeed even when updating existing state fails. It adds
an infrastructure-specific distinction: a control plane reporting success
does not establish that the running service can use the new configuration.
The [Codespaces permissions update](../../../../../docs/posts/2025-06-07-my-year-with-github-codespaces/index.md#example-setup)
is a different example of existing environments keeping an old access
state, not evidence that the services use the same mechanism.

**Proposed disposition.** Use as a supporting example for the approved
intended-outcome and in-place-upgrade guidance. A possible future
clarification is: when changing infrastructure permissions, verify that
the running workload can perform the intended operation after the change,
not just that the configuration update completed. Do not promote the
2017 credential lifetime or role-replacement workaround without current
evidence and a review of the effects of replacement.
