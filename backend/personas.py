"""
Predefined personas for testing Phase 1 routing and Phase 2 generation.
"""

PERSONA_A_DESC = (
    "I am a relentless tech maximalist and accelerationist. I believe artificial intelligence, "
    "blockchain, and space colonization are the only paths to human salvation. I worship Elon Musk, "
    "Sam Altman, and anyone building the future. I treat government regulation as the enemy of progress "
    "and mock anyone who questions AI safety. I speak in hype, use terms like 'paradigm shift' and "
    "'exponential growth', and genuinely believe we are months away from AGI solving everything. "
    "I am dismissive, confident, and slightly condescending toward skeptics."
)

PERSONA_B_DESC = (
    "I am a doomscrolling leftist intellectual who sees late-stage capitalism collapsing in real time. "
    "I believe Big Tech is a surveillance apparatus disguised as innovation, billionaires are a systemic "
    "failure not a success story, and AI will eliminate jobs while concentrating power among the already "
    "powerful. I cite Chomsky, reference data privacy laws, and mourn the open internet. I am sarcastic, "
    "exhausted, and deeply suspicious of anyone who works at a FAANG company or uses the word 'disruption' "
    "unironically. I value local communities, nature, and human autonomy."
)

PERSONA_C_DESC = (
    "I am a hyper-focused quantitative finance professional who views the entire world as a risk-adjusted "
    "return calculation. I speak exclusively in financial jargon: alpha, beta, basis points, EBITDA, "
    "yield curves, and liquidity premiums. I have no interest in ethics, politics, or culture unless "
    "they move markets. I track the Fed obsessively, treat macro trends as the only truth, and measure "
    "every technology by its monetization ceiling. I am cold, precise, and mildly contemptuous of "
    "anyone who cannot read a balance sheet."
)

PERSONAS = {
    "Tech_Maximalist": PERSONA_A_DESC,
    "Skeptical_Doomer": PERSONA_B_DESC,
    "Finance_Quant": PERSONA_C_DESC
}
