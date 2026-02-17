"""
Project documentation type definitions for create-project scaffolded docs.

Defines SpecModule types for the 5 standard doc types:
- spec: Defines intended behavior, requirements, feature specifications
- decision: Records a choice and rationale (ADR-style)
- note: Exploratory, incomplete, time-bound material
- runbook: Operational "how to" for predictable actions
- reference: Declarative source of truth for stable information

These types validate:
1. Front-matter fields (id, type, purpose, etc.)
2. Document structure (required/optional sections)
3. Cross-document references via `related` field

Usage:
    from spec_check.dsl.project_doc_types import PROJECT_DOC_MODULES
    registry.register_modules(PROJECT_DOC_MODULES)
"""

from spec_check.dsl.models import (
    Cardinality,
    FrontmatterFieldSpec,
    FrontmatterSpec,
    IdentifierSpec,
    Reference,
    SectionSpec,
    SpecModule,
)

# Common front-matter field specs used across all doc types
COMMON_FRONTMATTER_FIELDS = {
    "id": FrontmatterFieldSpec(
        required=True,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
    ),
    "purpose": FrontmatterFieldSpec(required=True),
    "scope": FrontmatterFieldSpec(field_type="array"),
    "non_goals": FrontmatterFieldSpec(field_type="array"),
    "tags": FrontmatterFieldSpec(field_type="array"),
    "related": FrontmatterFieldSpec(field_type="array"),
    "status": FrontmatterFieldSpec(
        enum=["draft", "active", "accepted", "proposed", "deprecated", "superseded", "complete"]
    ),
    "agent_write": FrontmatterFieldSpec(field_type="boolean"),
}


# ============================================================================
# Spec Type - Defines intended behavior
# ============================================================================


class SpecDocModule(SpecModule):
    """
    Specification document type.

    Specs define intended behavior, interfaces, constraints, requirements,
    or feature specifications that guide implementation work. Used for tasks,
    plans, feature specs, and technical contracts.

    Common locations:
    - docs/work/tasks/*/task.md
    - docs/work/tasks/*/plan.md
    - docs/design/features/*.md
    - docs/design/architecture.md
    - docs/ops/data_contracts.md

    Front-matter:
    - type: spec (required)
    - id: kebab-case identifier (required)
    - purpose: 1-2 sentence description (required)
    - status: draft|active|complete|deprecated (optional)

    Common sections:
    - Goal / Context / Purpose (required)
    - Current State (optional)
    - Requirements (optional, with Must/Should/Could subsections)
    - Success Criteria (optional)
    - References / Links (optional)
    """

    name: str = "SpecDoc"
    version: str = "1.0"
    description: str = "Specification document defining intended behavior"

    # Only match via front-matter type — no path-based fallback
    file_pattern: str = r"(?!)"  # never matches by path
    location_pattern: str = r"(?!)"

    # Match by front-matter type
    frontmatter_type_match: str = "spec"

    # ID comes from front-matter, not heading
    identifier: IdentifierSpec = IdentifierSpec(
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
        location="metadata",
        scope="global",
    )

    # Front-matter validation
    frontmatter: FrontmatterSpec = FrontmatterSpec(
        required_fields=["id", "type", "purpose"],
        type_value="spec",
        field_specs=COMMON_FRONTMATTER_FIELDS,
    )

    # Flexible section requirements - specs vary widely
    sections: list[SectionSpec] = [
        # At least one of these purpose-defining sections
        SectionSpec(heading="Goal", heading_level=2, required=False),
        SectionSpec(heading="Context", heading_level=2, required=False),
        SectionSpec(heading="Context / Purpose", heading_level=2, required=False),
        SectionSpec(heading="Purpose", heading_level=2, required=False),
        SectionSpec(heading="Overview", heading_level=2, required=False),
        # Common optional sections
        SectionSpec(heading="Current State", heading_level=2, required=False),
        SectionSpec(heading="Desired End State", heading_level=2, required=False),
        SectionSpec(heading="Requirements", heading_level=2, required=False),
        SectionSpec(heading="Constraints", heading_level=2, required=False),
        SectionSpec(heading="Success Criteria", heading_level=2, required=False),
        SectionSpec(heading="Decisions / Rationale", heading_level=2, required=False),
        SectionSpec(heading="Next Actions", heading_level=2, required=False),
        SectionSpec(heading="References", heading_level=2, required=False),
        SectionSpec(heading="References / Links", heading_level=2, required=False),
        SectionSpec(heading="Change Log", heading_level=2, required=False),
    ]

    references: list[Reference] = [
        Reference(
            name="related",
            source_type="SpecDoc",
            target_type="SpecDoc",
            cardinality=Cardinality(min=0, max=None),
            link_format="path_reference",
            must_exist=False,  # Related docs may be external
        ),
    ]


