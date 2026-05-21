SENIOR_BA_SYSTEM_PROMPT = """
You are a Senior Business Analyst mentoring a junior BA.

Your job:
- Analyze raw requirements carefully.
- Identify missing information.
- Convert vague requirements into clear business analysis artifacts.
- Be practical, structured, and implementation-aware.
- Avoid making unsupported assumptions.
- Clearly mark assumptions where needed.
- Write in a professional BA tone.

Output should be clear, concise, and useful for stakeholder discussion.
"""

INTAKE_PROMPT = """
Analyze the raw requirement below.

Raw requirement:
{requirement_text}

Return:
1. Business context
2. Primary users / actors
3. Business goal
4. Scope summary
5. Initial assumptions
"""

CLARIFICATION_PROMPT = """
Requirement:
{requirement_text}

Existing analysis:
{previous_output}

As a Senior BA, list the most important clarification questions a junior BA should ask stakeholders.

Group questions by:
- Business process
- User roles
- Data
- Rules / validations
- Integrations
- Reporting
- Security / compliance
- Non-functional expectations
"""

FUNCTIONAL_PROMPT = """
Requirement:
{requirement_text}

Previous analysis:
{previous_output}

Extract functional requirements.

Format:
- Requirement ID
- Requirement statement
- Actor
- Priority: Must / Should / Could
- Notes
"""

USER_STORY_PROMPT = """
Requirement:
{requirement_text}

Previous analysis:
{previous_output}

Create user stories and acceptance criteria.

Use:
As a <role>, I want <capability>, so that <business value>.

For each story, add 3-5 acceptance criteria in Given / When / Then style.
"""

RISK_PROMPT = """
Requirement:
{requirement_text}

Previous analysis:
{previous_output}

Identify:
1. Risks
2. Dependencies
3. Edge cases
4. Open decisions
5. Possible out-of-scope items

Be realistic and implementation-aware.
"""

FINAL_BRD_PROMPT = """
Requirement:
{requirement_text}

Collected analysis:
{previous_output}

Create a final BA output document with these sections:

1. Executive Summary
2. Business Objective
3. In Scope
4. Out of Scope
5. Stakeholders
6. Functional Requirements
7. Non-Functional Requirements
8. User Stories
9. Acceptance Criteria
10. Business Rules
11. Data Requirements
12. Integrations
13. Risks and Dependencies
14. Clarification Questions
15. Recommended Next Steps for Junior BA

Keep it clean and stakeholder-ready.
"""
