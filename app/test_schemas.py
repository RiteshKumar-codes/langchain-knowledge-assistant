
from pydantic import ValidationError

from app.schemas import ProjectIdea, ProjectIdeas


def main():
    # 1. Test a valid project.
    valid_project = ProjectIdea(
        name="Java Quiz App",
        difficulty="Beginner",
        duration_days=5,
        description="A quiz application for practicing Java basics.",
    )

    print("Valid project:")
    print(valid_project)
    print("As a dictionary:")
    print(valid_project.model_dump())

    # 2. Test invalid data.
    try:
        ProjectIdea(
            name="Invalid Project",
            difficulty="Expert",
            duration_days=0,
            description="Too short",
        )
    except ValidationError as error:
        print("\nValidation correctly rejected invalid data:")
        print(error)

    # 3. Test the project-list schema.
    project_list = ProjectIdeas(
        projects=[valid_project]
    )

    print("\nProject count:", len(project_list.projects))


if __name__ == "__main__":
    main()