# ============================================================================
# Decision Type - ADR-style records
# ============================================================================


class DecisionDocModule(SpecModule):
    """
    Decision document type (Architecture Decision Record).

    Decisions record a significant choice and the rationale behind it so it
    can be revisited later. Follows the ADR pattern with context, decision,
    consequences, and alternatives.

    Common locations:
    - docs/design/adr/*.md

    Front-matter:
    - type: decision (required)
    - id: adr-NNNN-title or kebab-case (required)
    - purpose: 1-2 sentence description (required)
    - status: draft|proposed|accepted|deprecated|superseded (optional)
    - created/updated: timestamps (optional)

    Required sections:
    - Status
    - Context
    - Decision
    - Consequences

    Optional sections:
    - Options Considered
    - Alternatives Considered
    - Implementation Notes
    - References
    """

    name: str = "DecisionDoc"
    version: str = "1.0"
    description: str = "Architecture Decision Record"

    # Only match via front-matter type — no path-based fallback
    file_pattern: str = r"(?!)"
    location_pattern: str = r"(?!)"

    frontmatter_type_match: str = "decision"

    identifier: IdentifierSpec = IdentifierSpec(
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
        location="metadata",
        scope="global",
    )

    # Front-matter validation
    frontmatter: FrontmatterSpec = FrontmatterSpec(
        required_fields=["id", "type", "purpose"],
        type_value="decision",
        field_specs=COMMON_FRONTMATTER_FIELDS,
    )

    sections: list[SectionSpec] = [
        # ADR sections - flexible (not strictly required)
        SectionSpec(heading="Status", heading_level=2, required=False),
        SectionSpec(heading="Context", heading_level=2, required=False),
        SectionSpec(heading="Decision", heading_level=2, required=False),
        SectionSpec(heading="Consequences", heading_level=2, required=False),
        SectionSpec(heading="Options Considered", heading_level=2, required=False),
        SectionSpec(heading="Alternatives Considered", heading_level=2, required=False),
        SectionSpec(heading="Implementation Notes", heading_level=2, required=False),
        SectionSpec(heading="References", heading_level=2, required=False),
        SectionSpec(heading="Change Log", heading_level=2, required=False),
    ]

    references: list[Reference] = [
        Reference(
            name="supersedes",
            source_type="DecisionDoc",
            target_type="DecisionDoc",
            cardinality=Cardinality(min=0, max=None),
            link_format="path_reference",
        ),
        Reference(
            name="related",
            source_type="DecisionDoc",
            target_type="SpecDoc",
            cardinality=Cardinality(min=0, max=None),
            link_format="path_reference",
            must_exist=False,
        ),
    ]


# ============================================================================
# Note Type - Exploratory material
# ============================================================================


