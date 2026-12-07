# Intelligent Music Recommendation System

An explainable, adaptive music recommendation system that uses content-based filtering, agentic decision-making, intelligent retrieval, and reliability guardrails to generate personalized music recommendations.

## Project Overview

This project demonstrates how a traditional recommendation algorithm can be extended into an applied AI system capable of evaluating its own results, adapting its search strategy, and communicating its limitations to users.

The system provides an interactive Streamlit web application and a command-line interface where users can specify their music preferences and receive ranked recommendations with understandable explanations.

## Original Project: Module 3 – Music Recommender Simulation

This project is an extension of my AI110 Module 3 Music Recommender Simulation. The original project used content-based filtering to recommend songs based on genre, mood, energy, and tempo.

Although the original system could rank songs and explain its recommendations, it followed a fixed recommendation process. This final project introduces an adaptive agentic workflow that evaluates recommendation quality, changes retrieval strategies, and handles unexpected inputs responsibly.

## Key Features

- Interactive Streamlit web interface.
- Personalized music recommendations.
- Rule-based agentic decision-making.
- Adaptive retrieval strategies.
- Weighted content-based filtering.
- Explainable recommendation scores.
- Input validation and guardrails.
- Automatic fallback behavior.
- Agent decision logging.
- Automated reliability testing.
- Reproducible evaluation experiments.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Pandas | Available data-processing dependency |
| Pytest | Automated reliability testing |
| CSV | Structured music dataset |
| Mermaid | System architecture documentation |
| Git and GitHub | Version control |
| VS Code and WSL Ubuntu | Development environment |

## System Architecture

![System Architecture](assets/architecture.png)

[View Mermaid Architecture Source](diagrams/architecture.mmd)

The application follows a modular architecture in which user preferences are validated before being processed by the recommendation agent.

The agent selects a retrieval strategy, retrieves candidate songs from the dataset, ranks them using the existing scoring algorithm, and evaluates whether the recommendations satisfy quantity and quality requirements.

When the requirements are not satisfied, the agent automatically broadens its search. If all available strategies are exhausted, the system returns the best available recommendations with a warning.

Users can inspect recommendation explanations and decision history. Automated tests and structured experiments provide additional verification of system behavior.

## Agentic Workflow

The system follows four main stages:

1. **Plan:** Select an initial retrieval strategy.
2. **Act:** Retrieve candidate songs and calculate recommendation scores.
3. **Check:** Evaluate recommendation quantity and average match quality.
4. **Adapt:** Broaden the search if the requirements are not satisfied.

The agent supports three retrieval strategies:

| Strategy | Description |
|---|---|
| Strict | Retrieves songs matching both preferred genre and mood. |
| Relaxed | Retrieves songs matching either preferred genre or mood. |
| Broad | Searches the complete dataset. |

The agent begins with strict retrieval and progressively broadens its search when necessary. The workflow is limited to three attempts to prevent infinite refinement loops.

## Recommendation Scoring

The system uses a weighted content-based filtering algorithm.

| Characteristic | Maximum Points |
|---|---:|
| Genre match | 3 |
| Mood match | 3 |
| Energy similarity | 2 |
| Tempo similarity | 2 |
| Total | 10 |

Songs are ranked according to their weighted similarity to the user's preferences.

The default acceptance threshold is an average recommendation score of 6.0 out of 10. The Streamlit interface allows users to adjust this threshold.

These scores represent preference similarity rather than statistically calibrated confidence or prediction accuracy.

## Dataset

The system uses a structured dataset containing 20 songs with the following attributes:

- Song ID
- Title
- Artist
- Genre
- Mood
- Energy
- Tempo in BPM
- Valence
- Danceability
- Acousticness

The dataset is intended for educational simulation. The current agent primarily uses genre, mood, energy, and tempo when calculating recommendation scores.

## Project Structure

```text
intelligent-music-recommender/
├── assets/
│   └── architecture.png
├── diagrams/
│   └── architecture.mmd
├── data/
│   └── songs.csv
├── src/
│   ├── main.py
│   ├── recommender.py
│   ├── agent.py
│   ├── retrieval.py
│   ├── guardrails.py
│   └── evaluation.py
├── tests/
│   ├── test_agent.py
│   └── test_recommender.py
├── app.py
├── README.md
├── model_card.md
├── requirements.txt
├── reliability_test_results.txt
└── final_evaluation_results.txt
```

Additional files from the original Module 3 project are preserved in the repository.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/elOHel65/intelligent-music-recommender.git
cd intelligent-music-recommender
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

Linux, macOS, or WSL:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch the web application

```bash
python -m streamlit run app.py
```

Open the application in a browser:

http://localhost:8501

No external AI API or API key is required.

## Command-Line Interface

The application can also be executed directly from the terminal:

```bash
python -m src.main
```

Users will be prompted to enter their preferred genre, mood, energy, tempo, and number of recommendations.

## Sample Interactions

The following examples are based on actual structured evaluation results.

### Example 1: High-Energy Pop

Input:

```text
Genre: pop
Mood: happy
Energy: 0.8
Tempo: 120 BPM
Requested recommendations: 5
```

Output excerpt:

```text
Final strategy: broad
Attempts: 3
Average score: 6.14
Quality passed: True

1. Sunrise City - 9.92/10
2. Rooftop Lights - 6.84/10
3. Gym Hero - 6.50/10
4. Luna Bailando - 3.74/10
5. Night Drive Loop - 3.70/10
```

The agent automatically broadened its search because strict and relaxed retrieval did not provide enough candidates.

### Example 2: Chill Lofi

Input:

```text
Genre: lofi
Mood: chill
Energy: 0.4
Tempo: 80 BPM
Requested recommendations: 2
```

Output excerpt:

