from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

# Initialize String Output Parser
parser = StrOutputParser()

# First prompt: Detailed report
template1 = PromptTemplate(template="Write a detailed report on {topic}", input_variables=["topic"])

# Second prompt: Summary
template2 = PromptTemplate(template="Write a 5-line summary of the following text:\n{text}", input_variables=["text"])

# Generate detailed report
prompt1 = template1.invoke({"topic": "Black Hole"})
result1 = model.invoke(prompt1)

print("\n--- Detailed Report ---")
print(parser.invoke(result1))

# Generate summary
prompt2 = template2.invoke({"text": result1.content})
result2 = model.invoke(prompt2)

print("\n--- Final Summary ---")
print(parser.invoke(result2))

#
# --- Detailed Report ---
# # Detailed Report on Black Holes

# ## Introduction

# Black holes are one of the most intriguing and enigmatic phenomena in the universe. They are regions in space where the gravitational pull is so strong that nothing, not even light, can escape from them. This report aims to provide a comprehensive overview of black holes, including their formation, types, properties, observational evidence, and significance in modern astrophysics.

# ## 1. Definition of Black Holes

# A black hole is defined as a point in space where the gravitational field is so intense that nothing can escape its pull. The boundary surrounding a black hole is called the event horizon, which marks the point of no return. Once an object crosses this boundary, it cannot escape the gravitational grip of the black hole.

# ## 2. Formation of Black Holes

# Black holes can form through several processes:

# ### 2.1 Stellar Black Holes

# The most common type of black hole is the stellar black hole, which forms from the remnants of a massive star after it has exhausted its nuclear fuel. The process involves:

# - **Stellar Evolution**: A massive star undergoes nuclear fusion, converting hydrogen into helium and eventually heavier elements.
# - **Supernova Explosion**: Once the star can no longer support nuclear fusion, it undergoes a supernova explosion, expelling its outer layers.
# - **Gravitational Collapse**: The core collapses under its own gravity, leading to the formation of a black hole if the remaining mass exceeds the Tolman-Oppenheimer-Volkoff limit (approximately 2-3 solar masses).

# ### 2.2 Supermassive Black Holes

# Supermassive black holes (SMBHs) are found at the centers of galaxies and can have masses ranging from millions to billions of solar masses. Their formation is still an area of active research, but several theories exist:

# - **Direct Collapse**: Massive gas clouds may collapse directly into a black hole without forming a star.
# - **Merger of Smaller Black Holes**: SMBHs may form through the merger of smaller black holes and the accretion of surrounding matter over time.

# ### 2.3 Intermediate Black Holes

# Intermediate black holes (IMBHs) are hypothesized to exist with masses between stellar and supermassive black holes. Their formation mechanisms are not well understood, but they may arise from the merging of stars in dense star clusters.

# ## 3. Types of Black Holes

# Black holes are generally classified into three main categories:

# ### 3.1 Stellar Black Holes

# - **Mass Range**: Typically 3 to 20 solar masses.
# - **Formation**: Result from the gravitational collapse of massive stars.

# ### 3.2 Supermassive Black Holes

# - **Mass Range**: Millions to billions of solar masses.
# - **Location**: Found at the centers of galaxies, including our Milky Way.

# ### 3.3 Intermediate Black Holes

# - **Mass Range**: Hundreds to thousands of solar masses.
# - **Location**: Proposed to exist in star clusters and possibly in the centers of dwarf galaxies.

# ### 3.4 Primordial Black Holes

# - **Formation**: Hypothetical black holes that may have formed in the early universe due to density fluctuations.
# - **Mass Range**: Can vary widely, from very small to very large.

# ## 4. Properties of Black Holes

# ### 4.1 Event Horizon

# The event horizon is the boundary surrounding a black hole. Once crossed, no information or matter can escape.

# ### 4.2 Singularity

# At the center of a black hole lies the singularity, a point where density becomes infinite, and the laws of physics as we know them break down.

# ### 4.3 No-Hair Theorem

# This theorem states that black holes can be completely described by only three properties: mass, charge, and angular momentum. All other information about the matter that formed a black hole is lost.

# ### 4.4 Hawking Radiation

# Proposed by physicist Stephen Hawking, this phenomenon suggests that black holes can emit radiation due to quantum effects near the event horizon, leading to the possibility of black hole evaporation over incredibly long timescales.

# ## 5. Observational Evidence

# Despite their nature of not emitting light, black holes can be detected through their interactions with surrounding matter. Some key observational methods include:

# ### 5.1 Accretion Disks

# Matter falling into a black hole forms an accretion disk, heating up and emitting X-rays and other radiation, which can be detected by telescopes.

# ### 5.2 Gravitational Waves

# The collision and merger of black holes produce ripples in spacetime known as gravitational waves. The first detection of gravitational waves by LIGO in 2015 provided direct evidence of black hole mergers.

# ### 5.3 Stellar Orbits

# Observations of stars orbiting an invisible mass at the center of galaxies, such as Sagittarius A* in the Milky Way, provide evidence for the existence of supermassive black holes.

# ## 6. Significance in Astrophysics

# Black holes play a crucial role in our understanding of the universe:

# - **Galaxy Formation**: SMBHs are believed to influence the formation and evolution of galaxies.
# - **Testing General Relativity**: Black holes provide a natural laboratory for testing the predictions of Einstein's theory of general relativity.
# - **Understanding Fundamental Physics**: The study of black holes raises questions about the nature of space, time, and the fundamental laws of physics.

# ## Conclusion

# Black holes remain one of the most fascinating subjects in astrophysics, challenging our understanding of the universe and the laws of physics. As observational techniques improve and theoretical models advance, our knowledge of black holes will continue to evolve, potentially unlocking new insights into the nature of reality itself. The ongoing research in this field promises to deepen our understanding of the cosmos and the fundamental forces that govern it.

# --- Final Summary ---
# This report provides a comprehensive overview of black holes, defining them as regions in space with gravitational pulls so strong that nothing can escape. It discusses their formation through processes like stellar evolution and supernova explosions, categorizing them into stellar, supermassive, intermediate, and hypothetical primordial black holes. Key properties include the event horizon, singularity, and Hawking radiation, while observational evidence is gathered through accretion disks, gravitational waves, and stellar orbits. The significance of black holes in astrophysics lies in their influence on galaxy formation, testing general relativity, and exploring fundamental physics.
