from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable
from engine.data_contracts import Task1EcommerceOutput
from engine.gemini_gateway import create_gemini_chat
from engine.workflow_manager import WorkflowManager


COMMERCE_INSTRUCTIONS = """
You are an automation risk analyst. Assess medium-criticality e-commerce automation.
Use the user's scenario as context, but cover realistic online retail operations.
Return exactly five practical examples. Include at least three distinct risks and
at least three actionable mitigations. Be balanced: distinguish low-risk assistance
from actions requiring human approval. Do not claim guaranteed savings or accuracy.
"""


class CommerceWorkflow(WorkflowManager):
    task_key = "commerce"
    output_model = Task1EcommerceOutput

    def build_chain(self) -> Runnable:
        prompt = ChatPromptTemplate.from_messages([
            ("system", COMMERCE_INSTRUCTIONS),
            ("human", "Scenario: {scenario}\nCreate the structured assessment.")
        ])
        return prompt | create_gemini_chat().with_structured_output(self.output_model)

    def to_markdown(self, result: dict) -> str:
        lines = [
            "### 1. Feasibility of AI Automation",
            result["feasibility_assessment"],
            "",
            "### 2. Five Practical E-commerce Automation Examples",
        ]
        for i, item in enumerate(result["examples"], 1):
            lines += [f"{i}. **{item['use_case']}** — {item['automation']} "
                      f"Benefit: {item['benefit']} Human checkpoint: {item['human_checkpoint']}"]
        lines += ["", "### 3. Major Risks and Challenges"]
        for item in result["risks"]:
            lines.append(f"- **{item['risk']}** (likelihood: {item['likelihood']}; impact: {item['impact']}): {item['safeguard']}")
        lines += ["", "### 4. Risk Mitigation Strategies"]
        lines += [f"- {item}" for item in result["mitigations"]]
        lines += ["", "### 5. Final Conclusion", result["conclusion"], "", "### CritiGuard Policy"]
        lines += [f"- {item}" for item in result["policy"]["policy_notes"]]
        return "\n".join(lines)
