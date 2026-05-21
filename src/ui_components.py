from abc import ABC, abstractmethod
import streamlit as st


class UIComponent(ABC):
    """Base UI component. Demonstrates polymorphism in the UI layer."""

    @abstractmethod
    def render(self) -> None:
        pass


class HeroComponent(UIComponent):
    def __init__(self, eyebrow: str, title: str, subtitle: str):
        self.eyebrow = eyebrow
        self.title = title
        self.subtitle = subtitle

    def render(self) -> None:
        st.markdown(
            f'''
            <div class="premium-shell">
                <div class="eyebrow">✦ {self.eyebrow}</div>
                <div class="hero-title">{self.title}</div>
                <div class="hero-subtitle">{self.subtitle}</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )


class MetricComponent(UIComponent):
    def __init__(self, title: str, value: str, help_text: str):
        self.title = title
        self.value = value
        self.help_text = help_text

    def render(self) -> None:
        st.markdown(
            f'''
            <div class="metric-card">
                <div class="metric-label">{self.title}</div>
                <div class="metric-value">{self.value}</div>
                <div class="metric-label">{self.help_text}</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )


class FeatureCardComponent(UIComponent):
    def __init__(self, icon: str, title: str, description: str):
        self.icon = icon
        self.title = title
        self.description = description

    def render(self) -> None:
        st.markdown(
            f'''
            <div class="feature-card">
                <div class="icon-bubble">{self.icon}</div>
                <div class="feature-title">{self.title}</div>
                <div class="muted">{self.description}</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )


class StepCardComponent(UIComponent):
    def __init__(self, step: str, title: str, description: str):
        self.step = step
        self.title = title
        self.description = description

    def render(self) -> None:
        st.markdown(
            f'''
            <div class="step-card">
                <div class="status-chip">{self.step}</div>
                <div style="height:12px"></div>
                <div class="step-title">{self.title}</div>
                <div class="muted">{self.description}</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )


class ResultCardComponent(UIComponent):
    def __init__(self, title: str, body: str):
        self.title = title
        self.body = body

    def render(self) -> None:
        st.markdown(
            f'''
            <div class="ba-card">
                <h3>{self.title}</h3>
            </div>
            ''',
            unsafe_allow_html=True,
        )
        st.markdown(self.body)


def render_metrics() -> None:
    cols = st.columns(3)
    metrics = [
        MetricComponent("Workflow", "6 Stages", "From raw notes to final BA report"),
        MetricComponent("Output", "BRD Ready", "Structured requirement analysis artifacts"),
        MetricComponent("Design", "Premium Light", "Clean SaaS-style business UI"),
    ]

    for col, metric in zip(cols, metrics):
        with col:
            metric.render()


def render_dashboard_features() -> None:
    features = [
        FeatureCardComponent("🧭", "Guided BA Thinking", "Helps a junior BA understand business context, scope, assumptions, and missing information."),
        FeatureCardComponent("🧩", "Requirement Structuring", "Converts unclear stakeholder notes into functional requirements, business rules, and user stories."),
        FeatureCardComponent("✅", "Acceptance Criteria", "Creates testable Given / When / Then acceptance criteria for delivery teams."),
        FeatureCardComponent("⚠️", "Risk View", "Highlights dependencies, open decisions, edge cases, and possible out-of-scope items."),
    ]
    cols = st.columns(4)
    for col, feature in zip(cols, features):
        with col:
            feature.render()


def render_workflow_steps() -> None:
    steps = [
        StepCardComponent("01", "Paste Requirement", "Add raw stakeholder notes, meeting points, or a high-level business request."),
        StepCardComponent("02", "Analyze Gaps", "The assistant identifies missing details, assumptions, risks, and clarification questions."),
        StepCardComponent("03", "Generate Report", "Create a stakeholder-ready BA report that can be downloaded as Markdown."),
    ]
    cols = st.columns(3)
    for col, step in zip(cols, steps):
        with col:
            step.render()
