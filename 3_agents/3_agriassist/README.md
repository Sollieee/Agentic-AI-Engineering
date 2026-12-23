# AgriAssist 🌱
### Agricultural Intelligence & Support System

AgriAssist is an Agentic AI-powered agricultural assistant designed to provide practical support for farmers and agricultural stakeholders.

It uses a central orchestrator to understand user requests and route them to specialised agents covering crop production, crop health, livestock management, farm business planning, and agricultural support.

The project explores how multi-agent systems can be applied to agricultural problem-solving, combining specialised AI agents with practical tools to deliver relevant and coordinated responses.

## System Architecture

AgriAssist follows a multi-agent architecture built around a central orchestrator.

The orchestrator receives user requests, determines which specialist is best suited to handle them, and combines the resulting information into a response.

### Specialist Agents

| Agent | Responsibility |
|---|---|
| Farming Advisor | Crop production, planting practices and farm management. |
| Crop Health Specialist | Crop symptoms, possible diseases, pests and nutrient deficiencies. |
| Livestock Specialist | Animal husbandry, feeding, welfare and health-related guidance. |
| Farm Business & Market Specialist | Farm planning, budgeting and agricultural business support. |
| Agricultural Support Specialist | Organising agricultural support requests and follow-up plans. |

Specialist agents are exposed to the orchestrator as tools using the OpenAI Agents SDK's `Agent.as_tool()` functionality.

## Technology Stack

- **Python** — Application logic and agent implementation.
- **OpenAI Agents SDK** — Agent creation, orchestration and tool integration.
- **Gradio** — Chat interface.
- **Pytest** — Automated testing.
- **Python-dotenv** — Environment configuration.

## Project Structure

```text
3_agriassist/
│
├── agent_modules/
│   ├── orchestrator.py
│   ├── farming_agent.py
│   ├── crop_health_agent.py
│   ├── livestock_agent.py
│   ├── farm_planning_agent.py
│   └── agricultural_support_agent.py
│
├── guardrails/
│   └── agricultural_guardrails.py
│
├── tools/
│   └── farm_budget_calculator.py
│
├── tests/
│   ├── test_farm_budget_calculator.py
│   ├── test_fertilizer_tool.py
│   ├── test_live_routing.py
│   ├── test_routing.py
│   └── test_safety.py
│
├── static/
│   └── style.css
│
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

## Tools and Functionality

### Fertilizer Budget Calculator

AgriAssist includes a fertilizer budget calculator integrated into the Farm Business & Market Specialist.

The calculator uses:
- Farm area in hectares.
- Fertilizer application rate.
- Fertilizer bag size.
- Price per bag.
- Transport costs.
- Labour costs.

It calculates the required fertilizer quantity, number of bags, fertilizer cost and estimated total budget.

### Input Validation

User inputs are validated before being passed to the agent system. This includes checks for empty messages, invalid input types and messages exceeding the defined character limit.

### Agricultural Safety

The specialist agents include instructions designed to encourage responsible agricultural guidance, communicate uncertainty and recommend professional veterinary or other expert assistance when necessary.

## Testing

The project uses Pytest to test the calculator, input validation, specialist routing, tool integration and safety-related behaviour.

Latest test results:

| Metric | Result |
|---|---:|
| Tests executed | 18 |
| Passed | 18 |
| Failed | 0 |
| Execution time | 88.45 seconds |

Run the test suite with:

```bash
python -m pytest -v
```

The live agent tests use the OpenAI API, while the calculator and input-validation unit tests run locally.

## Current Development

The current implementation includes a working Gradio application, a central agent orchestrator, five specialist agents, a fertilizer budget calculator, input validation and automated tests.

Development is ongoing, with the next phase focused on improving the user interface and expanding the system's practical agricultural capabilities.

## Repository

**Agentic AI Engineering Portfolio**

[GitHub Repository](https://github.com/Sollieee/Agentic-AI-Engineering)