```text
Final strategy: strict
Attempts: 1
Average score: 9.83
Quality passed: True

1. Midnight Coding - 9.92/10
2. Library Rain - 9.74/10
```

The agent successfully satisfied the user's preferences without requiring additional retrieval attempts.

### Example 3: Unsupported Preferences

Input:

```text
Genre: unknown
Mood: unknown
Energy: 0.5
Tempo: 100 BPM
Requested recommendations: 5
```

Output excerpt:

```text
Final strategy: broad
Attempts: 3
Average score: 3.64
Quality passed: False

Warning: Best available recommendations returned,
but not all quality requirements were satisfied.
```

The agent acknowledged that it could not fully satisfy the request instead of presenting weak recommendations as successful matches.

### Example 4: Invalid User Input

Input:

```text
Genre: pop
Mood: happy
Energy: 1.5
Tempo: 120 BPM
Requested recommendations: 5
```

Output:

```text
Guardrail activated: Energy must be between 0 and 1.
```

The guardrail prevented invalid preferences from reaching the recommendation engine.

## Reliability and Evaluation

The original project contained two automated tests. The final project expands this to 14 tests covering recommendation behavior, agentic refinement, guardrails, consistency, and fallback handling.

Run the automated tests:

```bash
python -m pytest -v
```

Recorded result:

```text
14 passed in 0.05s
```

The system passed all 14 automated tests during the recorded development run.

### Structured Evaluation Results

Run the evaluation module:

```bash
python -m src.evaluation
```

| Scenario | Strategy | Attempts | Average Score | Outcome |
|---|---|---:|---:|---|
| High-Energy Pop | Broad | 3 | 6.14 | Quality passed |
| Chill Lofi | Strict | 1 | 9.83 | Quality passed |
| Intense Rock | Strict | 1 | 9.94 | Quality passed |
| Conflicting Preferences | Broad | 3 | 4.77 | Safe fallback |
| Unsupported Preferences | Broad | 3 | 3.64 | Safe fallback |
| Invalid Energy | Blocked | 0 | N/A | Guardrail activated |

Three of the five valid recommendation requests satisfied the default quality threshold, producing a 60% quality acceptance rate across these selected scenarios.

All six scenarios demonstrated the intended system behavior, including appropriate warnings and input rejection.

These results measure behavior against the system's designed rules. They do not establish real-world listener satisfaction or general recommendation accuracy.

### Reproducible Execution Evidence

- [Automated Test Results](reliability_test_results.txt)
- [Structured Evaluation Results](final_evaluation_results.txt)

## Guardrails and Responsible AI

The application implements several reliability protections:

- Required preference validation.
- Energy range validation between 0 and 1.
- Tempo range validation between 20 and 300 BPM.
- Rejection of empty datasets.
- Validation of recommendation quantity.
- Rejection of non-finite numerical preferences.
- Limited retrieval attempts.
- Warnings for insufficient recommendation quality.
- Transparent recommendation explanations.
- Agent decision logging.

The system communicates when its recommendations do not satisfy the selected quality requirements.

## Design Decisions and Trade-offs

### Modular Architecture

The agent, retrieval component, guardrails, scoring engine, and evaluation module are separated to improve maintainability, readability, and testability.

### Rule-Based Agent

A deterministic agentic workflow was selected instead of an external large language model. This reduces operational costs, eliminates API dependencies, and makes system decisions easier to reproduce and explain.

However, the system cannot independently learn new music preferences or understand unrestricted natural-language requests.

### Adaptive Retrieval

Strict retrieval prioritizes strong categorical matches. Broader retrieval increases recommendation availability but may introduce less relevant songs.

### Average Quality Threshold

The average-score threshold provides a measurable acceptance criterion. However, a high average can conceal individual recommendations with weaker scores.

### Dataset Size

A small dataset makes experiments easier to reproduce but limits recommendation diversity and real-world applicability.

## Known Limitations

- The dataset contains only 20 songs.
- Music preferences are represented using a limited number of attributes.
- The recommendation algorithm does not learn from user feedback.
- The agent uses predefined rules rather than a trained neural network.
- Recommendation scores do not represent statistical confidence.
- Average quality scores may conceal individual weak recommendations.
- Listener satisfaction has not been evaluated through a formal user study.

## Future Improvements

Potential extensions include:

- Integrating a larger real-world music dataset.
- Incorporating user listening history.
- Implementing collaborative filtering.
- Adding natural-language preference interpretation.
- Introducing individual recommendation quality thresholds.
- Improving recommendation diversity.
- Incorporating user feedback and adaptive learning.

## Reflection

This project illustrates how an existing recommendation algorithm can be extended into a more complete applied AI system through modular design, decision-making, validation, and structured evaluation.

The development process highlights the importance of evaluating system behavior rather than relying solely on successful outputs. A trustworthy recommendation system should explain its decisions, handle unexpected inputs, and acknowledge its limitations.

Additional responsible AI considerations and collaboration reflections are documented in the [Model Card](model_card.md).

## Author

**Elliot Gutierrez**

Computer Science — California State University, Dominguez Hills

AI110 Final Project — Applied AI System

December 2026

## Portfolio Reflection — What This Project Says About Me as an AI Engineer

This project demonstrates my ability to take an existing software application and transform it into a more advanced applied AI system. Throughout development, I gained experience with agentic workflows, modular Python development, system architecture, input validation, and reliability testing.

As an aspiring AI and software engineer, I want to build systems that are not only functional but also reliable, understandable, and responsible. This project taught me the importance of testing AI behavior, understanding its limitations, and making thoughtful engineering decisions. I am eager to continue developing my technical skills, learn from experienced engineers, and contribute to meaningful real-world AI applications.

**GitHub Repository:** https://github.com/elOHel65/intelligent-music-recommender