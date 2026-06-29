from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

from agent_researcher.tools.custom_tool import duckduckgo_search


@CrewBase
class AgentResearcher():
    """AgentResearcher crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            tools=[duckduckgo_search],
            verbose=True
        )

    @agent
    def ai_enginner(self) -> Agent:
        return Agent(
            config=self.agents_config['ai_enginner'],
            allow_delegation=False,
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],
        )

    @task
    def ai_enginner_task(self) -> Task:
        return Task(
            config=self.tasks_config['ai_enginner_task'],
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the AgentResearcher crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