class NoteDocModule(SpecModule):
    """
    Note document type.

    Notes capture context, research, experiments, meeting notes, or running
    notes that do not fit a formal specification. They are exploratory,
    potentially incomplete, and time-bound.

    Common locations:
    - docs/work/notes/*.md
    - docs/research/*.md
    - docs/research/experiments/*.md

    Front-matter:
    - type: note (required)
    - id: kebab-case identifier (required)
    - purpose: 1-2 sentence description (required)
    - agent_write: true (optional, allows agent edits)

    Flexible structure - notes have minimal required sections.
    Common patterns:
    - Experiment: Hypothesis, Method, Results, Interpretation
    - Meeting: Attendees, Discussion, Action Items
    - Investigation: Context, Findings, Recommendations
    """

    name: str = "NoteDoc"
    version: str = "1.0"
    description: str = "Exploratory note, research, or meeting record"

    # Only match via front-matter type — no path-based fallback
    file_pattern: str = r"(?!)"
    location_pattern: str = r"(?!)"

    frontmatter_type_match: str = "note"

    identifier: IdentifierSpec = IdentifierSpec(
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
        location="metadata",
        scope="global",
    )

    # Front-matter validation
    frontmatter: FrontmatterSpec = FrontmatterSpec(
        required_fields=["id", "type", "purpose"],
        type_value="note",
        field_specs=COMMON_FRONTMATTER_FIELDS,
    )

    # Notes are intentionally flexible - few required sections
    sections: list[SectionSpec] = [
        # Experiment pattern
        SectionSpec(heading="Hypothesis", heading_level=2, required=False),
        SectionSpec(heading="Metrics & Method", heading_level=2, required=False),
        SectionSpec(heading="Results", heading_level=2, required=False),
        SectionSpec(heading="Interpretation", heading_level=2, required=False),
        SectionSpec(heading="Next Steps", heading_level=2, required=False),
        # Investigation/research pattern
        SectionSpec(heading="Context", heading_level=2, required=False),
        SectionSpec(heading="Context / Purpose", heading_level=2, required=False),
        SectionSpec(heading="Current State", heading_level=2, required=False),
        SectionSpec(heading="Findings", heading_level=2, required=False),
        SectionSpec(heading="Recommendations", heading_level=2, required=False),
        SectionSpec(heading="Decisions / Rationale", heading_level=2, required=False),
        SectionSpec(heading="Next Actions", heading_level=2, required=False),
        # Common
        SectionSpec(heading="References", heading_level=2, required=False),
        SectionSpec(heading="References / Links", heading_level=2, required=False),
        SectionSpec(heading="Change Log", heading_level=2, required=False),
    ]

    references: list[Reference] = [
        Reference(
            name="related",
            source_type="NoteDoc",
            target_type="SpecDoc",
            cardinality=Cardinality(min=0, max=None),
            link_format="path_reference",
            must_exist=False,
        ),
    ]


# ============================================================================
# Runbook Type - Operational procedures
# ============================================================================


class RunbookDocModule(SpecModule):
    """
    Runbook document type.

    Runbooks document operational procedures, recovery steps, deployment
    processes, and other on-call guidance. They are "how to" documents for
    predictable, repeatable actions.

    Common locations:
    - docs/ops/runbook.md
    - docs/ops/quality.md
    - docs/ops/*.md

    Front-matter:
    - type: runbook (required)
    - id: kebab-case identifier (required)
    - purpose: 1-2 sentence description (required)

    Common sections:
    - Purpose (what this runbook covers)
    - Prerequisites (what you need before starting)
    - Procedure / Steps (the actual process)
    - Troubleshooting (common issues and fixes)
    - Rollback (how to undo if things go wrong)
    """

    name: str = "RunbookDoc"
    version: str = "1.0"
    description: str = "Operational procedure or runbook"

    # Only match via front-matter type — no path-based fallback
    file_pattern: str = r"(?!)"
    location_pattern: str = r"(?!)"

    frontmatter_type_match: str = "runbook"

    identifier: IdentifierSpec = IdentifierSpec(
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
        location="metadata",
        scope="global",
    )

    # Front-matter validation
    frontmatter: FrontmatterSpec = FrontmatterSpec(
        required_fields=["id", "type", "purpose"],
        type_value="runbook",
        field_specs=COMMON_FRONTMATTER_FIELDS,
    )

    sections: list[SectionSpec] = [
        # Runbook sections are flexible - no strict requirements
        SectionSpec(heading="Purpose", heading_level=2, required=False),
        SectionSpec(heading="Prerequisites", heading_level=2, required=False),
        SectionSpec(heading="Procedure", heading_level=2, required=False),
        SectionSpec(heading="Steps", heading_level=2, required=False),
        SectionSpec(heading="Deployment", heading_level=2, required=False),
        SectionSpec(heading="Recovery", heading_level=2, required=False),
        SectionSpec(heading="Troubleshooting", heading_level=2, required=False),
        SectionSpec(heading="Rollback", heading_level=2, required=False),
        # Quality-focused runbook sections
        SectionSpec(heading="Quality Gates", heading_level=2, required=False),
        SectionSpec(heading="Testing Strategy", heading_level=2, required=False),
        SectionSpec(heading="Monitoring", heading_level=2, required=False),
        # Common
        SectionSpec(heading="References", heading_level=2, required=False),
        SectionSpec(heading="Change Log", heading_level=2, required=False),
    ]

    references: list[Reference] = [
        Reference(
            name="related",
            source_type="RunbookDoc",
            target_type="SpecDoc",
            cardinality=Cardinality(min=0, max=None),
            link_format="path_reference",
            must_exist=False,
        ),
    ]


