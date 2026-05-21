# Slide 1: Title

## From Sensing to Sense-Making

### A Framework for On-Person Intelligence with Wearable Biosensors and Edge LLMs

**Paper:** Tad T. Brunye, Mitchell V. Petrimoulx, and Julie A. Cantelon. *Sensors* 2026, 26(7), 2034.  
**DOI:** https://doi.org/10.3390/s26072034

**Presentation mission:** Explain the research problem, methodology, key technological advancements, proposed framework, limitations, and future outlook.

**Assignment fit:** Selected theme: wearable biosensors / AI-enabled digital health. The article was published in 2026, within the required 2023-2026 window, and the deck contains at least 15 slides.

**Speaker notes:**  
This presentation explains a Perspective article about the next step for wearable biosensors. The authors argue that collecting physiological data is no longer the hardest problem. The harder problem is turning noisy, uncertain, real-world sensor streams into useful decisions at the exact moment a person needs support.

---

# Slide 2: Why This Paper Matters

## The bottleneck is no longer data collection

- Wearables can now stream continuous physiological and behavioral data outside the lab.
- Common sensors include heart rate, HRV, PPG, EDA, accelerometry, skin temperature, respiration, sleep sensing, EEG, and eye tracking.
- Many systems still end at dashboards, summary scores, or threshold alarms.
- In high-stakes work, users often lack time and attention to interpret ambiguous data.

**Speaker notes:**  
The authors frame the central problem very clearly: users are not suffering from a lack of data. They are suffering from a lack of timely, trustworthy interpretation. A firefighter, pilot, soldier, or industrial worker cannot stop during a critical task to analyze multiple sensor graphs.

---

# Slide 3: Research Problem

## How can wearable biosensors become decision-support partners?

- Raw sensor streams are noisy and context dependent.
- A physiological signal rarely has one simple meaning.
- A high heart rate could reflect stress, exercise, heat, dehydration, or task demand.
- Poor contact, sweat, motion, temperature, and electromagnetic noise can distort measurements.
- Systems must decide when to alert, when to defer, and when to abstain.

**Speaker notes:**  
The research problem is not just technical. It is sociotechnical. The system must understand signals, uncertainty, context, user attention, privacy, and autonomy at the same time.

---

# Slide 4: Main Claim

## Local, uncertainty-aware reasoning is required for trustworthy augmentation

- The authors argue for on-person cognitive co-pilots.
- These systems would combine:
  - multimodal sensing,
  - probabilistic state estimation,
  - local LLM-based contextual reasoning,
  - attention-aware recommendations.
- Cloud dependency is risky in isolated, confined, and extreme environments.
- Trust depends on knowing not only what the system predicts, but how uncertain it is.

**Speaker notes:**  
The article's core claim is architectural: if wearable AI is going to be useful in high-stakes settings, it must reason locally, preserve uncertainty, and avoid overconfident advice.

---

# Slide 5: Methodology of the Paper

## A Perspective article and conceptual synthesis

- The paper does not report a new experiment, clinical trial, or dataset.
- It synthesizes existing research from:
  - wearable biosensors,
  - edge computing,
  - TinyML,
  - probabilistic inference,
  - local and open-weight LLMs,
  - human-automation interaction,
  - cognitive engineering,
  - AI governance and privacy.
- The authors propose a layered technical framework and research agenda.

**Speaker notes:**  
This is important for accuracy. The methodology is not a lab protocol. It is a review-based conceptual framework. The authors connect separate literatures and organize them into a practical architecture for future systems.

---

# Slide 6: Why Edge Computing Is Central

## Edge processing is not just faster; it is trust enabling

- Edge computing processes data near the source.
- This reduces latency and bandwidth needs.
- It improves robustness when networks are unavailable or unreliable.
- It can reduce privacy risks by avoiding continuous off-person transmission of raw biometric data.
- It fits environments such as submarines, mines, disaster zones, and contested operations.

**Speaker notes:**  
Edge computing matters because some environments cannot depend on the cloud. Even when the network works, sending raw biometrics away from the body creates privacy and governance problems.

---

# Slide 7: The Four-Layer Framework

## From sensor data to action

1. **Layer 1: Multimodal sensing**  
   Collect physiological, behavioral, task, and environmental signals.

2. **Layer 2: Probabilistic state estimation**  
   Convert signals into uncertain estimates of user state.

3. **Layer 3: State-to-insight reasoning**  
   Use grounded local reasoning to generate options and explanations.

4. **Layer 4: Insight-to-action intervention**  
   Decide whether, when, and how to communicate with the user.

