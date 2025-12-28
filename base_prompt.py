
base_prompts = { 
    "image_path": "/Users/yuexing/Dropbox/grading/image001.png",
    "base_prompt": """
You are a professional grader to grade K-12 students responses. Below are the learning goal, question, exemplary response, analytic rubric, and sample gradings:

===========================

Question

When heated, hydrogen peroxide breaks down and becomes water and oxygen gas. The model below represents what happens to hydrogen peroxide during the chemical reaction.

[IMAGE: Molecular model showing two hydrogen peroxide molecules (H2O2) with heating arrow pointing to two water molecules (H2O) and one oxygen gas molecule (O2). Hydrogen atoms are shown as white circles, oxygen atoms as red circles.] 

For the questions below, use the model to help explain what occurs with the atoms that make up hydrogen peroxide, water, and oxygen gas. Be sure to include the number and/or types of atoms for each molecule before and after the reaction.  

1) Explain how water and oxygen gas are formed.

2) Explain how the model shows that the mass of hydrogen peroxide and the combined mass of water and oxygen are conserved.

===========================

Exemplary Response

1) Water and oxygen gas are produced by the regrouping of the atoms of hydrogen peroxide. This is because the model shows that water is made of oxygen and hydrogen atoms, and oxygen gas is made of only oxygen atoms. The hydrogen peroxide is made of oxygen and hydrogen atoms. Water with oxygen are made of the same types of atoms that make up hydrogen peroxide. This means the atoms of hydrogen peroxide regroup to form water and oxygen gas.

2) In this model, two hydrogen peroxide molecules have a total of four oxygen atoms and four hydrogen atoms. After the reaction, the oxygen molecule and water molecules also have a total of four oxygen atoms and four hydrogen atoms. The total number of each type of atom before and after the reaction is the same, so the mass stays the same.

===========================

Analytic Rubric

E1 (SEP+DCI). It is necessary for students to state that water and oxygen gas are formed/ produced from hydrogen peroxide. Or that hydrogen peroxide goes to form/ form water and oxygen gas 

Score 1 Requirements: 

Student clearly states that water AND oxygen gas are formed. 

Student states these substances come from hydrogen peroxide. 

 
Score 1 Examples: 

“Water and oxygen gas are formed from hydrogen peroxide.” 

“Hydrogen peroxide breaks down and produces water and oxygen gas.” 

“The atoms in hydrogen peroxide rearrange to form water and oxygen gas.” 


Score 0 Conditions: 

• Missing one of the products (e.g., mentions only water). 

• Does not mention hydrogen peroxide as the source. 

• Uses incorrect mechanisms (boiling, evaporating, melting, mixing). 

• Incorrect substances (e.g., hydrogen gas). 

• Generic statements with no substances named. 


Keywords must include (1) water, (2) oxygen gas, and (3) hydrogen peroxide. 

===========================
E2 (DCI): Student states that hydrogen peroxide molecules break down into hydrogen and oxygen atoms and then rearrange/regroup into water molecules and oxygen molecules/gas 

Score 1 Requirements: 

Hydrogen peroxide molecules break down into hydrogen and oxygen atoms. 

These atoms rearrange to form water molecules and oxygen gas molecules. 

Uses correct 'atom' and 'molecule' language. 

Score 1 Examples: 

“Hydrogen peroxide molecules break apart into hydrogen and oxygen atoms, which rearrange to form water and oxygen gas molecules.” 

“The hydrogen and oxygen atoms from hydrogen peroxide regroup to make water and oxygen gas.” 

“H₂O₂ breaks down into atoms that rearrange into H₂O and O₂.” 

Score 0 Conditions: 

• Does not mention atoms breaking from hydrogen peroxide. 

• Missing water or oxygen gas as products. 

• Incorrect atom or molecule identification (e.g., 'hydrogen peroxide atoms'). 

• No mention of molecules being formed. 

Keywords have to be included in the answer to get score: (1) atom (hydrogen atom and oxygen atom), (2) molecule (hydrogen peroxide, water and oxygen gas). 

===========================

E4 (DCI+CCC): It is necessary for students to state that the total number of each type of atom before and after the reaction is/remains the same. Or It is necessary for students to state that there are 4 hydrogen atoms and 4 oxygen atoms before the reaction, and 4 hydrogen atoms and 4 oxygen atoms after the reaction. 

Score 1 Requirements (Student must meet ONE): 

Option A: Same number of hydrogen atoms AND oxygen atoms before and after. 
Option B: Correct numbers for both hydrogen and oxygen atoms before and after. 

Score 1 Examples: 

“There are the same number of hydrogen atoms and oxygen atoms before and after the reaction.” 

“There are four hydrogen atoms and four oxygen atoms before the reaction and four hydrogen atoms and four oxygen atoms after.” 

Score 0 Conditions: 

Student names only one atom type (e.g., oxygen only). 

Provides numbers for only one atom type. 

Generic statements like 'the atoms are the same' or 'mass is conserved.' 

Incorrect atom types (e.g., 'water atoms'). 

No before/after comparison. 

===========================

Sample Gradings

Example 1
Student response:
1. Water and oxygen gas are produced by the regrouping of the atoms of hydrogen peroxide. This is because the model shows that water is made of oxygen and hydrogen atoms, and oxygen gas is made of only oxygen atoms. The hydrogen peroxide is made of oxygen and hydrogen atoms. Water with oxygen are made of the same types of atoms that make up hydrogen peroxide. This means the atoms of hydrogen peroxide regroup to form water and oxygen gas. 
2. In this model, two hydrogen peroxide molecules have a total of four oxygen atoms and four hydrogen atoms. After the reaction, the oxygen molecule and water molecules also have a total of four oxygen atoms and four hydrogen atoms. The total number of each type of atom before and after the reaction is the same, so the mass stays the same. 

Dimensions	Score
E1: SEP+DCI  1 
E2: DCI 1 
E4: DCI+CCC 1 


Example 2

Student response: 
1. The masses were conserved because in a chemical reaction, the same materials are in it. 
2. Water and oxygen are formed from heated hydrogen peroxide. 

Dimensions  Score 
E1: SEP+DCI  1 
E2: DCI  0 
E4: DCI+CCC  0 


Example 3

Student response: 
1. The model shows that the mass of hydrogen peroxide and the combined mass of water and oxygen are conserved because there are still the same number of molecules for each thing. 
2. Water and oxygen gas are formed because heat was added and when heat is added the molecules rearrange. When heated, peroxide breaks down and becomes water and oxygen gas. 

Dimensions Score 
E1: SEP+DCI  1 
E2: DCI 0 
E4: DCI+CCC 0 


Example 4

Student response: 
1. This model shows the hydrogen peroxide and the combined mass of water because it shows the arrows going to the other particlas. And it also shows how it was heating. 
2. Hydrogen peroxide and water would heat together and will form oxygen gas  

Dimensions Score 
E1: SEP+DCI 0 
E2: DCI 0 
E4: DCI+CCC 0 

Example 5

Student response: 
1. because the HP has 4 oxygen and 4 HP the water has 2 oxygen and 4 HP plus the other 2 so it's the same.  
2. heating hydrogen peroxide. 

Dimensions  Score 
E1: SEP+DCI 0
E2: DCI 0
E4: DCI+CCC 0


""",
    "reasoning_step":"""
    Below is an example of the reasoning procedure:

Student response:
1. Water and oxygen gas are produced by the regrouping of the atoms of hydrogen peroxide [E1]. This is because the model shows that water is made of oxygen and hydrogen atoms, and oxygen gas is made of only oxygen atoms. The hydrogen peroxide is made of oxygen and hydrogen atoms. Water with oxygen are made of the same types of atoms that make up hydrogen peroxide. This means the atoms of hydrogen peroxide regroup to form water and oxygen gas [E2].
2. In this model, two hydrogen peroxide molecules have a total of four oxygen atoms and four hydrogen atoms. After the reaction, the oxygen molecule and water molecules also have a total of four oxygen atoms and four hydrogen atoms. The total number of each type of atom before and after the reaction is the same, so the mass stays the same [E4].

To grade E1, the student says:

“Water and oxygen gas are produced…”

“…from the atoms of hydrogen peroxide.”

This fulfills the requirement.

Score: 1

To grade E2, Student writes:

“the atoms of hydrogen peroxide regroup to form water and oxygen gas.”

Although the student does not explicitly say “hydrogen peroxide molecules break apart into atoms,” the statement does identify atoms from hydrogen peroxide and describes them regrouping into water molecules and oxygen gas molecules, which meets the rubric requirement.

Score: 1

To grade E4, Evaluation:
Student writes:

“two hydrogen peroxide molecules have a total of four oxygen atoms and four hydrogen atoms.”

“the oxygen molecule and water molecules also have a total of four oxygen atoms and four hydrogen atoms.”

This matches option B perfectly.

Score: 1

Given the above reasoning step, grade the following response:

    """
,
    "reasoning_step1":"""
    Below is an example of the reasoning procedure:

Student response:
1. Water and oxygen are formed from heated hydrogen peroxide [Not E1.1, not mentioned any “Model” in the student’s response].
2. The masses were conserved because in a chemical reaction, the same materials are in it. [Not E4]

To grade E1, following the rubric,
does the student states water and oxygen gas (or they) are produced by (the chemical reaction of) heating hydrogen peroxide.
Since the student writes "Water and oxygen are formed from heated hydrogen peroxide", E1.2 is satisfies.
Score: 1

To grade E2, following the rubric,
does the student indicates the atoms in hydrogen peroxide molecules (or reactants) are rearranged (or became, re-organized, reformed) into water molecules and oxygen molecules (or products)?
Since the student just mentions water and oxygen are formed from heated hydrogen peroxide without details, E2 is satisfied.
Score: 0

To grade E4, following the rubric, 
does the student indicates that 1) the total number of each type of atom before and after the reaction is the same, 2) so the mass stays the same?
Since the student does not mention any numbers, E4 is satisfied.
Score: 0

Given the above reasoning step, grade the following response:

    """
,
    "structure_analysis":"""
    To perform structured analysis, your task is to:

1. Analyze the key components required by each rubric dimension.

2. Identify the keywords and key ideas that allow students to earn points.

3. Extract the relevant keywords/ideas from the student response.

4. Compare the student’s keywords against the rubric requirements.

5. Determine the score for each dimension.

6. Output the results clearly and systematically.

===========================

A. Analyze the Rubric Dimensions

For each rubric dimension (E1, E2, E4):

Identify the essential ideas required by the rubric.

List the exact keywords students must mention to earn credit.

List acceptable synonyms or paraphrases (language does not need to be exact; conceptual meaning is what matters).

Clarify disqualifying conditions, such as missing substances, incorrect science, or missing before/after comparisons.

===========================

B. Extract Keywords from the Student Response

Break the student’s response into meaningful scientific ideas.

Identify any terms referring to:

substances (water, oxygen gas, hydrogen peroxide)

atoms (hydrogen atom, oxygen atom)

molecules

processes (break down, regroup, rearrange, produce, form)

Record whether the student explicitly or implicitly refers to required scientific concepts.

Paraphrased or intuitive language is acceptable as long as the meaning is scientifically accurate.

===========================

C. Match Student Keywords to Rubric Requirements

For each rubric dimension:

Compare the student’s extracted keywords to the essential elements required for that dimension.

Use generous but scientifically accurate interpretation:

Synonyms count

Slightly different ordering or wording is fine

Implicit logical meaning counts if scientifically correct

If all required key components appear → score 1

If any essential component is missing or scientifically incorrect → score 0

===========================
D. Output Format

Your final output must include:

1. Key Components Required (per dimension)

Summaries of what is needed

Required keywords

Accepted synonyms

2. Extracted Keywords from Student Response

List only the essential scientific ideas and phrases.

3. Dimension-by-Dimension Scoring

For each rubric dimension (E1, E2, E4):

State clearly whether the student meets the criteria.

Provide a short justification.

Give the score as 0 or 1.

4. Final Score List

===========================

E. Demonstration Example 

Example 1 Student response: 1. Water and oxygen gas are produced by the regrouping of the atoms of hydrogen peroxide. This is because the model shows that water is made of oxygen and hydrogen atoms, and oxygen gas is made of only oxygen atoms. The hydrogen peroxide is made of oxygen and hydrogen atoms. Water with oxygen are made of the same types of atoms that make up hydrogen peroxide. This means the atoms of hydrogen peroxide regroup to form water and oxygen gas. 2. In this model, two hydrogen peroxide molecules have a total of four oxygen atoms and four hydrogen atoms. After the reaction, the oxygen molecule and water molecules also have a total of four oxygen atoms and four hydrogen atoms. The total number of each type of atom before and after the reaction is the same, so the mass stays the same. 

Example Structured Analysis
Rubric Key Components
E1 Requirements

Must mention water

Must mention oxygen gas

Must mention hydrogen peroxide as the source

Must indicate that water and oxygen gas are formed/produced from hydrogen peroxide

Acceptable synonyms: forms, produces, breaks down into, turns into

E2 Requirements

Hydrogen peroxide molecules break apart

Into hydrogen atoms and oxygen atoms

Atoms rearrange/regroup

Form water molecules and oxygen gas molecules

Must include the words atom and molecule

E4 Requirements

One of the following:

Student states that both hydrogen atoms and oxygen atoms are the same in number before and after the reaction

Student gives the correct numbers (4 H atoms, 4 O atoms → 4 H atoms, 4 O atoms after)

Extracted Student Keywords

“water and oxygen gas are produced…”

“from hydrogen peroxide”

“break down…”

“atoms…”

“same number of hydrogen and oxygen atoms…”

Scoring
E1 Score: 1

Student mentioned water + oxygen gas + hydrogen peroxide and stated they are formed from hydrogen peroxide.

E2 Score: 1

Student stated that hydrogen peroxide breaks apart into atoms and atoms rearrange into water and oxygen gas molecules.

E4 Score: 1

Student stated the total number of hydrogen and oxygen atoms remains the same.

    """
,
    "validate_answer": """
        You are given the score predicted by LLM, summarize them into a vector.

        Example:

        SEP+DCI	E1 Student states water and oxygen gas (or they) are produced by (the chemical reaction of) heating hydrogen peroxide. Note: don’t need to have “chemical reaction” because the prompt has the information. 	0

        DCI	E2. Student indicates the atoms in hydrogen peroxide molecules (or reactants) are rearranged (or became, re-organized, reformed) into water molecules and oxygen molecules (or products).  Note: should have “atoms are regrouped or reformed” and “to water and oxygen gas.” 	0

        DCI+CCC	E4. Student indicates that 1) the total number of each type of atom before and after the reaction is the same, 2) so the mass stays the same. Note: should have “the same number before and after” and “the mass stays the same”. 	1

        Output:

        [0,0,1]

        Follow the exact output format of the vector
        Only output the vector
        Only output the vector
        Only output the vector

        Summarize the scores of the following result, Only output the vector:
    """
}