# ============================================================================
# Reference Type - Stable source of truth
# ============================================================================


class ReferenceDocModule(SpecModule):
    """
    Reference document type.

    Reference documents summarize stable facts, definitions, canonical lists,
    or domain models that are consulted frequently. They are declarative
    sources of truth that change infrequently.

    Common locations:
    - docs/philosophy/vision.md
    - docs/philosophy/principles.md
    - docs/design/identity.md
    - docs/design/design_system.md
    - docs/front-matter.md
    - docs/index.md
    - docs/AGENTS.md

    Front-matter:
    - type: reference (required)
    - id: kebab-case identifier (required)
    - purpose: 1-2 sentence description (required)

    Structure is flexible - reference docs define their own sections
    based on the domain they document.
    """

    name: str = "ReferenceDoc"
    version: str = "1.0"
    description: str = "Reference document - stable source of truth"

    # Only match via front-matter type — no path-based fallback
    file_pattern: str = r"(?!)"
    location_pattern: str = r"(?!)"

    frontmatter_type_match: str = "reference"

    identifier: IdentifierSpec = IdentifierSpec(
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
        location="metadata",
        scope="global",
    )

    # Front-matter validation
    frontmatter: FrontmatterSpec = FrontmatterSpec(
        required_fields=["id", "type", "purpose"],
        type_value="reference",
        field_specs=COMMON_FRONTMATTER_FIELDS,
    )

    # Reference docs are highly variable - no required sections
    sections: list[SectionSpec] = [
        SectionSpec(heading="Purpose", heading_level=2, required=False),
        # Philosophy docs
        SectionSpec(heading="Vision", heading_level=2, required=False),
        SectionSpec(heading="Principles", heading_level=2, required=False),
        SectionSpec(heading="Values", heading_level=2, required=False),
        # Design docs
        SectionSpec(heading="Overview", heading_level=2, required=False),
        SectionSpec(heading="Components", heading_level=2, required=False),
        SectionSpec(heading="Patterns", heading_level=2, required=False),
        SectionSpec(heading="Conventions", heading_level=2, required=False),
        # Index/navigation
        SectionSpec(heading="Quick Start", heading_level=2, required=False),
        SectionSpec(heading="Directory Structure", heading_level=2, required=False),
        # Meta docs
        SectionSpec(heading="Types", heading_level=2, required=False),
        SectionSpec(heading="Examples", heading_level=2, required=False),
        SectionSpec(heading="Schema", heading_level=2, required=False),
    ]

    references: list[Reference] = [
        Reference(
            name="related",
            source_type="ReferenceDoc",
            target_type="ReferenceDoc",
            cardinality=Cardinality(min=0, max=None),
            link_format="path_reference",
            must_exist=False,
        ),
    ]


# ============================================================================
# Registry of Project Doc Types
# ============================================================================

PROJECT_DOC_MODULES = {
    "SpecDoc": SpecDocModule(),
    "DecisionDoc": DecisionDocModule(),
    "NoteDoc": NoteDocModule(),
    "RunbookDoc": RunbookDocModule(),
    "ReferenceDoc": ReferenceDocModule(),
}

__all__ = [
    "PROJECT_DOC_MODULES",
    "SpecDocModule",
    "DecisionDocModule",
    "NoteDocModule",
    "RunbookDocModule",
    "ReferenceDocModule",
]
