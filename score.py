from models import matchresult
from llm import client, model
import json


def final_score(job, resume):

    match_schema = matchresult.model_json_schema()

    prompt = f""" you ar a HR recruiter. 
    compare the candidate resume with the job discription
    job desciption:
    {job.model_dump_json(indent=2)}
    
    candidate resume:
    {resume.model_dump_json(indent=2)}
    return JSON matching this schema:
    {match_schema}
    give me:
    candidate name
    matching skills 
    missing important skills 
    whether experience requirement is met
    overall match percentage from 0 to 100
    a short final verdict
    keep the response consice and easy to read
    """

    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]

    response_format = {
        "type": "json_object"
    }

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format=response_format
    )

    data = json.loads(
        response.choices[0].message.content
    )

    return matchresult(**data)