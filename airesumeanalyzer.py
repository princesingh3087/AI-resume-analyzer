# import os
# import time
# from pathlib import Path
# from dotenv import load_dotenv
# from groq import Groq
# load_dotenv()

# my_api_key = os.getenv("GROQ_API_KEY")
# if not my_api_key:
#     raise ValueError("api key not found")
# client = Groq(api_key = my_api_key)
# model="openai/gpt-oss-120b"

# job_description =""" 
# Do you want to solve real customer problems through innovative technology? Do you enjoy working on scalable services in a collaborative team environment? Do you want to see your code directly impact millions of customers worldwide?

# At Amazon, we hire the best minds in technology to innovate and build on behalf of our customers. Customer obsession is part of our company DNA, which has made us one of the world's most beloved brands.

# Our Software Development Engineers (SDEs) use modern technology to solve complex problems while seeing their work's impact first-hand. The challenges SDEs solve at Amazon are meaningful and influence millions of customers, sellers, and products globally. We seek individuals passionate about creating new products, features, and services while managing ambiguity in an environment where development cycles are measured in weeks, not years.

# At Amazon, we believe in ownership at every level. As an SDE-I, you'll own the entire lifecycle of your code - from design through deployment and ongoing operations. This ownership mindset, combined with our commitment to operational excellence, ensures we deliver the highest quality solutions for our customers.

# We're looking for curious minds who think big and want to define tomorrow's technology. At Amazon, you'll grow into the high-impact engineer you know you can be, supported by a culture of learning and mentorship. Every day brings exciting new challenges and opportunities for personal growth.

# We will take your location preferences into consideration. Preferences are based on business availability and are not guaranteed. Applicants will be considered at all locations in the United States including but not limited to:

# • AZ (Phoenix, Tempe)
# • CA (Berkeley, Culver City, Cupertino, East Palo Alto, Irvine, Los Angeles, Manhattan Beach, Palo Alto, San Diego, San Francisco, San Jose, San Luis Obispo, Santa Barbara, Santa Clara, Santa Cruz, Santa Monica, Sunnyvale)
# • CO (Boulder, Denver)
# • GA (Atlanta, Kennesaw)
# • IL (Chicago)
# • MA (Boston, Cambridge, Hudson, North Reading, Westborough)
# • MD (Baltimore)
# • MI (Detroit)
# • MN (Minneapolis)
# • NJ (Jersey City)
# • NY (New York)
# • OR (Portland)
# • PA (Philadelphia, Pittsburgh)
# • TN (Nashville)
# • TX (Austin, Dallas)
# • VA (Arlington, Herndon)
# • WI (Madison)
# • WA (Bellevue, Seattle, Redmond)
# ***Locations are subject to change***

# During your application, you will have the opportunity to highlight your expertise in one or more of these specialized areas:

# • Machine Learning • Distributed Systems and Data Management • Database Systems • Quantum Computing • Network Development • Query Processing and Optimization • Automated Reasoning • Embedded Systems • Data Engineering • Mobile Development • Game Development

# While team placement is based on business needs, sharing your specific skills and interests helps us better align your experience with potential roles.

# Applications are reviewed on a rolling basis. For an update on your status or to confirm your application was submitted successfully, please login to your candidate portal at Amazon.jobs. Amazon works with a high volume of applicants so we appreciate your patience as we review applications.


# Key job responsibilities
# • Collaborate and communicate effectively with experienced cross-disciplinary Amazonians to design, build, and operate innovative products and services that delight our customers, while participating in technical discussions to drive solutions forward.
# • Design and develop scalable solutions using cloud-native architectures and microservices in a large distributed computing environment.
# • Participate in code reviews and contribute to technical documentation.
# • Build and maintain resilient distributed systems that are scalable, fault-tolerant, and cost-effective.
# • Leverage and contribute to the development of GenAI and AI-powered tools to enhance development productivity while staying current with emerging technologies.
# • Write clean, maintainable code following best practices and design patterns.
# • Work in an agile environment practicing CI/CD principles while participating in operational responsibilities including on-call duties.
# • Demonstrate operational excellence through monitoring, troubleshooting, and resolving production issues.

# Basic Qualifications
# - Experience with at least one general-purpose programming language such as Java, Python, C++, C#, Go, Rust, or TypeScript
# - Experience with data structure implementation, basic algorithm development, and/or object-oriented design principles
# - Currently has, or is in the process of obtaining a bachelor’s degree in Computer Science, Computer Engineering, Data Science, Information Systems, or related STEM fields
# - Must be 18 years of age of older

# Preferred Qualifications
# - Experience from previous technical internship(s) or demonstrated project experience
# - Experience with one or more of the following: AI tools for development productivity, Cloud platforms (preferably AWS), Database systems (SQL and NoSQL), Contributing to open-source projects, Version control systems, Debugging and troubleshooting complex systems
# - Demonstrated ability to learn and adapt to new technologies quickly
# - Basic understanding of software development lifecycle (SDLC)
# - Strong problem-solving and analytical skills
# - Excellent written and verbal communication skills
# """
# from pydantic import BaseModel
# class jobD(BaseModel):
#     role : str
#     required_skill : list[str]
#     preferred_skill : list[str]
#     minimum_experience : float | None
#     educational_requirements : list[str]
#     responsibilities : list[str]
# jobD_schema = jobD.model_json_schema()
# system_prompt = f"""
# You are an expert HR assistant.

# Your task is to analyze the job description and extract structured information.

# Return ONLY a valid JSON object.

# The JSON must contain exactly these fields:
# - role
# - required_skill
# - preferred_skill
# - minimum_experince
# - educational_requirements
# - responsibilities

