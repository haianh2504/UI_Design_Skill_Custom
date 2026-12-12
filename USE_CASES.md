# UI Design and Frontend Skill — Use Case Inventory

Status: Phase 0 use cases, Phase 1 intake rules, and Phase 2 visual knowledge are approved within the documented scope: the workflow and research principles, source register and layout/style guidance, six concept-only palette recipes, palette-axis guidance, and inspected candidate examples. These references do not approve a global visual preference or implementation-ready palette. Phase 3 has an updated description in `README.md`. Phase 4 `ui-design/SKILL.md` v1 was approved, then extended with detailed context packages and React/TypeScript component guidance; structural validation passes, but installed end-to-end behavior is not yet verified. Phase 5 progressive-disclosure audit is complete. Phase 6 metadata and project-level installation are in place; discovery and invocation checks require a new Codex thread.

## Context the skill must use

The owner defines context as two complementary sources:

1. **Project context:** UI-specific documents derived from source documents such as `README.md`, BRD/PRD, `use_cases.md`, `api_contract.md`, and `seed_data.md`.
2. **Design context:** references, design knowledge, and established UI patterns/formats that help agents make grounded visual decisions.

The skill should help carry this context through planning, agent handoffs, implementation, and review.

## Use cases

Frequency is recorded as **occasional overall**, as stated by the owner; frequency is not tracked separately for each use case. The owner assigned each use case a priority score on a 10-point scale. Sample prompts below are draft phrasings based on examples the owner confirmed as representative; they are not claimed as verbatim historical prompts.

| # | Group | Sample request (draft) | Inputs available | Expected output | Priority (/10) |
|---|---|---|---|---|---|
| 1 | Project analysis | “Rà soát các tài liệu hiện tại, tìm mâu thuẫn ảnh hưởng tới frontend và đề xuất 3 hướng xử lý hiệu quả nhất.” | Project source documents | Evidence-linked conflict list, impact, and three actionable resolution paths | 10/10 |
| 2 | UI context and documentation generation | “Đọc README, PRD, use cases, API contract và seed data rồi tạo bộ tài liệu chi tiết để xây frontend/UI/UX.” | README, BRD/PRD, use cases, API contract, seed data, existing frontend and UI docs | Create/update `README_UI.md` plus detailed per-page files in `ui_layout_spec/`, per-component design specifications in `UI_COMPONENTS_SPEC/`, and per-milestone files in `roadmap_frontend_implementation/` for a broad build; trace requirements through UI/API/data and use real seed examples | 10/10 |
| 3 | Design direction | “Dựa trên project context và design references, đề xuất hướng UI phù hợp về typography, type sizes, colors, whitespace, layout và motion; tránh giao diện chung chung.” | UI context, repository/source, available references; owner may have no prior visual direction | Context-grounded design direction with rationale and referenced patterns; no unsupported project facts | 9/10 |
| 4 | Prototype gate | “Trước khi code, đề xuất ít nhất 5 hướng layout + components bằng wireframe trung tính; sau khi tôi chọn, đưa mọi bảng màu phù hợp trên đúng layout đó.” | Project context and design context | At least five structurally distinct layout/component options first; pause for selection, then every viable topic-fit palette applied to the chosen structure (normally six or more, no arbitrary cap); pause again before implementation. If fewer than six pass, show all and explain constraints. Do not manufacture duplicates; small requested tweaks can proceed directly | 8/10 |
| 5 | Frontend implementation | “Dùng phương án đã duyệt và UI context để guide agents triển khai frontend cho dự án.” | Existing frontend repository, approved prototype/direction, project context | Implemented frontend aligned with existing stack, product flows, API contract, responsive needs, and approved direction | 10/10 |
| 6 | Agent continuity | “Tạo context/handoff để các agents bám cùng tài liệu và tiếp tục công việc nhất quán; dùng scripts/commands khi chúng giúp quy trình đáng tin cậy hơn.” | Source docs, generated UI context, repository, implementation plan | Reusable agent-ready context and a practical handoff/workflow; scripts only where they materially improve repeatability | 9/10 |
| 7 | Existing UI redesign | “Dựa vào context và reference này, thiết kế lại layout/cards hiện có trước khi sửa code.” | Current screenshot/source, project context, a visual or written reference | Redesign options that preserve project needs and explain relevant layout/card choices; obtain approval before substantial implementation | 7/10 |
| 8 | Component design | “Thiết kế hoặc cải tiến các component quan trọng như icons, form, navigation, buttons và cards theo context dự án.” | Existing UI/source, project context, design references | Detailed component anatomy, visual hierarchy, variants, interactions, states, responsive/accessibility, and real-page composition; when choices are materially open, present at least five layout/component options, wait for selection, then every viable palette study (normally six or more, no cap) if color remains open | 7/10 |
| 9 | Frontend audit | “Audit frontend xem design, cấu trúc, khả năng mở rộng, vận hành và SEO đã ổn chưa; nêu vấn đề và 3 hướng xử lý.” | Frontend source/build plus relevant project documents | Findings tied to evidence and three resolution paths; audit-only requests produce a report and wait for the owner's choice before editing | 9/10 |
| 10 | Post-build self-review | “Tự review phần frontend vừa làm dựa trên context, sửa vấn đề trong phạm vi task và kiểm chứng lại bằng các cách phù hợp.” | Code changes, approved context, available build/browser/check tools | Self-review of design and implementation; fix in-scope defects and report what was actually checked and what remains unverified | 10/10 |

## Approved MVP

1. **Analyze source documents and produce UI context files** (use cases 1–2). Good output identifies conflicts with source evidence, proposes three resolutions, creates or updates applicable frontend-specific documents, maps requirements through routes/UI states/API/data, uses seed records instead of unnecessary mock data, and marks unresolved gaps rather than inventing facts.
2. **Show visual options before substantial coding** (use cases 3–4). Good output first presents at least five structurally different, context-grounded layout/component options in neutral artifacts and waits for selection; it then presents every viable topic-fit palette on that same structure (normally six or more, with no arbitrary cap) and waits again before implementation. If fewer than six pass fit, distinctness, role, and contrast checks, show all that pass and explain why. If project constraints settle a stage, identify it and continue with the open decision.
3. **Guide frontend implementation with agent continuity** (use cases 5–6). Good output keeps agents aligned to approved UI context, source contracts, and the selected direction, with scripts only for concrete repeatable work.
4. **Improve existing UI and core components** (use cases 7–8). Good output responds to the supplied context/reference, improves the requested hierarchy/layout, and covers the relevant states of icons, forms, navigation, buttons, or cards.
5. **Audit and self-review frontend work** (use cases 9–10). Good output separates an audit report from an implementation task; audits propose three paths and wait, while build-task self-review fixes in-scope problems and reports verifiable evidence, including SEO checks where applicable.

## Approved out-of-scope boundary

- Do not implement backend behavior or change API contracts, database schemas, or seed data. The skill may inspect these sources and report frontend-relevant conflicts.
- Do not deploy, publish, or change hosting/production configuration.
- Do not turn the skill into a general-purpose auditor for unrelated non-frontend areas of a project.

## Phase 0 checklist

- [x] At least 10 grouped candidate use cases are documented.
- [x] A 5-item MVP proposal includes a good-output definition for each item.
- [x] The owner approves the MVP and explicit out-of-scope list.
- [x] The owner confirms there are no additional use cases to add at this time.
- [x] Per-use-case priority scores are recorded on the owner's 10-point scale; frequency remains overall only.
- [x] The owner approves this inventory; Phase 0 is complete.
