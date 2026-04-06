
from click import prompt
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from pypdf import PdfReader

load_dotenv()


def main():
    reader = PdfReader("narendra_modi.pdf")
    information=""
    for page in reader.pages:
        information += page.extract_text()

    summery_template = f"""
    Given the information about the person create following: \n
    1. A Short summery.
    2. Two interesting facts about him. \n
    {information} 
    """

    prompt_summery_template = PromptTemplate(input_variables=["information"], template=summery_template)
    llm = ChatOpenAI(model="gpt-5-mini", temperature=0.9)
    response = llm(prompt_summery_template.format(information=information))  
    print(response)


if __name__ == "__main__":
    main()
