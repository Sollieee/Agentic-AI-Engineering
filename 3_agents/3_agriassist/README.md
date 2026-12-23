
# AgriAssist 🌱
### Agricultural Intelligence & Support System

AgriAssist is an Agentic AI-powered agricultural assistant designed to provide practical support for farmers and agricultural stakeholders.

It uses a central orchestrator to understand user requests and route them to specialised AI agents covering crop production, crop health, livestock management, farm business planning, and agricultural support.

The project demonstrates how multi-agent systems, tool integration, input validation, and safety-focused instructions can be applied to real-world agricultural problems.

## Key Features

- **Multi-agent architecture:** A central orchestrator selects the most relevant specialist for each request.
- **Farming advice:** Guidance on crop production and farm management.
- **Crop health support:** Assistance with identifying possible crop health problems, while communicating uncertainty.
- **Livestock support:** Guidance on animal husbandry, feeding, welfare, and veterinary escalation.
- **Farm business and market support:** Farm planning and budget calculations.
- **Agricultural support:** Helps organise agricultural problems and develop follow-up plans.
- **Input validation:** Checks user messages before processing.
- **Safety considerations:** Specialist instructions encourage responsible advice and professional escalation where appropriate.

## Architecture

AgriAssist uses a central orchestrator and five specialist agents.

```text
                    USER
                      |
                      v
              AGRIASSIST APP
                  (Gradio)
                      |
                      v
              INPUT VALIDATION
                      |
                      v
             AGENT ORCHESTRATOR
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       FARMING      CROP HEALTH  LIVESTOCK
       ADVISOR      SPECIALIST   SPECIALIST
          |
          +-----------------------+
          |                       |
          v                       v
    FARM BUSINESS &         AGRICULTURAL
    MARKET SPECIALIST       SUPPORT SPECIALIST
          |
          v
     FERTILIZER BUDGET
       CALCULATOR
```

The orchestrator uses the OpenAI Agents SDK and exposes the specialist agents as tools. This allows it to select and consult relevant specialists while maintaining a unified response to the user.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| OpenAI Agents SDK | Agent creation and orchestration |
| Gradio | User interface |
| Python-dotenv | Environment variable management |
| Pytest | Automated testing |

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

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Sollieee/Agentic-AI-Engineering.git
cd Agentic-AI-Engineering/3_agents/3_agriassist
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the root of the repository and add:

```env
OPENAI_API_KEY=your_api_key_here
```


### 5. Run the application

```bash
python app.py
```

Gradio will provide a local URL where you can interact with AgriAssist.

## Testing

AgriAssist uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

The tests cover:

- Fertilizer budget calculations and input validation.
- Specialist routing.
- User input validation.
- Agent integration with the fertilizer calculator.
- Safety-related agent behaviour.



### Latest Test Results

| Metric | Result |
|---|---:|
| Tests collected | 18 |
| Tests passed | 18 |
| Tests failed | 0 |
| Execution time | 88.45 seconds |

## Current Development Status

The current implementation includes:

- A working Gradio chat application.
- Five specialist agents and a central orchestrator.
- Specialist routing through agent tools.
- A fertilizer budget calculator integrated with the Farm Business & Market Specialist.
- Input validation and agricultural safety instructions.
- Automated unit and live integration tests.

AgriAssist is an ongoing development project. Further improvements will focus on interface design, agent reliability, useful agricultural tools, and practical real-world capabilities.

## Project

Part of the **Agentic AI Engineering** learning and development portfolio.

GitHub: https://github.com/Sollieee/Agentic-AI-Engineering
