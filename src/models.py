from dataclasses import dataclass
from abc import ABC, abstractmethod
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.language_models.chat_models import BaseChatModel
from src.prompts import SENIOR_BA_SYSTEM_PROMPT


@dataclass
class AnalysisContext:
    requirement_text: str
    previous_output: str = ""


@dataclass
class AgentResult:
    name: str
    output: str


class BAAgent(ABC):
    """Base agent class. Each BA agent follows the same interface."""

    name: str
    prompt: str

    def __init__(self, llm: BaseChatModel):
        self.llm = llm

    @abstractmethod
    def analyze(self, context: AnalysisContext) -> AgentResult:
        """Analyze the requirement and return the agent result."""

    def _run_prompt(self, context: AnalysisContext) -> str:
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", SENIOR_BA_SYSTEM_PROMPT),
                ("human", self.prompt),
            ]
        )

        chain = prompt | self.llm
        response = chain.invoke(
            {
                "requirement_text": context.requirement_text,
                "previous_output": context.previous_output,
            }
        )
        return response.content


class RequirementIntakeAgent(BAAgent):
    name = "Requirement Intake Agent"

    def __init__(self, llm: BaseChatModel, prompt: str):
        super().__init__(llm)
        self.prompt = prompt

    def analyze(self, context: AnalysisContext) -> AgentResult:
        return AgentResult(self.name, self._run_prompt(context))


class ClarificationAgent(BAAgent):
    name = "Clarification Agent"

    def __init__(self, llm: BaseChatModel, prompt: str):
        super().__init__(llm)
        self.prompt = prompt

    def analyze(self, context: AnalysisContext) -> AgentResult:
        return AgentResult(self.name, self._run_prompt(context))


class FunctionalRequirementAgent(BAAgent):
    name = "Functional Requirement Agent"

    def __init__(self, llm: BaseChatModel, prompt: str):
        super().__init__(llm)
        self.prompt = prompt

    def analyze(self, context: AnalysisContext) -> AgentResult:
        return AgentResult(self.name, self._run_prompt(context))


class UserStoryAgent(BAAgent):
    name = "User Story Agent"

    def __init__(self, llm: BaseChatModel, prompt: str):
        super().__init__(llm)
        self.prompt = prompt

    def analyze(self, context: AnalysisContext) -> AgentResult:
        return AgentResult(self.name, self._run_prompt(context))


class RiskAgent(BAAgent):
    name = "Risk and Dependency Agent"

    def __init__(self, llm: BaseChatModel, prompt: str):
        super().__init__(llm)
        self.prompt = prompt

    def analyze(self, context: AnalysisContext) -> AgentResult:
        return AgentResult(self.name, self._run_prompt(context))


class FinalBRDAgent(BAAgent):
    name = "Final BRD Agent"

    def __init__(self, llm: BaseChatModel, prompt: str):
        super().__init__(llm)
        self.prompt = prompt

    def analyze(self, context: AnalysisContext) -> AgentResult:
        return AgentResult(self.name, self._run_prompt(context))
