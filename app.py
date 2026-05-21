import streamlit as st

from src.config import AppConfig
from src.llm import build_llm
from src.workflow import RequirementAnalysisWorkflow
from src.ui_components import (
    HeroComponent,
    ResultCardComponent,
    render_dashboard_features,
    render_metrics,
    render_workflow_steps,
)


st.set_page_config(
    page_title="BA Requirement Studio",
    page_icon="📋",
    layout="wide",
)


SAMPLE_REQUIREMENT = (
    "We need a customer onboarding platform where users can register, upload KYC documents, "
    "track verification status, and receive email/SMS notifications. Admin users should verify "
    "documents, approve or reject applications, and export reports."
)


def load_css(path: str = "assets/styles.css") -> None:
    with open(path, "r", encoding="utf-8") as file:
        st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def get_workflow(model_name: str, temperature: float) -> RequirementAnalysisWorkflow:
    config = AppConfig(default_model=model_name, temperature=temperature)
    llm = build_llm(config)
    return RequirementAnalysisWorkflow(llm)


def init_state() -> None:
    st.session_state.setdefault("requirement_text", SAMPLE_REQUIREMENT)
    st.session_state.setdefault("analysis_results", [])
    st.session_state.setdefault("final_markdown", "")


def render_sidebar() -> str:
    st.sidebar.markdown("### BA Requirement Studio")
    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Requirement Analysis", "Report Generation"],
        label_visibility="collapsed",
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("### Analysis Settings")
    temperature = st.sidebar.slider(
        "Response precision",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.1,
        help="Lower values keep the output more focused and consistent.",
    )
    st.session_state["temperature"] = temperature

    # Hidden from UI. Keep provider/model configurable through environment or code.
    st.session_state["model_name"] = "llama-3.3-70b-versatile"

    st.sidebar.markdown("---")
    st.sidebar.caption("Designed for junior BA mentoring, requirement analysis, and stakeholder-ready reporting.")
    return page


def dashboard_page() -> None:
    HeroComponent(
        eyebrow="Premium Business Analysis Workspace",
        title='Turn rough requirements into <span class="gradient-text">clear delivery artifacts</span>',
        subtitle=(
            "This application guides a junior Business Analyst through requirement discovery, "
            "clarification, functional analysis, user stories, acceptance criteria, risks, "
            "dependencies, and final report preparation."
        ),
    ).render()

    render_metrics()
    st.markdown("<br/>", unsafe_allow_html=True)

    st.subheader("What this application helps with")
    render_dashboard_features()

    st.markdown("<br/>", unsafe_allow_html=True)
    st.subheader("How the flow works")
    render_workflow_steps()

    st.markdown("---")
    st.info(
        "Start from the Requirement Analysis page. After analysis is completed, move to Report Generation to review and download the final output."
    )


def requirement_analysis_page() -> None:
    HeroComponent(
        eyebrow="Step 1 · Requirement Analysis",
        title='Capture and analyze <span class="gradient-text">stakeholder requirements</span>',
        subtitle=(
            "Paste the raw requirement exactly as received from business users. "
            "The assistant will structure it like a Senior BA mentoring a junior BA."
        ),
    ).render()

    st.subheader("Raw Requirement Input")
    st.session_state["requirement_text"] = st.text_area(
        "Requirement",
        value=st.session_state.get("requirement_text", SAMPLE_REQUIREMENT),
        height=230,
        label_visibility="collapsed",
        placeholder="Paste stakeholder notes, business request, meeting summary, or product idea here...",
    )

    col1, col2 = st.columns([1.2, 4])
    with col1:
        analyze = st.button("Analyze Requirement", type="primary", use_container_width=True)
    with col2:
        st.caption("Recommended: include user roles, process details, data needs, integrations, and expected outcomes if known.")

    if analyze:
        try:
            workflow = get_workflow(
                st.session_state["model_name"],
                st.session_state["temperature"],
            )
            with st.spinner("Analyzing requirement and preparing BA artifacts..."):
                results = workflow.run(st.session_state["requirement_text"])

            st.session_state["analysis_results"] = results
            st.session_state["final_markdown"] = "\n\n---\n\n".join(
                [f"## {result.name}\n\n{result.output}" for result in results]
            )
            st.success("Requirement analysis completed. Open the Report Generation page for final output.")

        except Exception as exc:
            st.error(str(exc))
            st.warning("Check your API key configuration in the .env file and try again.")

    if st.session_state.get("analysis_results"):
        st.markdown("---")
        st.subheader("Analysis Preview")
        for result in st.session_state["analysis_results"][:-1]:
            with st.expander(result.name, expanded=False):
                st.markdown(result.output)


def report_generation_page() -> None:
    HeroComponent(
        eyebrow="Step 2 · Final Report",
        title='Generate a <span class="gradient-text">stakeholder-ready BA report</span>',
        subtitle=(
            "Review the final analysis output, copy it into your BRD/user story document, "
            "or download it as a Markdown report."
        ),
    ).render()

    if not st.session_state.get("analysis_results"):
        st.warning("No analysis found yet. Go to Requirement Analysis and run the analysis first.")
        st.markdown("### Sample report sections generated")
        render_workflow_steps()
        return

    final_result = st.session_state["analysis_results"][-1]

    st.markdown(
        '''
        <div class="report-card">
            <div class="status-chip">Final BA Report Ready</div>
            <div style="height:10px"></div>
            <div class="muted">Review the report below. You can download the full output including all intermediate analysis sections.</div>
        </div>
        ''',
        unsafe_allow_html=True,
    )

    ResultCardComponent(final_result.name, final_result.output).render()

    st.markdown("---")
    col1, col2 = st.columns([1.4, 3])
    with col1:
        st.download_button(
            label="Download Full BA Report",
            data=st.session_state["final_markdown"],
            file_name="ba_requirement_report.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with col2:
        st.caption("The downloaded file includes the full analysis flow: intake, clarifications, requirements, stories, risks, and final BRD.")


def main() -> None:
    load_css()
    init_state()
    page = render_sidebar()

    if page == "Dashboard":
        dashboard_page()
    elif page == "Requirement Analysis":
        requirement_analysis_page()
    else:
        report_generation_page()

    st.markdown(
        '<div class="footer-note">BA Requirement Studio · Premium light UI · Senior BA guided analysis</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
