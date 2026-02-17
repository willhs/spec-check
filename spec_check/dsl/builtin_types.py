"""
Built-in specification type definitions.

This module provides two sets of type definitions:

1. Layer-specific types (spec-driven development):
   - Job: Jobs-to-be-Done specifications (top layer)
   - Requirement: Technical requirements that address Jobs (middle layer)
   - ADR: Architecture Decision Records (bottom layer)

2. Project documentation types (create-project scaffold):
   - SpecDoc: Specifications defining intended behavior
   - DecisionDoc: Architecture Decision Records
   - NoteDoc: Exploratory notes and research
   - RunbookDoc: Operational procedures
   - ReferenceDoc: Stable reference documentation
"""

from spec_check.dsl.layers import (
    AcceptanceCriterion,
    ArchitectureDecisionModule,
    JobModule,
    PrinciplesModule,
    RequirementModule,
    SpecificationModule,
    TechnicalNoteModule,
)
from spec_check.dsl.project_doc_types import (
    DecisionDocModule,
    NoteDocModule,
    ReferenceDocModule,
    RunbookDocModule,
    SpecDocModule,
)

# ============================================================================
# Registry of Built-in Types
# ============================================================================

# Layer-specific module types (spec-driven development)
LAYER_MODULES = {
    "Job": JobModule(),
    "Requirement": RequirementModule(),
    "ADR": ArchitectureDecisionModule(),
    "Specification": SpecificationModule(),
    "Principles": PrinciplesModule(),
    "TechnicalNote": TechnicalNoteModule(),
}

# Project documentation types (create-project scaffold)
# Ordered from most specific to least specific path patterns
PROJECT_DOC_MODULES = {
    "DecisionDoc": DecisionDocModule(),  # docs/design/adr/ (most specific)
    "RunbookDoc": RunbookDocModule(),  # docs/ops/
    "NoteDoc": NoteDocModule(),  # docs/(work/notes|research)/
    "ReferenceDoc": ReferenceDocModule(),  # docs/(philosophy|design|meta)/
    "SpecDoc": SpecDocModule(),  # docs/(work/tasks|design/) - broadest
}

# Combined builtin modules (both sets available)
BUILTIN_MODULES = {**LAYER_MODULES, **PROJECT_DOC_MODULES}

# Export built-in class types
BUILTIN_CLASSES = {
    "AcceptanceCriterion": AcceptanceCriterion(),
}

__all__ = [
    "BUILTIN_MODULES",
    "BUILTIN_CLASSES",
    "LAYER_MODULES",
    "PROJECT_DOC_MODULES",
    # Layer types
    "JobModule",
    "RequirementModule",
    "ArchitectureDecisionModule",
    "SpecificationModule",
    "PrinciplesModule",
    "TechnicalNoteModule",
    "AcceptanceCriterion",
    # Project doc types
    "SpecDocModule",
    "DecisionDocModule",
    "NoteDocModule",
    "RunbookDocModule",
    "ReferenceDocModule",
]
