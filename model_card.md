# Model Card — Intelligent Music Recommendation System

## 1. System Information

| Category | Description |
|---|---|
| Project | Intelligent Music Recommendation System |
| Developer | Elliot Gutierrez |
| Course | AI110 — Applied AI Final Project |
| Original Project | Module 3 — Music Recommender Simulation |
| AI Approach | Rule-based agentic workflow |
| Recommendation Method | Content-based filtering |
| Dataset Size | 20 songs |
| Programming Language | Python |
| User Interface | Streamlit and CLI |
| Version | 1.0 |
| Date | December 2026 |

## 2. System Purpose

The purpose of this system is to provide personalized and explainable music recommendations based on individual listening preferences.

The system extends my original Module 3 project by introducing an agent capable of retrieving information, evaluating recommendation quality, and automatically adjusting its retrieval strategy.

Rather than simply returning recommendations, the system evaluates whether its results satisfy defined requirements and communicates when it cannot meet those expectations.

## 3. Intended Use

The system is intended for:

- Educational demonstrations of applied AI.
- Personalized music recommendation simulations.
- Exploring content-based filtering.
- Demonstrating agentic workflows.
- Studying explainable and responsible AI.
- Evaluating software reliability.

The system is not intended to replace commercial music recommendation platforms. Its dataset and recommendation capabilities are limited to an educational environment.

## 4. AI Decision-Making Process

The recommendation agent follows a structured plan, act, check, and adapt workflow.

1. Validate the user's preferences.
2. Begin with strict song retrieval.
3. Rank retrieved songs using weighted content-based filtering.
4. Evaluate the quantity and average quality of recommendations.
5. Broaden the retrieval strategy if requirements are not satisfied.
6. Return recommendations with explanations.
7. Provide a warning if the requested requirements cannot be met.

The agent is limited to three retrieval attempts to prevent uncontrolled execution.

The system is deterministic and does not use a trained neural network or external large language model during execution.

## 5. Dataset and Potential Biases

The dataset contains 20 songs represented through structured musical attributes, including genre, mood, energy, tempo, valence, danceability, and acousticness.

Several potential biases exist within this dataset and recommendation approach.

### Representation Bias

Some genres and moods are represented more frequently than others. Consequently, users who prefer underrepresented genres may receive fewer relevant recommendations.

### Scoring Bias

Genre and mood receive three points each, while energy and tempo receive two points each.

These weights reflect design decisions rather than preferences learned from actual listening behavior. Users who prioritize tempo or energy more heavily may disagree with the resulting recommendations.

### Cultural and Subjective Bias

Musical moods and genres can be interpreted differently across individuals and cultures. Categorizing a song as happy, sad, or intense does not guarantee that every listener will perceive it that way.

### Popularity and Diversity Limitations

The current system does not evaluate popularity, cultural representation, artist diversity, or long-term listening satisfaction.

These limitations prevent the system from being considered a comprehensive real-world recommendation platform.

## 6. Evaluation and Reliability

### Automated Testing

The original Module 3 project contained two automated tests. The final project expands this to 14 automated tests.

The tests evaluate:

- Recommendation ranking.
- Explanation generation.
- Automatic retrieval refinement.
- Recommendation quantity.
- Invalid energy values.
- Invalid tempo values.
- Missing preferences.
- Empty datasets.
- Invalid recommendation counts.
- Recommendation consistency.
- Safe fallback behavior.
- Unsupported preferences.
- Valid recommendation scores.

Recorded results:

- Total tests: 14
- Passed: 14
- Failed: 0
- Test pass rate: 100%

The complete results are available in `reliability_test_results.txt`.

### Structured Evaluation

| Scenario | Average Score | Result |
|---|---:|---|
| High-Energy Pop | 6.14/10 | Quality passed |
| Chill Lofi | 9.83/10 | Quality passed |
| Intense Rock | 9.94/10 | Quality passed |
| Conflicting Preferences | 4.77/10 | Safe fallback |
| Unsupported Preferences | 3.64/10 | Safe fallback |
| Invalid Energy | N/A | Input rejected |

Three of five valid recommendation requests satisfied the default quality threshold, resulting in a 60% quality acceptance rate across the selected scenarios.

The other two requests produced warnings instead of incorrectly claiming that their quality requirements had been satisfied.

The invalid energy request was successfully rejected.

These results demonstrate system behavior under controlled conditions, not general recommendation accuracy or actual listener satisfaction.

The complete experiment results are available in `final_evaluation_results.txt`.

## 7. Observed Failures and Lessons Learned

The system encountered difficulties when users requested combinations of preferences that were poorly represented in the dataset.

For example, the conflicting R&B preference scenario achieved an average recommendation score of only 4.77 out of 10.

Unsupported genre and mood preferences produced an average score of 3.64 out of 10.

These experiments demonstrated that adaptive retrieval cannot compensate completely for insufficient dataset coverage.

Another limitation was observed during the high-energy pop experiment. Although the average recommendation score exceeded the acceptance threshold, two individual recommendations scored below 4 out of 10.

