# Kirilli — Connection Check-In (prototype v2)

**Rooted in connection. Free to fly.**

A Streamlit **educational demonstration** for prospective partners and funders. Use hypothetical or fictional responses only: this is **not** a secure pilot data collection system, a validated assessment, a diagnosis, or a service ready for children to use with real information.

## What's new
- 15 relational items with genuinely different wording for the mother/caregiver and daughter.
- Six experience preferences + four growth/reflection prompts (25 total each).
- Five domain scores. Activities/preferences never contribute to the relationship score.
- Strengths and potential growth areas; optional, switchable archetype-inspired learning pathways rather than a fixed label.
- 16 tagged activities with skill, activity type, age suitability, duration, cost, materials, and accessibility notes. Filters provided.
- Individual results stay separate. An example comparison uses fictional data only.
- No database, analytics, API, or file writes, and no participant IDs or contact data.

## Upload to GitHub
Upload `app.py`, `requirements.txt`, `README.md`, and the `assets` and `.streamlit` folders to the **root** of your repository. Replace the old `app.py`. The new app has **no import from `logic.py` or `kirilli_logic.py`**. You can leave those old files in the repository, but they are not used by this version.

Make sure the logo path is `assets/kirilli-logo-web.png` (with this exact capitalization).

## Deploy on Streamlit Community Cloud
1. Sign in at https://share.streamlit.io/.
2. Select your GitHub repository and the appropriate branch.
3. Set the **main file path** to `app.py`.
4. Deploy or reboot the existing app after the GitHub commit.
5. Select **Connection Check-In** in the sidebar, choose a role, select **Load fictional example**, then open **My learning profile**.

## Local testing
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Limits and safeguards
The interface retains form selections in Streamlit session state while the browser session is active. It does not intentionally write responses to disk, a database, a file, or an analytics service; this is **not a privacy guarantee** for any hosted service. Avoid entering any real responses from children. A real pilot must have an independently reviewed consent, safeguarding, ethics, access-control, security and data-sharing system.

Archetypes are educational activity themes only. A caregiver must not receive a child's confidential responses automatically. The fictional comparison is deliberately isolated from individual questionnaire sessions.

Logo: user-provided Kirilli artwork. No external paid services required.