# Schema:
# {jobD_schema}

# IMPORTANT:
# - Do not return the schema itself.
# - Do not return "properties", "title", "type", or other schema metadata.
# - Return actual extracted information.
# - If minimum experience is not mentioned, return null.
# - If information for a list is missing, return an empty list.
# - Do not invent information.
# """
# user_prompt = f"""
# analyze the job description:
# {job_description}
# """
# message_system = {
#     "role": "system",
#     "content": system_prompt

# }
# message_user = {
#     "role": "user",
#     "content" : user_prompt
# }
# response_format={
#     "type" : "json_object"
# }
# messages = [message_system , message_user]

# response = client.chat.completions.create(model = model , messages = messages , response_format=response_format , max_tokens = 2000)
# answer = response.choices[0].message.content

# import json
# raw_json = answer
# job_data= json.loads(raw_json)
# job = jobD(**job_data)
# class matchresult(BaseModel):
#     score : float
#     details :dict
# class Experince(BaseModel):
#     company : str |None = None
#     role : str | None=None
#     duration : str | None=None
#     description : str |None=None
#     skills_used : list[str]=[]

# class Resume(BaseModel):
#     name : str | None = None
#     email : str | None = None
#     phone : str | None = None
#     total_experince_year: float | None = None
#     skills : list[str]= []
#     experince : list[Experince] = []
#     education : list[str] = []
#     projects: list[str] =[]
#     certifications : list[str] =[]
# resume_schema = Resume.model_json_schema()
# def final_score(job,resume):
#     match_schema = matchresult.model_json_schema()
#     prompt = f""" you ar a HR recruiter. 
#     compare the candidate resume with the job discription
#     job desciption:
#     {job.model_dump_json(indent=2)}
    
#     candidate resume:
#     {resume.model_dump_json(indent=2)}
#     return JSON matching this schema:
#     {match_schema}
#     give me:
#     candidate name
#     matching skills 
#     missing important skills 
#     whether experience requirement is met
#     overall match percentage from 0 to 100
#     a short final verdict
#     keep the response consice and easy to read

    
#     """
#     message = {
#         "role" :"user",
#         "content" : prompt

#     }
#     messages = [message]
#     response_format = {
#         "type" : "json_object"
#     }
#     response = client.chat.completions.create(model=model , messages=messages , response_format=response_format)
#     data = json.loads(response.choices[0].message.content)
#     return matchresult(**data)


# def parse_resume(resume_text):
#     system_promt = f""" you are a expert resume parser.. so extract information from resume
#     based on its meaning not only based on exact action headind.
#     different resume may have different headings.
#     for example :
#     -experience
#     -work history
#     -employement
#     -internships

#     these may all contain relevant experience 
#     skills may also appear int the skills section work experience, interships or project
#     return only valid JSON matching the schema:{resume_schema} 

#     do not invent information 
#     if value is not available retun null
#     if a list have no information return empty list
#     include internship inside experience



# """
#     user_prompt = f""" parse the following resume :
#     {resume_text}

#  """
#     message_system = {
#         "role" : "system" , 
#         "content" : system_prompt
#     }
#     message_system = {
#         "role" : "user" , 
#         "content" :user_prompt
#     }
#     messages = [message_system , message_user]
#     response_format = {
#         "type" : "json_object"
#     }
#     response = client.chat.completions.create(model = model , messages = messages , response_format=response_format)
#     raw_output = response.choices[0].messages.content
#     data = json.loads(raw_output)
#     resume = Resume(**data)
#     return resume
# ## PART 3 RESUME PARSE

# from pypdf import PdfReader
# from docx import Document
# def read_pdf(file_path):
#     reader = PdfReader(file_path)
#     text = ""
#     for page in reader.pages:
#         page_text = page.extract_text()
#         if page_text:
#             text +=page_text + "\n"
#         return text
# def read_docx(file_path):
#     document = Document(file_path)
#     text = ""
#     for paragraph in document.paragraphs:
#         if paragraph.text.strips():
#             text += paragraph.text + "\n"

#     for table in document.tables:
#         for row in table.rows:
#             for cell in row.cells:
#                 if cell.text.strips():
#                     text +=text + "\n"
#     return text 

# def read_resume(file_path):
#     if file_path.suffix.lower() == ".pdf":
#         return read_pdf(file_path)
#     elif file_path.suffix.lower() == ".docx":
#         return read_docx(file_path)
#     else:
#         return None

# resume_folder = Path("resumes")
# all_result = []
# for file_path in resume_folder.iterdir():
#     if file_path.suffix.lower() not in [".pdf" , ".docx"]:
#         continue
#     print("\n processing:" , file_path.name)
#     resume_text = read_resume(file_path)
#     parsed_resume = parse_resume(resume_text)
#     time.sleep(5)
#     result = final_score(job,parsed_resume)
#     time.sleep(5)
#     print("score:",result.score)
#     all_result.append({
#         "name": parsed_resume.name , 
#         "score" : result.score,
#         "details" : result.details
#     })

# all_result.sort(
#     key = lambda candidate: candidate["score"],
#     reverse = true
# )
    
# top_2 = all_result[:2]
# worst_2 = all_result[:-2]
# print("TOP 2 CANDIDATES")
# for candidate in top_2:
#     print(
#         candidate["name"],
#         "_",
#         candidate["score"],
#         "%"
#     )
#     print(candidate["details"])
# print("worst 2 CANDIDATES")
# for candidate in worst_2:
#     print(
#         candidate["name"],
#         "_",
#         candidate["score"],
#         "%"
#     )
#     print(candidate["details"])
    