This demonstrates that an average quality threshold can conceal individual weak recommendations.

The system therefore distinguishes between overall quality assessment and individual recommendation scores.
### What Surprised Me During Reliability Testing

What surprised me most was that all 14 automated tests passed, yet some recommendations still received low match scores.

For example, the high-energy pop experiment passed the overall quality assessment with an average score of 6.14 out of 10, even though two individual recommendations scored below 4 out of 10.

This taught me that passing automated tests does not necessarily mean an AI system produces high-quality results in every situation. Reliable AI requires multiple evaluation methods, transparent limitations, and human judgment.

## 8. Responsible AI and Guardrails

The system incorporates several protections to improve reliability and transparency:

- Validation of required user preferences.
- Normalization of text inputs.
- Rejection of invalid energy and tempo values.
- Rejection of non-finite numerical preferences.
- Empty dataset protection.
- Validation of recommendation quantity.
- A maximum of three retrieval attempts.
- Warnings when quality requirements are not met.
- Explanations for recommended songs.
- Logging of agent decisions.

The system communicates its limitations rather than presenting every recommendation as a successful result.

Recommendation scores represent weighted preference similarity. They should not be interpreted as statistically calibrated 
confidence values.
### Potential Misuse and Prevention

Although the system is designed for music recommendations, it could be misused by presenting its recommendation scores as scientifically validated confidence levels or using its limited dataset to make broad assumptions about an individual's musical preferences.

To prevent this, the system provides transparent recommendation explanations, individual match scores, and warnings when quality requirements are not satisfied.

The application also validates user inputs and limits the agent to three retrieval attempts to prevent uncontrolled execution.

Users should understand that the system is an educational prototype rather than a commercial recommendation platform. Its recommendations should support human decision-making rather than replace personal judgment.

## 9. Human Oversight

Users remain responsible for determining whether the recommendations satisfy their personal preferences.

The Streamlit interface provides individual match scores, recommendation explanations, quality warnings, and agent decision history to support human review.

Automated testing verifies expected software behavior, while structured experiments expose weaknesses under challenging conditions.

A formal human evaluation study has not been conducted. Future evaluations should collect feedback from multiple listeners to determine whether the recommendations are genuinely useful.

## 10. Privacy Considerations

The recommendation system runs locally and does not require an external AI API or user account.

The application processes manually entered music preferences and does not require access to personal listening histories, financial information, or other sensitive personal data.

The current implementation does not include a persistent user-profile database.

## 11. AI Collaboration Reflection

During development, I collaborated with ChatGPT to help understand assignment requirements, plan the architecture, implement modular Python components, troubleshoot development steps, and design reliability tests.

The development process involved executing commands locally, testing the implementation, reviewing terminal outputs, and maintaining meaningful Git commits throughout the project.

### AI Suggestion Accepted

One suggestion I accepted was introducing an adaptive retrieval workflow with strict, relaxed, and broad search strategies.

This approach transformed the original fixed recommendation process into an agentic workflow that could evaluate its results and automatically adjust its behavior.

The implementation was verified through automated tests and structured evaluation experiments.

### AI Suggestion Rejected or Revised

During development, one suggestion I revised was the idea of expanding the project into a more complicated AI system with additional features like retrieval-augmented generation or natural-language processing. I decided not to go in that direction because I wanted the project to stay reproducible, understandable, and easy to test. Instead, I focused on building a rule-based agentic workflow with retrieval strategies, guardrails, and reliability testing. This decision made the final system more practical for the assignment and easier to explain clearly.

### Critical Evaluation of AI Assistance

AI-generated suggestions and code should not automatically be assumed to be correct. Testing is necessary to verify that the implementation behaves as intended.

The evaluation experiments demonstrated that passing automated tests does not guarantee that every recommendation will be relevant.

This reinforced the importance of distinguishing between functional software, measurable reliability, and actual user satisfaction.

## 12. System Limitations

- The dataset is limited to 20 songs.
- Genre and mood classifications are subjective.
- Recommendation weights are manually assigned.
- The system does not learn from listening behavior.
- The system cannot interpret unrestricted natural-language requests.
- The agent uses predefined decision rules.
- Average quality scores may conceal weak individual recommendations.
- Formal user satisfaction testing has not been performed.
- Performance on a larger real-world dataset has not been established.

## 13. Future Improvements

Potential improvements include:

- Expanding the dataset with real-world music information.
- Incorporating individual song-quality thresholds.
- Collecting listener feedback.
- Supporting collaborative filtering.
- Improving recommendation diversity.
- Introducing natural-language preference interpretation.
- Evaluating scoring weights using actual user preferences.
- Conducting formal human evaluation studies.

## 14. Conclusion

This project demonstrates how an existing recommendation algorithm can be extended into an applied AI system through modular architecture, agentic decision-making, responsible design, and structured evaluation.

A trustworthy AI system should not only provide useful results but also explain its decisions, recognize its limitations, and handle unexpected situations responsibly.

The final system provides a foundation for developing more advanced, reliable, and explainable recommendation technologies.