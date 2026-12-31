# Off-site writing, talks and workshops: expanded review

31 December 2026. This is the expanded review of the public material found
through the [portfolio](../../../../../docs/portfolio/index.md), bylined
publisher pages, the Equal Experts article and event sitemaps, and references
in the blog. See the [pilot](off-site-pilot.md) and
[Sky Betting & Gaming findings](sky-betting-and-gaming.md) for the initial
sources. This is coverage of the identifiable corpus, not proof that all
publications on the internet have been found. Readings are of the published
text, not independent replications; code, benchmarks and demos were not run.

## What this adds

| Lesson | Evidence | Disposition |
|---|---|---|
| Verify effective access from the workload that needs it. | The [CloudFormation article](sky-betting-and-gaming.md#avoid-cloudformation-distress-with-this-one-weird-trick) reports a successful configuration update followed by an access failure in the existing workload. Paul's signed [authorised-view account][authorised-view] separately shows how a narrower, explicitly approved access path supported the actual work. | Added workload-identity verification to shared `session-workflow.md` on the local `agent-knowledge` branch (`cf2f1e9`). No recommendation to reuse the 2017 workaround. |
| Separate development evidence from a final evaluation that did not influence decisions. | The [feature-selection notebook][kaggle] ends by recognising that choosing features using all the data can contaminate the assessment. The [ML slides][ml-slides], in “How Do They Do?”, distinguish the undetermined evaluation basis of the historical figures from representative held-out data, and extend that distinction to agent tasks in the December 2026 notes. | **Candidate** for an on-demand evaluation reference: “If you use an evaluation set to choose or tune an approach, don't present its results as independent validation. Reserve representative unseen cases for the final outcome check.” No shared change yet. The rule is scoped to claims of generalisation, not routine regression suites. |
| Define what would justify deployment before optimising a model. | The co-authored [MLOps baseline chapter][ml-baseline] starts from the existing process and sets a worthwhile outcome threshold with stakeholders. The [monitoring chapter][ml-monitor] distinguishes prediction effectiveness from service health. The [ML slides][ml-slides] distinguish the cost of a wrong choice from confidence alone. | Extends outcome-based validation: for an ML or agent feature, agree a baseline, an outcome worth improving, and what to measure after release. Candidate for a technical reference only if wanted. The baseline chapter's signed experience report is by another contributor. |
| Prove the end-to-end hand-off before investing in richer internals. | [Data Pipelines practices][pipe-practices] start with a thin path and observe input and output at each stage. The [MLOps walking skeleton][ml-steel] exercises the consumer path with a stub before the model is ready. | Corroborates shared simplicity, evidence-first diagnostics and consumer-facing verification. A useful example, not a requirement for feature flags or stubs on every task. |
| Put reuse at the boundary where it is needed. | [Warehouse tips][warehouse] start with pushdown and named SQL, while the UDF sequence moves from [environment-local hooks][udf-test] to [compile-time macros under a platform constraint][athena-macros] to [graph-managed functions][udf-nirvana] as dependencies grow. [Crucible][crucible] makes a similar distinction between testing a template representation and the resulting deployable format. | Useful data-engineering reference or reading path, not another shared framework rule. Keep current adapter and warehouse capability claims out until verified. The 2024 Equal Experts article and the on-site UDF walkthrough describe the same approach, not two independent successes. |
| Do not mistake a schedule, deployment or activity count for a useful result. | [Five more pipeline practices][five-practices] includes checking what actually moves through a pipeline, not just completion. The [Agile case study](sky-betting-and-gaming.md#fixing-agile-in-international-data-engineering) values predictable delivery, not maximum occupancy. The [John Lewis case study][john-lewis] reports measured rollout and continued live experimentation, but credits the team rather than Paul as author. | Strong corroboration, not evidence for a universal threshold or a personal delivery mandate. Keep team commitments, client results and personal authorship distinct. |

## Source ledger

| Source | Attribution and coverage | Specific evidence or limitation |
|---|---|---|
| [Data Pipelines playbook][pipe], [chapter index][pipe-index] | Lead co-author per [credits][pipe-credits]; all nine indexed Markdown pages reviewed, including overview, definitions, users, platform, benefits, principles, practices, pitfalls and credits. | Practices distinguish stage-level observability, deterministic steps, and fast versus boundary-spanning checks. The signed authorised-view account is attributable separately. Other chapters are collective writing. |
| [MLOps playbook][ml], [chapter index][ml-index] | One of nine main authors per [credits][ml-credits]; all 35 indexed Markdown pages reviewed (overview and definitions 3, principles 7, practices 13, explore 1, pitfalls 10, credits 1). | Uses a simple baseline, early integration, versioned models, validation through the lifecycle and planned production evidence. Retraining can create a new candidate even when the code does not change. Individual chapter authorship is not established by the general credit. |
| [Five more practices for a successful data pipeline project][five-practices], 2021 | Bylined article; body reviewed. | “Practices Seven–Eleven”: observe payloads, start data modelling and reference data with actual use cases, separate orchestration where justified, and layer cheap feedback with tests closer to real data. Treat controls on production data as context-specific. This article draws from the playbook, so do not double-count it. |
| [Data tips: the data warehouse][warehouse], 2021 | Bylined article; body through bonus tip reviewed. | “Use your data warehouse effectively” and Tips 2–9 connect pushdown, inspectable SQL, stable views, testing and opportunity cost. A view is an option, not proof of efficient execution: that matters in the later on-site CDC window-function case. |
| [From software engineering to data engineering][ee-interview], 2021 | Written by Cláudio Diniz; Paul's interview responses reviewed. | Positions data engineering around helping people use data, retaining software engineering practices, and looking for existing tools before building. Treat the Data Mesh comments as interest reported in 2021, not universal architecture policy. |
| [Testing and deploying UDFs with dbt][udf-test], 2022 | Bylined article; body reviewed. | Sections on defining and testing UDFs deploy and test in the target schema instead of accidentally calling production. The article points to the later model-based approach. |
| [Can dbt macros replace UDFs in AWS Athena?][athena-macros], 2023 | Bylined article; body reviewed. | “Macros v UDFs” and the summary distinguish compiled substitution from a deployed warehouse API, including typing, scope and operator precedence. The simple `!=` test shown would also miss a mismatch involving a SQL `NULL`; a reported pass doesn't establish null handling. The example uses DuckDB, not a verified current Athena run. |
| [UDF Nirvana?][udf-nirvana], 2024 | Bylined article; body reviewed. | Motivates replacing a startup hook with explicit graph dependencies. A published build reports the dependency subset and its tests; the article calls the reusable package experimental. |
| Equal Experts July 2024 dbt security advisory | Byline and date confirmed, and only the mitigation section reviewed. | Defensive guidance on trusted packages, version-specific mitigations, dependency monitoring, least privilege and limiting outbound data transfer. The reproduction was outside scope. This is distinct from the November 2024 advisory account in the blog. |
| [This machine learning business][ml-slides], 2020 with dated 2026 revisions | Speaker confirmed by the [August 5 event][ml-event] and [August 26 ANZ event][ml-event-anz]; full visible slide text and presenter captions reviewed. No recording located on either event page. | “How Do They Do?”, “Music Recommender”, “Cancer Screener” and “Care Needed”: representative evaluation, different costs of errors and context-specific safeguards. Attribute the agent examples to the December 2026 slide revisions, not to the original recording. |
| [Introduction to AWS Lambda][lambda], 2016 | Presenter identified by the deck and portfolio; slide text and presenter notes read. | “Latency”, “Testing in the Cloud”, and “CloudWatch in Practice” separate cold and warm behaviour, representative events and operational observation. Timings are informal; runtimes, pricing, retries and limits are historical. The live demonstrations were not watched. |
| [A Functional Machine Learning Classifier][knn-slides] and [kNN dojo][knn] | Signed slides and README reviewed; implementation and exercises not run. | The slides distinguish test/train split and k-fold validation. The README uses “leave-one-out” for an explanation of ordinary k-fold and uses `k` for both neighbour count and folds. Verify the event date before changing the portfolio date; a repository commit or copyright date is not an event date. |
| [Intro to Feature Selection][kaggle], 2018 | Public notebook export reviewed (all 23 cells); the intro identifies the workshop and connects it to the kNN slides. | Final cells distinguish visual demonstration from independent assessment and disclose the author's correction about feature selection. No performance numbers were independently reproduced. |
| [Crucible][crucible] | Author's project README reviewed, not a codebase or compatibility audit. | “Testing a Resource Type” and encoding examples distinguish the Clojure representation from the generated CloudFormation shape; neither proves provisioning or runtime behaviour. |
| [The art of cloud search][john-lewis] | Publisher case study for a portfolio engagement; not bylined as Paul's writing. Body reviewed as context. | “Peak 2018 at 1%”, “Peak 2019 at 100%” and results connect small rollout, fallback and measured outcomes. Business numbers are reported/estimated team outcomes, not individually attributed results or causal proof. |
| [Tracking of physical locations][patent] | Public bibliographic record and abstract inspected; names Paul as co-inventor. Not a full patent/claim analysis or personal steering. | The portfolio's 2011 date is the priority year; the linked application publication is 2014. Inventorship does not establish sole authorship or adoption. |
| [Pattern recognition in computer system events][thesis] | Existing portfolio dissertation entry; publisher's PDF did not resolve in the web tool and timed out on a direct check. | Not reviewed. Obtain an author copy or a verified institutional replacement. |
| Dunnhumby Scala and streaming-demo articles | Both publisher pages returned HTTP 403 in the [pilot](off-site-pilot.md). | The Scala on-site counterpart is not a substitute for checking the off-site additions; no content evidence yet for the separate demo article. |
| Site-linked walkthrough videos | [Codespaces one year][video-codespaces], [Codespaces initial trial][video-trial], [automated laptop install][video-laptop], [AWS WorkSpaces][video-workspaces] and [dbt template][video-dbt] were checked through their public watch URLs. All returned sign-in-required player responses without available captions. | Blog context only; none watched or timed. The WorkSpaces link is a lead to a possible series, not an inventory of its episodes. No gated player was bypassed. |
| Equal Experts author archive | The old author URL redirects to the generic blog. Publisher search did not return an author list, and the sitemap and byline checks were targeted, not a crawl of every post. | The live bylined articles, interview, credited playbooks and event page are replacements for specific portfolio items. The generic blog is not a replacement author archive. |

The next evidence needed to expand coverage is the two Dunnhumby texts,
the dissertation, and captions, transcripts or timestamped author notes
for the known recordings. Also useful would be an author-provided list of
former publisher URLs or a channel/playlist index; it would let the next
pass distinguish your material from similarly named works and third-party
recommendations without treating search results as a complete corpus.

[authorised-view]: https://playbooks.equalexperts.com/data-pipeline/is-a-data-pipeline-a-platform
[kaggle]: https://www.kaggle.com/code/paulbrabban/intro-to-feature-selection
[ml-slides]: https://brabster.github.io/talk-ml-intro/
[ml-baseline]: https://playbooks.equalexperts.com/mlops-playbook/practices/business-impact-is-more-than-just-accuracy-understand-your-baseline
[ml-monitor]: https://playbooks.equalexperts.com/mlops-playbook/practices/regularly-monitor-your-model-in-production
[ml-steel]: https://playbooks.equalexperts.com/mlops-playbook/practices/create-a-walking-skeleton-steel-thread
[pipe-practices]: https://playbooks.equalexperts.com/data-pipeline/practices
[warehouse]: https://www.equalexperts.com/blog/our-thinking/data-tips-the-data-warehouse/
[udf-test]: https://www.equalexperts.com/blog/our-thinking/testing-and-deploying-udfs-with-dbt/
[athena-macros]: https://www.equalexperts.com/blog/tech-focus/macros-vs-udfs-in-dbt-aws-athena/
[udf-nirvana]: https://www.equalexperts.com/blog/tech-focus/udf-nirvana-a-new-way-to-integrate-udfs-into-the-dbt-ecosystem/
[crucible]: https://github.com/brabster/crucible
[five-practices]: https://www.equalexperts.com/blog/our-thinking/five-more-practices-that-will-ensure-a-successful-data-pipeline-project/
[john-lewis]: https://www.equalexperts.com/case-study/the-art-of-cloud-search-how-john-lewis-partners-led-the-way/
[pipe]: https://playbooks.equalexperts.com/data-pipeline
[pipe-index]: https://playbooks.equalexperts.com/data-pipeline/llms.txt
[pipe-credits]: https://playbooks.equalexperts.com/data-pipeline/contributors
[ml]: https://playbooks.equalexperts.com/mlops-playbook
[ml-index]: https://playbooks.equalexperts.com/mlops-playbook/llms.txt
[ml-credits]: https://playbooks.equalexperts.com/mlops-playbook/contributors
[ee-interview]: https://www.equalexperts.com/blog/tech-focus/from-software-engineering-to-data-engineering-with-paul-brabban/
[ml-event]: https://www.equalexperts.com/blog/events/summer-series-this-machine-learning-business/
[ml-event-anz]: https://www.equalexperts.com/blog/events/ee-anz-this-machine-learning-business/
[lambda]: https://brabster.github.io/talk-awslambda-intro/presentation/index.html
[knn-slides]: https://defshef.github.io/dojo-knn/presentation/build/
[knn]: https://github.com/defshef/dojo-knn
[patent]: https://patents.google.com/patent/US20140051463
[thesis]: https://studentnet.cs.manchester.ac.uk/resources/library/thesis_abstracts/MSc12/FullText/Brabban-Paul-fulltext.pdf
[video-codespaces]: https://www.youtube.com/watch?v=4sDDyr3Uhak
[video-trial]: https://www.youtube.com/watch?v=88sPBtJp6gA
[video-laptop]: https://www.youtube.com/watch?v=CyuGg4F850g
[video-workspaces]: https://www.youtube.com/watch?v=rf8moSkS0U4
[video-dbt]: https://www.youtube.com/watch?v=KQg6D0Mkyks
