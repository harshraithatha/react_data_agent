from pathlib import Path

from src.agent import ReActDataAgent


def main() -> None:
    base_dir = Path(__file__).resolve().parents[1]
    agent = ReActDataAgent(base_dir / "data" / "sales_data.csv")
    question = "Which region has the highest revenue?"
    result = agent.run(question)
    print("Final Answer:")
    print(result["final_answer"])
    print("\nAction Log:")
    for step in result["steps"]:
        print(f"Thought: {step['thought']}")
        print(f"Action: {step['action']}")
        print(f"Observation: {step['observation']}")


if __name__ == "__main__":
    main()
