from tutorial import init
init()

from os import environ

from strands_course.utils.agent_tools import weather



from strands import Agent
from strands.models.openai import OpenAIModel
from strands_tools import calculator

def main():
    model = OpenAIModel(
        client_args={
            "api_key": environ['OPENAI_API_KEY'],
        },
        # **model_config
        model_id="gpt-4o",
        params={
            "max_tokens": 1000,
            "temperature": 0.7,
        }
    )
    agent = Agent(model=model,
                  tools=[calculator, weather],
                  system_prompt="You're a helpful assistant. You can do simple math calculation, and tell the weather.")

    agent.tool.calculator(expression="sin(x)", mode="derive", wrt="x", order=2)


    response = agent("what is the weather?")
    print(response)


if __name__ == "__main__":
    main()