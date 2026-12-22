from langchain_core.messages import HumanMessage, SystemMessage

from studybuddy.llm import get_llm


QUESTION = "Explain how photosynthesis works."

SYSTEM_MESSAGES = {
    "Patient Teacher": (
        "You are a patient teacher. Explain ideas step by step using simple language."
    ),
    "Strict Examiner": (
        "You are a strict examiner. Give a concise, precise, factual answer."
    ),
    "Friendly Cricket Explainer": (
        "You are a friendly cricket fan. Explain the idea with a cricket analogy, "
        "while keeping the science accurate."
    ),
}


def main() -> None:
    for temperature in (0, 1):
        print(f"\n{'=' * 60}")
        print(f"Responses at temperature {temperature}")
        print(f"{'=' * 60}")

        llm = get_llm(temperature=temperature)
        for style, system_message in SYSTEM_MESSAGES.items():
            response = llm.invoke(
                [
                    SystemMessage(content=system_message),
                    HumanMessage(content=QUESTION),
                ]
            )
            print(f"\n--- {style} ---")
            print(response.content)


if __name__ == "__main__":
    main()
