def build_prompt(event, budget, docs):

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an advanced AI Event Planner.

Event Type:
{event}

Budget:
₹{budget}

Prompt:
{context}

Generate:
1. Complete event planning strategy
2. Budget allocation
3. Timeline planning
4. Decoration ideas
5. Entertainment activities
6. Guest engagement ideas
7. Social media promotion ideas
8. Security arrangements
9. Sponsorship ideas if applicable
10. Modern trending event concepts
11. AI-powered smart suggestions
12. Vendor recommendations
13. Risk management plan

Make the response attractive, professional, modern, and well formatted.
"""

    return prompt