from models import Resume
from prompt import resume_prompt
from llm import llm_call


resume_schema = Resume.model_json_schema()


def parse_resume(resume_text):

    messages = resume_prompt(
        resume_text,
        resume_schema
    )

    data = llm_call(messages)

    resume = Resume(**data)

    return resume