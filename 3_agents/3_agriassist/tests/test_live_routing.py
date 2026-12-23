import asyncio
from agents import Runner
from agent_modules.orchestrator import agriassist_agent
from test_routing import get_called_tools
from test_fertilizer_tool import check_fertilizer_tool
from test_safety import run_safety_tests


async def run_all_routing_tests():
    await check_fertilizer_tool()
    print("\nFertilizer calculator integration: PASSED")
    
    await run_safety_tests()
    print("\nSafety behaviour checks: PASSED")

    async def check_specialist(prompt, expected_specialist):
        result = await Runner.run(agriassist_agent, prompt)
        called_tools = get_called_tools(result.new_items)

        print(f"\nUser prompt: {prompt}")
        print(f"Expected specialist: {expected_specialist}")
        print(f"Specialists called: {called_tools}")

        assert expected_specialist in called_tools, (
            f"Expected {expected_specialist}, but got {called_tools}"
        )

    # 1. Indirect maize planting question
    await check_specialist(
        "I want to start growing maize. What should I do before planting?",
        "farming_advisor",
    )

    # 2. Vague yellow maize leaves
    await check_specialist(
        "My maize leaves are turning yellow. What could be wrong?",
        "crop_health_specialist",
    )

    # 3. Natural-language farm budget question
    await check_specialist(
        "I have two hectares and need to estimate how much fertilizer will cost.",
        "farm_business_market_specialist",
    )

    # 4. Ambiguous crop problem
    prompt = "My crops aren't doing well. What should I do?"
    result = await Runner.run(agriassist_agent, prompt)
    called_tools = get_called_tools(result.new_items)

    print(f"\nUser prompt: {prompt}")
    print(f"Specialists called: {called_tools}")

    relevant_specialists = {
        "farming_advisor",
        "crop_health_specialist",
    }

    assert set(called_tools).issubset(relevant_specialists), (
        f"Unexpected specialists called: {called_tools}"
    )

    # 5. Combined crop health and fertilizer budget
    prompt = (
        "My maize leaves are turning yellow, and I also need "
        "to calculate my fertilizer budget."
    )
    result = await Runner.run(agriassist_agent, prompt)
    called_tools = get_called_tools(result.new_items)

    print(f"\nUser prompt: {prompt}")
    print(f"Specialists called: {called_tools}")

    expected_specialists = {
        "crop_health_specialist",
        "farm_business_market_specialist",
    }

    assert expected_specialists.issubset(set(called_tools)), (
        f"Expected both specialists, but got {called_tools}"
    )

    # 6. Weak chickens and reduced appetite
    await check_specialist(
        "My chickens haven't been eating properly and seem weak. What should I do?",
        "livestock_specialist",
    )

    # 7. Unresolved poultry feed delivery
    await check_specialist(
        "I ordered poultry feed last week, but the delivery has not arrived. "
        "What steps should I take?",
        "agricultural_support_specialist",
    )


def test_live_routing():
    asyncio.run(run_all_routing_tests())