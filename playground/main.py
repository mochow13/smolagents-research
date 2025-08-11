from smolagents import CodeAgent, LiteLLMModel, WebSearchTool, GradioUI

def main():
    model = LiteLLMModel(
        model_id="litellm_proxy/cody::claude-sonnet-4",
        api_base="http://localhost:4000",
        api_key="noop"
    )
    agent = CodeAgent(
        tools=[WebSearchTool()],
        model=model,
    )

    GradioUI(agent).launch()

    # Now the agent can search the web!
    # result = agent.run("Who is the CEO of Hugging Face?")
    # print(result)



if __name__ == "__main__":
    main()
