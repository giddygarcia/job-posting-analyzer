# 📋️ Job Posting Analyzer
**Interview Practice App - Job Posting Analyzer & Interview Question Generator**

**Tech Stack: Python | OpenAI + OpenRouter | LM Studio | Streamlit**

This repo provides a tool to **analyze job descriptions and break down the key information** an applicant would need. Also serves as an **Interview Question Generator** based on the posting to help with interview practice. Powered by either an open-source or proprietary Large Language Model (LLM). 

Project was built as an introduction to prompt engineering, calling LLM APIs and building chatbots hosted locally.

<div align="center">
  <img src="demo/demo.png" width="80%" alt="landing page image showcase of app" />
</div>

## App Features:
1. **Choice of model** - use either an **open-source** LLM (Gemma 4) or **proprietary GPT model** through OpenRouter's API.
2. **Choices of prompting technique / persona** - user can pick between 5 different prompts that are based on different prompting types and give varying outputs.

    | Prompting Technique | Description |
    |----------|-------------|
    | 1. Structured Format | Follows a specific, well-structured breakdown into clear sections like overview, requirements, keywords, action plan, and interview questions. *(Similar to Few-Shot with a stricter example format.)* |
    | 2. Zero Shot | Gives a straightforward analysis of a job description without examples, focusing on key insights and ending with likely interview questions. |
    | 3. Few-Shot | Analyzes job descriptions by following patterns shown in simple examples, producing structured outputs similar to provided reference cases. |
    | 4. Chain-of-Thought | Breaks down the job description step-by-step, explicitly reasoning through extraction of roles, skills, keywords, and interview questions. |
    | 5. Roleplay Recruiter | Responds as an experienced senior recruiter giving direct, insider-style feedback on what really matters in the job posting and how to stand out. |

3. **Security guardrails** - regex functions to block processing of invalid input. Input does not push through to the LLM if the posting is invalid (short input, not a job posting, invalid text, etc.)

4. **Adjustable temperature** - user can adjust a slider that changes level of creativity of the model. From 0.1 - 1.0.

### 💻️ Development Notes
* The program was developed using Python, OpenAI. 
    * Key files are in `src` folder and the app is in 3 splits: `app.py`, `prompts.py` and `ui.py`
* A local open-source LLM (Gemma 4 on LM Studio) was used for most development. OpenRouter GPT 5 Nano was also used and available.
* UI elements were built on Streamlit with some CSS custom styling.

## 🎯 Objectives:
1. Build a LLM-powered tool that can help applicants prepare for interviews
    * Job Posting Analyzer
    * Interview Question Generator
2. Add user-adjustable functionality: *choices of model, prompt techniques, change LLM's temperature*
3. Implement as a single interactive webpage app

## Key Findings & Demo Images
<div align="center">
  <img src="demo/GPT demo zero shot.png" alt="Demo of GPT" style="max-width:45%; height:auto; display:inline-block; margin:10px;" />
  <img src="demo/GPT demo questions.png" alt="Demo of GPT generated questions" style="max-width:45%; height:auto; display:inline-block; margin:10px;" />
</div>

*(Upper Image: Demo of Zero-Shot GPT model's breakdown, Lower Image: Its generated questions)*

### 📌 Conclusions:
* ✅ Different LLM models used in development of this project can **successfully** provide the most important information from a job posting and generate specific interview questions arising from the posting; using different prompting techniques and varying model providers works as well.
* Comparing between **Open-Source models vs. Proprietary models, proprietary models run much faster and noticeably give more output**. (i.e. in the section where minimum of 4 verbs are to be provided: Gemma usually stays around the minimum, while GPT gave more than double in a long list)
* **Tailoring is beneficial: Prompts with examples (few-shot) such as Structured Format and Few Shot options give the most forward breakdowns** of what an applicant actually needs without extra content or noisy commentary. Examples and structures provide the best readable, quickly scannable and clean answers. 
    * **Human structuring and providing human-expected output**, such as with few-shot prompting, is the most beneficial prompting option for an LLM on this scale.
* Temperature does not have much effect when the prompt follows a specific format. Expectedly, specific format does not leave much room for temperature and creativity of the model to shine since it gives rather deterministic process and solely evaluates with a formula.
* **Raising temperature = model takes up the prompt further**: When temperature *does* take effect, its noticeable on the model's wording to **take up the prompt further** - when roleplaying a "no-nonsense recruiter" on max temperature the wording is vindictive and martial-like (see images  below) 

<div align="center">
  <img src="demo/roleplay-temp-01.png" alt="Demo of GPT" style="max-width:45%; height:auto; display:inline-block; margin:10px;" />
  <img src="demo/roleplay-temp-100.png" alt="Demo of GPT generated questions" style="max-width:45%; height:auto; display:inline-block; margin:10px;" />
</div>

*(Upper Image: Roleplay Recruiter on Lowest Temperature = 0.1, Lower Image: Roleplay Recruiter on Max Temperature = 1.0)*

* Other interesting way that temperature affects is the **model's initiative to format output**; it can choose to format the information more. (e.g. Chain of Thought on highest temperature provided sectioning, tables, and further insights compared to default temperature) 

#### Limitations to note:
* Lengthy input: analyzing entire job descriptions entails increased usage of tokens, processing, etc., at least in comparison to Interview Q&A chatting.
    * Expect output token usage ranges from 1,000 - 2,500 and above for whole breakdowns of a job description.

### 🛣️ Feature Roadmap
Possible features to add to this project:
* **Save output** - save the generated output as PDF or JSON to be able to save the data to spreadsheets for application tracking.
* **Resume as input** - Allow for the user to upload their resume
    * **Scoring / Compatibility** - based on the user's provided resume, **score how good of a match** they are as an applicant to the job posting.
* **LLM Personal feedback** - Have the LLM give its overall own opinion on the posting; most helpfully to state strongest points of the position, mark any red flags or things to note (missing salary range, no company name, etc)


## 📦 Libraries & Tools Used
### Tech Stack:
- Python
- Streamlit - UI dashboard used for front-end job posting analysis
- LM Studio - Local inference for open-source models
- OpenAI Python SDK + OpenRouter API - unified client for OpenAI + OpenRouter LLM calls

### 🔎 Viewing / Installation 

- **Viewing Option:** For general viewing, simply go through this README and the demo images.

- **Full Installation Option:** To run or develop the project locally:

1. Clone the repository:
   ```
   git clone https://github.com/giddygarcia/job-posting-analyzer.git
   cd job-posting-analyzer
   ```
2. Install dependencies with `uv`:
    ```
    uv sync
    ```
3. Run the application:
    ```
    uv run streamlit run src/app.py
    ```

## ✉️ Author and Contact Information
Developed by: Christine Garcia 

Have questions? Feel free to:
* email me at cavgarcia22@gmail.com 
* connect on [LinkedIn](www.linkedin.com/in/cavgarcia) 
* or [view more projects](https://github.com/giddygarcia) that I enjoyed making