**Speaker notes:**  
The paper's main contribution is the integration of these four layers. Existing research often treats sensing, inference, explanation, and intervention separately. The authors argue they must be designed as one system.

---

# Slide 8: Layer 1 - Multimodal Sensing

## Sensors must measure data quality, not only data

- Physiological streams may include PPG, HR/HRV, EDA, skin temperature, respiration, EEG, and biochemical signals.
- Behavioral and contextual streams may include IMU movement, task events, location, and environmental measurements.
- E-textiles and smart garments can support distributed, less obtrusive sensing.
- Sweat-based and other biochemical sensors are advancing, but field reliability remains difficult.
- Layer 1 should output both sensor observations and signal-quality metadata.

**Speaker notes:**  
The key point is quality awareness. A sensor should not simply say "heart rate is high." It should also say whether contact quality was good, motion artifact was likely, data were missing, or the environment interfered.

---

# Slide 9: Layer 2 - Probabilistic State Estimates

## The system should estimate states with uncertainty

- Raw signals are transformed into latent states such as fatigue, heat strain, stress, cognitive load, hydration, or motor stability.
- Classical feature-based methods remain useful because they are efficient and interpretable.
- Deep learning models can capture complex patterns but may fail under real-world distribution shift.
- The authors emphasize fusion, calibration, drift detection, and abstention.
- A safe system should say "I do not know" when signal quality or confidence is too low.

**Speaker notes:**  
Layer 2 is where the system moves from data to meaning. But the authors warn against single deterministic labels. A field system needs confidence intervals, drift flags, and an explicit no-recommendation option.

---

# Slide 10: Layer 3 - From States to Insights

## Local LLMs should synthesize, not replace inference

- The LLM should not directly infer physiology from raw sensor data.
- Its role is to interpret structured state outputs from Layer 2.
- It can combine user state with task phase, role constraints, environmental hazards, and trusted local guidance.
- It can generate options, tradeoffs, concise explanations, and audit trails.
- It must be grounded through retrieval, tools, strict schemas, and refusal behavior.

**Speaker notes:**  
The authors are careful here. They are not saying an LLM should look at messy sensor streams and guess what is happening. The LLM should receive structured evidence and turn it into context-sensitive guidance.

---

# Slide 11: Layer 4 - From Insight to Action

## The hardest design question may be when to interrupt

- Alerts can help, but they can also create alarm fatigue.
- False positives increase workload and reduce trust.
- False negatives create false reassurance.
- Badly timed prompts can disrupt attention during critical moments.
- The system needs an intervention policy: alert, defer, query, log silently, or abstain.

**Speaker notes:**  
This layer connects technology to human performance. The best prediction can still be harmful if it arrives at the wrong time, in the wrong modality, or with too much confidence.

---

# Slide 12: What Is a Cognitive Co-Pilot?

## A bounded reasoning partner, not a replacement for judgment

- A cognitive co-pilot continuously integrates sensing, inference, reasoning, and presentation.
- It reduces interpretive burden by turning uncertain signals into structured guidance.
- It preserves human autonomy through user control, feedback, and override.
- It can support natural-language dialog, personalization, tunable thresholds, and after-action review.
- It should promote calibrated trust rather than blind reliance.

**Speaker notes:**  
The system is a co-pilot because it supports the user, but does not take over the user's judgment. The authors want a bounded partner that manages uncertainty, timing, and attention.

---

# Slide 13: Recent Technological Advancements

## Why this framework is becoming feasible now

- Mature wearable sensing: more reliable physiological and behavioral streams.
- TinyML and embedded inference: compact models running within tight power budgets.
- Edge AI accelerators: more local processing on mobile and wearable hardware.
- Open-weight LLMs: local reasoning is becoming more realistic.
- Quantization and compression: methods such as GPTQ and AWQ reduce model size.
- Retrieval-augmented generation: local documents and rules can ground recommendations.
- Privacy-preserving learning: federated learning, secure enclaves, and differential privacy can reduce data exposure.

**Speaker notes:**  
The framework depends on several technical trends converging. None of them alone solves the problem. The opportunity comes from combining sensing, efficient inference, local language models, and privacy-aware architecture.

---

# Slide 14: Example Deployment Architecture

## Split the work across wearable and companion devices

- A smartwatch or chest-worn sensor performs continuous sensing and lightweight preprocessing.
- The wearable computes short-window features and signal-quality summaries.
- A phone, body-worn computer, or vehicle-mounted edge processor performs state estimation.
- Local reasoning is event-triggered, not always-on.
- Layer 3 may use a compressed LLM, smaller reasoning model, or hybrid rules-plus-retrieval system.

