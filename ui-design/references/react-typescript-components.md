Open this file when designing, specifying, or implementing reusable components in a React and TypeScript project; use the repository's actual stack and design sources to produce polished, consistent, accessible components.

# React and TypeScript Component Design

## Start from project evidence

Before proposing or coding a component, inspect the current project:

- `package.json` and lockfile for the React, TypeScript, styling, icon, animation, and component-library versions already in use.
- `tsconfig.json`, lint/format configuration, route structure, and existing component conventions.
- Theme files, CSS variables, design tokens, typography, spacing, color roles, and shared primitives.
- Existing components that solve the same or a neighboring problem, plus their call sites and rendered states.
- Product documents, API types/contracts, seed data, and approved screenshots/references for the component's purpose, content, and behavior.

Use product/use-case/API sources to establish behavior and data; use the project's design system and existing UI to establish consistency; use owner-selected visual references to inform presentation. A screenshot or reference may show appearance, but does not establish undocumented product behavior. Label existing rules, derived constraints, and proposed design choices separately.

Do not add a component library, styling package, icon set, or animation dependency just to make a component look polished. Reuse installed tools and assets. If the project has no usable design system, propose a small, coherent set of visual foundations for review before making a large set of components depend on them.

## Decide whether to use shadcn/ui, Radix, or another primitive system

- Treat supplied, detailed, and approved component visuals/design rules as the visual source of truth. If such a spec exists, implement to it rather than adopting shadcn's default appearance. Radix or Base UI primitives may still provide behavior underneath when they fit the stack and preserve the specified visuals and interaction.
- If the project already uses shadcn/ui, Radix, Base UI, or another component system, inspect its installed version, local source, `components.json`, theme, and composition conventions first. Extend that system; do not migrate or mix primitive systems just to follow a trend.
- When the project lacks detailed component visuals and has no suitable existing system, consider shadcn/ui as a styled foundation if editable source code, theming, and fast composition fit the project's stack. Its code is added into the project and can be customized; its defaults are a starting point, not a finished product identity. Adapt semantic tokens, typography, layout, content density, and component composition to the product.
- Radix Primitives provide unstyled behavior primitives and accessibility-oriented semantics, keyboard interaction, and focus management. They help build custom components but do not provide the visual design system by themselves; the project still needs to specify and style the components.
- Choose the underlying primitive library deliberately for a new project. As of the shadcn/ui July 2026 documentation, Base UI is the default for new shadcn projects and Radix remains supported. Verify current docs when making a new-project recommendation, and inspect the project's actual `components.json` and dependencies instead of assuming which primitive it uses.
- Do not install a library, run a component CLI, or add an MCP/registry connection unless implementation is requested and the addition fits the project's constraints. Before using a third-party registry item, inspect its source, license, dependencies, accessibility behavior, and compatibility with the installed stack.

## Design a component that feels intentional

Begin with the component's user goal, information, and action. Decide what should attract attention first, what belongs together, and which content must remain readable at different sizes. Use the project's typography, spacing, surface, border, color, and icon roles consistently; avoid adding decoration that does not clarify hierarchy, meaning, brand, or interaction.

For a new shared component or a substantial visual redesign, apply the skill's controlling direction-gate test. Reusing established components and documented patterns does not trigger the gate by itself. If structural choices remain open, present at least five materially distinct layout/component arrangements first in grayscale or low-color, then wait for the owner's selection. Only after selection, present every viable topic-fit palette study on that selected structure—normally six or more, with no arbitrary cap—if color remains open, and wait again before substantial implementation. Existing system/brand rules may fix either stage; say which stage is settled. If fewer than six palettes pass the project-fit and contrast checks, show all that pass and explain why others were excluded. Never manufacture duplicates. Small, explicitly requested refinements can proceed directly.

Show the component in realistic page context as well as in isolation. Use actual project content and representative seed data when available. Review the full component family together so variants and states look related without becoming indistinguishable. Do not assume that adding shadows, gradients, rounded cards, or more colors makes a component better.

## Component specification before implementation

For each relevant component, record in `UI_COMPONENTS_SPEC/components/<component>.md`:

- Purpose, intended users, content, and when to use or avoid it.
- Anatomy and hierarchy: named regions, labels, actions, icons, and content order.
- Variants and sizes grounded in project use cases, with differences in behavior as well as appearance.
- Interaction contract: trigger, keyboard and pointer behavior, resulting state, and feedback.
- A state matrix for applicable states and relevant combinations, following [visual-language.md#component-states](visual-language.md#component-states): trigger; visual treatment for applicable or changed foreground/background/border/icon/focus/elevation properties; token provenance; required non-colour cue; and transition intent. Mark unchanged or inapplicable properties; keep hover, focus-visible, pressed, and selected distinct.
- Responsive behavior, accessibility semantics, focus behavior, and reduced-motion end state. Do not invent duration, easing, or choreography unless specified by an existing project token or an approved motion spec.
- Data/prop needs, examples in a real page, source evidence, decisions, and unresolved questions.

Keep foundations (type roles, color roles, spacing, surfaces, borders, focus, elevation, icon style, motion) in `UI_COMPONENTS_SPEC/foundations.md`. Mark every value as source-backed, owner-approved, or proposed. Do not duplicate the project's full design system when a source file already owns it; link to that source.

## Implement within the existing React and TypeScript system

- Follow the project's actual file organization, export style, styling method, naming, and component-library conventions. Do not impose a generic folder architecture.
- Reuse existing semantic primitives and tokens. Prefer the smallest reusable component boundary that reflects a real repeated need; avoid both copy/pasted UI and speculative over-generalization.
- Type props from the actual use cases and data contracts. Reuse generated/API domain types when appropriate; do not recreate or weaken them. Avoid `any`, unjustified type assertions, and boolean prop combinations that permit contradictory states. Use discriminated unions only when the component truly has mutually exclusive modes.
- Keep state ownership clear. Follow the surrounding project convention for controlled/uncontrolled inputs and for separating data fetching from presentation. Do not hide API behavior inside a visual component when the existing architecture keeps it outside.
- Use semantic HTML or the installed accessible primitives. Preserve native keyboard behavior, accessible names, labels, roles, states, and focus management. A visual treatment must not remove a control's meaning or operation.
- Include the project's real content shape and a typed usage example in the requested stack. Do not invent backend fields or generate fake records when representative seed/API data is available.
- Implement relevant states and variants as specified, including empty, loading, and error feedback when the actual flow needs them. Use the existing project approach for classes, variants, CSS modules, utility classes, or styling props.

## Review the rendered result

When implementation is requested and authorized, review the component in its real page context and at relevant responsive sizes. Exercise its meaningful keyboard and pointer states where possible. Check hierarchy, alignment, text wrapping, hit area, focus, contrast, overflow, and integration with neighboring components. Report which source files and rendered states were inspected; do not claim visual or interaction verification that did not happen.
