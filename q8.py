prompt_a = """
I am a marketing manager at a retail company and we have just finished 
a three-month campaign. My team has collected customer feedback through 
an online survey and we now have about 500 responses stored in a 
spreadsheet. Each response includes the customer's age group, the 
product they purchased, their satisfaction rating from 1 to 5, and a 
short written comment. I need to present the findings to our CEO next 
Friday in a way that is easy to understand. Can you analyse this data 
for me, highlight which age groups and products have the lowest 
satisfaction scores, identify the most common complaints from the 
written comments, and summarise everything in a short paragraph I can 
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1
# Read both prompts above carefully, then answer the questions below as comments.

# Q8a: Which prompt do you think will get a better response from an AI?
# Your answer: Prompt B will get a better response from an AI.

# Q8b: Give TWO reasons to support your choice.
# Your answer (Reason 1): Prompt B is more structured because it clearly defines the role, task, data, steps, audience, and constraints.
# Your answer (Reason 2): Prompt B tells the AI exactly what to do and what output format to aim for, which reduces ambiguity and improves relevance.

# Q8c: What is ONE strength of the prompt you did NOT choose?
# Your answer: Prompt A is stronger in context because it describes the real business situation and the audience more naturally, which can help the AI tailor the tone for a CEO presentation.


# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
# Your answer:
# I would rewrite Prompt A by borrowing Prompt B's explicit "Role", "Steps", and "Constraints" structure.
# Why: this makes the request clearer and more actionable for the AI while keeping the business context from Prompt A.

rewritten_prompt = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse the 500 survey responses from the three-month campaign.
Data: Each response includes age group, product purchased, satisfaction rating (1-5), and written comments.
Steps:
1. Identify the age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise the findings in a concise executive summary for a CEO presentation on Friday.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise, easy to understand, and free of technical jargon.
"""
