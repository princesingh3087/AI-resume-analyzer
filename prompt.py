def job_prompt(job_description, jobD_schema):

    system_prompt = f"""
You are an expert HR assistant.

Your task is to analyze the job description and extract structured information.

Return ONLY a valid JSON object.

The JSON must contain exactly these fields:
- role
- required_skill
- preferred_skill
- minimum_experince
- educational_requirements
- responsibilities

Schema:
{jobD_schema}

IMPORTANT:
- Do not return the schema itself.
- Do not return "properties", "title", "type", or other schema metadata.
- Return actual extracted information.
- If minimum experience is not mentioned, return null.
- If information for a list is missing, return an empty list.
- Do not invent information.
"""

    user_prompt = f"""
analyze the job description:
{job_description}
"""

    message_system = {
        "role": "system",
        "content": system_prompt
    }

    message_user = {
        "role": "user",
        "content": user_prompt
    }

    return [message_system, message_user]


def resume_prompt(resume_text, resume_schema):

    system_promt = f""" you are a expert resume parser.. so extract information from resume
    based on its meaning not only based on exact action headind.
    different resume may have different headings.
    for example :
    -experience
    -work history
    -employement
    -internships

    these may all contain relevant experience
    skills may also appear int the skills section work experience, interships or project
    return only valid JSON matching the schema:{resume_schema}

    do not invent information
    if value is not available retun null
    if a list have no information return empty list
    include internship inside experience
    """

    user_prompt = f""" parse the following resume :
    {resume_text}
    """

    message_system = {
        "role": "system",
        "content": system_promt
    }

    message_user = {
        "role": "user",
        "content": user_prompt
    }

    return [message_system, message_user]