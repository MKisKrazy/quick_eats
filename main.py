from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from prompt import SYSTEM_PROMPT,CHEF_PROMPT
from tools import web_search
from image_decoder import image_to_data_url,choose_image_file,build_image_message
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


load_dotenv()

logging.info("creating the agent ...")
agent =  create_agent(model='gpt-5-nano',
                      tools=[web_search],
                      system_prompt=SYSTEM_PROMPT)

logging.info("choosing the image ...")
path=choose_image_file()
message=build_image_message(path,CHEF_PROMPT)

logging.info("invoking the agent ...")
response=agent.invoke(
    {"messages":[message]}
)

print(response["messages"][-1].content)