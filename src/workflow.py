from typing import List
from langchain_core.language_models.chat_models import BaseChatModel

from src.models import (
    AnalysisContext,
    AgentResult,
    BAAgent,
    RequirementIntakeAgent,
    ClarificationAgent,
    FunctionalRequirementAgent,
    UserStoryAgent,
    RiskAgent,
    FinalBRDAgent,
)
from src.prompts import (
    INTAKE_PROMPT,
    CLARIFICATION_PROMPT,
    FUNCTIONAL_PROMPT,
    USER_STORY_PROMPT,
    RISK_PROMPT,
    FINAL_BRD_PROMPT,
)


class RequirementAnalysisWorkflow:
    """
    Agent workflow using polymorphism.

    Every workflow step is a BAAgent subclass.
    The workflow does not care about the concrete class;
    it only calls agent.analyze(context).
    """

    def __init__(self, llm: BaseChatModel):
        self.agents: List[BAAgent] = [
            RequirementIntakeAgent(llm, INTAKE_PROMPT),
            ClarificationAgent(llm, CLARIFICATION_PROMPT),
            FunctionalRequirementAgent(llm, FUNCTIONAL_PROMPT),
            UserStoryAgent(llm, USER_STORY_PROMPT),
            RiskAgent(llm, RISK_PROMPT),
            FinalBRDAgent(llm, FINAL_BRD_PROMPT),
        ]

    def run(self, requirement_text: str) -> List[AgentResult]:
        if not requirement_text or not requirement_text.strip():
            raise ValueError("Requirement text cannot be empty.")

        context = AnalysisContext(requirement_text=requirement_text.strip())
        results: List[AgentResult] = []

        for agent in self.agents:
            result = agent.analyze(context)
            results.append(result)

            context.previous_output += f"\n\n## {result.name}\n{result.output}"

        return results
