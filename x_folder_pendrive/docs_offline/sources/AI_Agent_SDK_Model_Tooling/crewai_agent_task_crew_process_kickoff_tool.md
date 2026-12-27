# crewai — Agent Task Crew Process kickoff tool

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /crewaiinc/crewai
- Source: Context7 MCP

### Form a crew with sequential process

Source: https://github.com/crewaiinc/crewai/wiki/Creating-a-Crew-and-kick-it-off

Assembles the agents and tasks into a Crew with a sequential process, meaning tasks execute one after another.

```python
from crewai import Crew, Process

# Instantiate your crew
tech_crew = Crew(
  agents=[researcher, writer],
  tasks=[research_task, write_task],
  process=Process.sequential  # Tasks will be executed one after the other
)
```

--------------------------------

### Kick off the crew

Source: https://github.com/crewaiinc/crewai/wiki/Creating-a-Crew-and-kick-it-off

Starts the crew's task execution. This triggers the agents to collaborate and complete their assigned tasks.

```python
# Begin the task execution
tech_crew.kickoff()
```

--------------------------------

### crew.kickoff(inputs={...})

Source: https://github.com/crewaiinc/crewai/blob/main/lib/cli/src/crewai_cli/templates/AGENTS.md

Executes the crew with the given inputs. Returns a CrewOutput object containing results and usage.

```APIDOC
## [Method] crew.kickoff(inputs={...})

### Description
Executes the crew with the given inputs. Returns a CrewOutput object containing results and usage.

### Method
kickoff

### Parameters
#### Request Body
- **inputs** (dict) - Required - A dictionary of input variables to pass to the crew.

### Response
#### Success Response
- **CrewOutput** (object) - Contains `.raw`, `.pydantic`, `.json_dict`, `.tasks_output`, `.token_usage`.

```

--------------------------------

### Set up agent and task with LinkupSearchTool

Source: https://github.com/crewaiinc/crewai/blob/main/lib/crewai-tools/src/crewai_tools/tools/linkup/README.md

Sets up a CrewAI agent and task using the LinkupSearchTool, then runs the crew and prints the result.

```python
from crewai import Agent, Task, Crew

# Define the agent
research_agent = Agent(
    role="Information Researcher",
    goal="Fetch relevant results from Linkup.",
    backstory="An expert in online information retrieval...",
    tools=[linkup_tool],
    verbose=True
)

# Define the task
search_task = Task(
    expected_output="A detailed list of Nobel Prize-winning women in physics with their achievements.",
    description="Search for women who have won the Nobel Prize in Physics.",
    agent=research_agent
)

# Create and run the crew
crew = Crew(
    agents=[research_agent],
    tasks=[search_task]
)

result = crew.kickoff()
print(result)
```

--------------------------------

### Python example: Integrating human tools with crewAI agents

Source: https://github.com/crewaiinc/crewai/wiki/Human-Input-on-Execution

This example shows how to load LangChain's human tools and pass them to a crewAI agent so it can ask for human feedback during task execution. It defines a researcher agent with the human tool and a writer agent, creates two tasks (the first explicitly asks to check with the human), and runs the crew with a sequential process. The final result is printed after execution.

```python
import os
from crewai import Agent, Task, Crew, Process
from langchain.tools import DuckDuckGoSearchRun
from langchain.agents import load_tools

search_tool = DuckDuckGoSearchRun()

# Loading Human Tools
human_tools = load_tools(["human"])

# Define your agents with roles and goals
researcher = Agent(
  role='Senior Research Analyst',
  goal='Uncover cutting-edge developments in AI and data science in',
  backstory="""You are a Senior Research Analyst at a leading tech think tank.
  Your expertise lies in identifying emerging trends and technologies in AI and
  data science. You have a knack for dissecting complex data and presenting
  actionable insights.""",
  verbose=True,
  allow_delegation=False,
  # Passing human tools to the agent
  tools=[search_tool]+human_tools
)
writer = Agent(
  role='Tech Content Strategist',
  goal='Craft compelling content on tech advancements',
  backstory="""You are a renowned Tech Content Strategist, known for your insightful
  and engaging articles on technology and innovation. With a deep understanding of
  the tech industry, you transform complex concepts into compelling narratives.""",
  verbose=True,
  allow_delegation=True
)

# Create tasks for your agents
# Being explicit on the task to ask for human feedback.
task1 = Task(
  description="""Conduct a comprehensive analysis of the latest advancements in AI in 2024.
  Identify key trends, breakthrough technologies, and potential industry impacts.
  Compile your findings in a detailed report. 
  Make sure to check with the human if the draft is good before returning your Final Answer.
  Your final answer MUST be a full analysis report""",
  agent=researcher
)

task2 = Task(
  description="""Using the insights from the researcher's report, develop an engaging blog
  post that highlights the most significant AI advancements.
  Your post should be informative yet accessible, catering to a tech-savvy audience.
  Aim for a narrative that captures the essence of these breakthroughs and their
  implications for the future. 
  Your final answer MUST be the full blog post of at least 3 paragraphs.""",
  agent=writer
)

# Instantiate your crew with a sequential process
crew = Crew(
  agents=[researcher, writer],
  tasks=[task1, task2],
  verbose=2
)

# Get your crew to work!
result = crew.kickoff()

print("######################")
print(result)
```
