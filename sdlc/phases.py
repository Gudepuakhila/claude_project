from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = ROOT / "artifacts"
DOCS_DIR = ARTIFACTS_DIR / "docs"
STATUS_FILE = DOCS_DIR / "sdlc-status.json"
REPORT_FILE = ARTIFACTS_DIR / "sdlc-report.html"
TEST_RESULTS_DIR = ARTIFACTS_DIR / "test-results"


@dataclass(frozen=True)
class Phase:
    id: int
    key: str
    name: str
    description: str
    required_artifacts: tuple[str, ...]


PHASES: tuple[Phase, ...] = (
    Phase(0, "jira_intake", "Jira Intake",
          "Connect to Jira and read the user story.",
          ("artifacts/docs/00-jira-story.md", "artifacts/docs/jira-story.json")),
    Phase(1, "requirements", "Requirements",
          "Clarify and capture functional and non-functional requirements.",
          ("artifacts/docs/01-requirements.md",)),
    Phase(2, "architecture", "Architecture",
          "Propose components, technology choices and data flow.",
          ("artifacts/docs/02-architecture.md",)),
    Phase(3, "design_review", "Design Review",
          "Senior-reviewer style risk and gap analysis of the architecture.",
          ("artifacts/docs/03-design-review.md",)),
    Phase(4, "implementation_planning", "Implementation Planning",
          "Prioritised, dependency-ordered task breakdown.",
          ("artifacts/docs/04-impl-plan.md",)),
    Phase(5, "implementation", "Implementation",
          "Implement the approved plan with unit tests.",
          ("artifacts/docs/05-implementation-summary.md",)),
    Phase(6, "code_review", "Code Review",
          "Structured peer review against the review checklist.",
          ("artifacts/docs/06-code-review.md",)),
    Phase(7, "verification", "Verification",
          "Run unit and integration tests and check document quality.",
          ("artifacts/docs/07-verification-report.md",)),
    Phase(8, "manual_test_cases", "Manual Test Cases",
          "Generate manual test cases traced to acceptance criteria.",
          ("artifacts/docs/08-manual-test-cases.md",)),
    Phase(9, "automation_scripts", "Automation Scripts (Playwright + Python)",
          "Generate and run Playwright pytest automation for the manual test cases.",
          ("artifacts/docs/09-automation-report.md",)),
    Phase(10, "pull_request", "Pull Request",
           "Create the PR with summary, changes, test evidence, limitations and checklist.",
           ("artifacts/docs/10-pr-description.md", "CHANGELOG.md")),
)

LAST_PHASE_ID = PHASES[-1].id


def get_phase(phase_id: int) -> Phase:
    for phase in PHASES:
        if phase.id == phase_id:
            return phase
    raise ValueError(f"Unknown phase id {phase_id}. Valid ids: 0-{LAST_PHASE_ID}")