**Speaker notes:**  
The paper does not assume that a watch can run everything. The practical architecture is distributed. The most time-sensitive work stays near the sensor, while heavier reasoning moves to the most capable local device.

---

# Slide 15: Example Walkthroughs

## Three possible outcomes: recommend, defer, abstain

- **Recommend:** heat-strain risk is elevated with moderate-to-high confidence; the system suggests a short cooling/rest opportunity at the next feasible task boundary.
- **Defer:** workload or stress is elevated, but the user is in a critical task phase, so the system avoids interrupting and may log the event.
- **Abstain:** signal quality is poor or uncertainty is too high; the system requests sensor adjustment or continues monitoring without advice.
- A useful co-pilot is not defined by how often it recommends action.
- It is defined by whether it chooses the right intervention level for the available evidence.

**Speaker notes:**  
This slide is useful because it shows that silence can be a correct system behavior. Trustworthy systems must know when not to act.

---

# Slide 16: Practical Limitations

## Deployment constraints remain substantial

- Physiological baselines vary across users.
- Field conditions change because of heat, dehydration, fatigue, sleep loss, altitude, stimulants, motion, and task demands.
- Models can degrade when the deployment environment differs from training data.
- Missing or contaminated data are normal in the field.
- Edge devices face limits in battery life, memory, latency, bandwidth, and thermal performance.
- Purely generative outputs may be too risky in safety-critical environments.

**Speaker notes:**  
The authors are optimistic, but not naive. The framework is feasible only if designers treat drift, noise, missingness, and resource limits as central design constraints.

---

# Slide 17: Governance, Privacy, and Autonomy

## Local processing reduces risk but does not remove it

- Wearable biosensing can become surveillance if governance is weak.
- Key questions include data ownership, access, consent, retention, and use of readiness estimates.
- Readiness scores could affect assignments, discipline, insurance, employment, or medical decisions.
- NIST AI Risk Management and Privacy frameworks offer useful governance anchors.
- Technical protections may include data minimization, secure enclaves, trusted execution environments, differential privacy, access controls, and audit logs.
- Autonomy requires opt-out paths where feasible, graded control, clear explanations, and user override.

**Speaker notes:**  
The ethical stakes are high because these systems monitor bodies and behavior. Local processing helps, but it is not enough. Governance must define who can see what, why, and with what consequences.

---

# Slide 18: Future Outlook and Research Agenda

## Progress must be measured by human-system performance

- Validate sensors under realistic motion, heat, sweat, poor contact, and environmental interference.
- Evaluate robustness under distribution shift, user variability, and changing task contexts.
- Treat uncertainty calibration and abstention as first-class outcomes.
- Test whether the system improves decision quality, workload, response time, trust calibration, and alert adherence.
- Study long-term effects on skill retention, reliance, complacency, and learning.
- Build systems that are reliable, auditable, privacy-preserving, and autonomy-supporting.

**Speaker notes:**  
The future outlook is broader than technical accuracy. The authors want evaluation to move from "does the model classify correctly?" to "does the human-system team perform better over time?"

---

# Slide 19: Take-Home Message

## The future of wearable biosensors is sense-making

- Wearable AI should not merely display physiological data.
- It should convert uncertain signals into context-aware, actionable, and appropriately timed support.
- Edge computing and local LLMs make this possible, but only with guardrails.
- The most important design principle is preserving uncertainty across the whole pipeline.
- The paper's contribution is a research agenda for trustworthy on-person cognitive co-pilots.

**Speaker notes:**  
The paper's big message is that sensing is only the beginning. The real goal is sense-making: helping people understand their state and choose better actions without overwhelming them or taking away their agency.

---

# References and Source Notes

- Brunye, T. T., Petrimoulx, M. V., & Cantelon, J. A. (2026). *From Sensing to Sense-Making: A Framework for On-Person Intelligence with Wearable Biosensors and Edge LLMs.* Sensors, 26(7), 2034. https://doi.org/10.3390/s26072034
- PubMed record: https://pubmed.ncbi.nlm.nih.gov/41977819/
- MDPI article page: https://www.mdpi.com/1424-8220/26/7/2034
- Course assignment file consulted for presentation requirements: *Project Assignment Topics.pdf*
- AI assistance disclosure: This Markdown presentation outline was drafted with AI assistance and should be reviewed, edited, and cited appropriately before submission.

**Optional closing note for presenter:**  
The article is best presented as a roadmap rather than a completed system. Its value is in showing what must be integrated before wearable biosensors and local AI can be trusted in demanding real-world environments.
