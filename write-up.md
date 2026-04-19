### Design Rationale: Daily Reflection Tree

# 1. Objective

The goal of this reflection tree is to guide employees through a structured end-of-day reflection that increases:

Awareness of personal agency (Locus)
Shift from entitlement to contribution (Orientation)
Expansion of perspective beyond self (Radius)

The system is fully deterministic, ensuring consistency, auditability, and reliability.

# 2. Question Design Philosophy

The core principle was to make the interaction feel like a guided conversation, not a survey.

Each question:

Uses simple, relatable language
Anchors in real workplace situations
Avoids abstract psychological terminology
Forces meaningful choice between options

For example:
Instead of asking “Do you have an internal locus of control?”, the tree asks:

“When things didn’t go as planned, what did you do?”

This makes the reflection experiential rather than theoretical.

# 3. Axis-wise Design
# Axis 1: Locus (Victim vs Victor)

This section focuses on identifying whether the employee:

Takes ownership of outcomes
Recognizes their role in events

Design choices:

Early branching based on emotional tone (productive vs stressful)
Separate paths for “high agency” vs “low agency” mindsets
Reflection avoids blame, instead nudges awareness of choice

Trade-off:

Simplified agency detection using discrete options instead of nuanced scales
# Axis 2: Orientation (Contribution vs Entitlement)

This section surfaces whether the employee:

Focused on giving vs receiving
Took initiative vs compared effort

Design choices:

Three-way branching: contribution / neutral / entitlement
Inclusion of a neutral path to avoid forcing polarity
Reflection reframes entitlement without moral judgment

Trade-off:

Neutral category reduces sharp classification but improves realism
# Axis 3: Radius (Self vs Others)

This section expands perspective:

From self → tasks → team → users

Design choices:

Progressive widening of concern
Questions explicitly anchor attention on “who was affected”
Final reflection emphasizes meaning through impact

Trade-off:

Binary branching (self vs others) simplifies what is actually a spectrum
# 4. Branching Logic

The tree uses:

Decision nodes for deterministic routing
Signals to accumulate axis tendencies
Separate reflections per branch instead of generic feedback

Key principle:

Different mindsets should experience different conversations.

This avoids the “one-size-fits-all” reflection problem.

# 5. Tone and Psychological Safety

The tone is intentionally:

Non-judgmental
Observational rather than prescriptive
Framed as a “colleague”, not authority

Examples:

Instead of “You should take responsibility”
The system says: “There were moments where your choices mattered”

This ensures:

No defensiveness
Higher honesty in responses
# 6. Determinism vs Flexibility

The system is fully deterministic:

No randomness
No LLM usage at runtime
Fixed options and predefined reflections

Trade-off:

Less personalization vs AI systems
But gains in consistency and reliability
# 7. Improvements (Future Work)

With more time, I would:

Add multi-day memory
Introduce pattern tracking across sessions
Refine signal weighting (currently equal weights)
Expand Axis 3 into a 4-level gradient instead of binary
Add contextual “micro-actions” in summary
# 8. Sources and Inspiration
Rotter’s Locus of Control (1954)
Carol Dweck’s Growth Mindset (2006)
Organizational Citizenship Behavior (Organ, 1988)
Psychological Entitlement (Campbell et al., 2004)
Maslow’s Self-Transcendence (1969)