
import os

from dotenv import load_dotenv
from pydantic import ValidationError
from langchain_google_genai import ChatGoogleGenerativeAI

from app.schemas import ProjectIdeas


def main():
    # 1. Load the API key from the project-root .env file.
    load_dotenv()

    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY is missing.")
        return

    try:
        # 2. Initialize Gemini.
        model = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash",
            temperature=0.2,
            max_tokens=700,
        )

        # 3. Attach the Pydantic schema to the model.
        structured_model = model.with_structured_output(
            ProjectIdeas,
            method="json_schema",
        )

        # 4. Ask Gemini for project suggestions.
        question = (
            "Suggest three programming projects for a "
            "fourth-year computer science student who knows "
            "Java and is learning full-stack development. "
            "Keep the ideas realistic for a student portfolio."
        )

        # 5. Invoke the structured model.
        result = structured_model.invoke(question)

        # 6. Display the validated Pydantic object.
        print("=== STRUCTURED RESPONSE ===")
        print(result)

        # 7. Convert the object into a Python dictionary.
        result_dict = result.model_dump()
        print("\n=== DICTIONARY OUTPUT ===")
        print(result_dict)

        # 8. Access each project through its fields.
        print("\n=== PROJECT IDEAS ===")
        for index, project in enumerate(result.projects, start=1):
            print(f"\n{index}. {project.name}")
            print("Difficulty:", project.difficulty)
            print("Duration:", project.duration_days, "days")
            print("Description:", project.description)

    except ValidationError as error:
        print("Schema validation failed:")
        print(error)

    except Exception as error:
        print(
            f"Request failed: {type(error).__name__}: {error}"
        )


if __name__ == "__main__":
    main()
