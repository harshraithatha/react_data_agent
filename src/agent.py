from __future__ import annotations

from pathlib import Path

from src.planner import choose_action
from src.tools import DataTools


class ReActDataAgent:
    def __init__(self, csv_path: Path) -> None:
        self.tools = DataTools(csv_path)

    def run(self, question: str) -> dict:
        steps = []

        overview_observation = self.tools.dataset_overview()
        steps.append(
            {
                "thought": "I should inspect the dataset first so I know which fields are available.",
                "action": "dataset_overview",
                "observation": overview_observation,
            }
        )

        thought, action = choose_action(question)
        if action == "dataset_overview":
            final_answer = self._finalize_answer(question, action, overview_observation)
            return {"question": question, "steps": steps, "final_answer": final_answer}

        observation = getattr(self.tools, action)()
        steps.append(
            {
                "thought": thought,
                "action": action,
                "observation": observation,
            }
        )

        final_answer = self._finalize_answer(question, action, observation)
        return {"question": question, "steps": steps, "final_answer": final_answer}

    def _finalize_answer(self, question: str, action: str, observation: str) -> str:
        if action == "dataset_overview":
            return f"To answer '{question}', I first inspected the dataset. {observation}"
        return f"Based on the selected tool result, here is the answer to '{question}':\n{observation}"
