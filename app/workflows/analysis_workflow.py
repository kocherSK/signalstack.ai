from tools.adk_runner_util import run_agent

from agents.context_agent import context_agent
from agents.failure_agent import failure_agent
from agents.consolidation_agent import consolidation_agent
from agents.rca_agent import rca_agent


def run_analysis(parsed_logs):

    print("\n========== CONTEXT ANALYSIS ==========\n")

    context_prompt = f"""
    {context_agent.instruction}

    INPUT:
    {parsed_logs}
    """

    context_result = run_agent(
        context_agent,
        context_prompt
    )

    print(context_result)

    print("\n========== FAILURE ANALYSIS ==========\n")

    failure_prompt = f"""
    {failure_agent.instruction}

    INPUT:
    {context_result}
    """

    failure_result = run_agent(
        failure_agent,
        failure_prompt
    )

    print(failure_result)

    print("\n========== CONSOLIDATION ANALYSIS ==========\n")

    consolidation_prompt = f"""
    {consolidation_agent.instruction}

    INPUT:
    {failure_result}
    """

    consolidation_result = run_agent(
        consolidation_agent,
        consolidation_prompt
    )

    print(consolidation_result)

    print("\n========== RCA ANALYSIS ==========\n")

    rca_prompt = f"""
    {rca_agent.instruction}

    INPUT:
    {consolidation_result}
    """

    rca_result = run_agent(
        rca_agent,
        rca_prompt
    )

    return rca_result