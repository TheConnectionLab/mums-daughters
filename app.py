"""Kirilli Connection Check-In — education-only prototype, no data persistence.

Run: streamlit run app.py
All content and logic in one file to simplify GitHub/Streamlit deployment.
"""
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Kirilli | Connection Check-In", page_icon="🕊️", layout="wide")

DOMAINS = [
    {"key":"belonging","label":"Closeness & belonging","daughter":[
        "I feel loved and accepted by my mum or caregiver, even when we disagree.",
        "I enjoy spending time with my mum or caregiver.",
        "When something is difficult, I feel I can turn to my mum or caregiver for support."],
     "mother":["I help my daughter feel loved and accepted, even when we disagree.",
        "My daughter and I enjoy spending time together.",
        "I think my daughter feels able to turn to me when something is difficult."]},
    {"key":"listening","label":"Listening & emotional openness","daughter":[
        "My mum or caregiver listens when I tell her something important to me.",
        "I can tell my mum or caregiver how I feel, even when the feeling is difficult.",
        "My mum or caregiver tries to understand my point of view, even when it is different from hers."],
     "mother":["I listen carefully when my daughter tells me something important to her.",
        "I make room for my daughter's difficult feelings without immediately correcting or dismissing them.",
        "I try to understand my daughter's point of view, even when it differs from mine."]},
    {"key":"autonomy","label":"Independence & individuality","daughter":[
        "My mum or caregiver respects my own interests, opinions and preferences.",
        "I get opportunities to make choices that are right for my age.",
        "My need for privacy and time to myself is respected."],
     "mother":["I respect my daughter's interests, opinions and preferences, including when they differ from mine.",
        "I give my daughter opportunities to make age-appropriate choices.",
        "I respect my daughter's growing need for privacy and time to herself."]},
    {"key":"repair","label":"Disagreement & repair","daughter":[
        "I can disagree with my mum or caregiver without feeling afraid of her reaction.",
        "When we disagree, we try to understand each other.",
        "After an argument, we find ways to make things better between us."],
     "mother":["I respond respectfully when my daughter disagrees with me.",
        "When we disagree, I try to understand my daughter's perspective.",
        "After disagreements, I take responsibility for helping us reconnect."]},
    {"key":"joy","label":"Everyday care, presence & joy","daughter":[
        "My mum or caregiver and I have moments when we simply enjoy being together.",
        "When we spend time together, I feel that my mum or caregiver is paying attention to me.",
        "My mum or caregiver notices and appreciates things that make me special."],
     "mother":["I make time to enjoy being with my daughter without focusing on responsibilities.",
        "I give my daughter my attention when we spend time together.",
        "I notice and express appreciation for my daughter's individual qualities."]},
]
KEYS = [d["key"] for d in DOMAINS]
SKILLS = {d["key"]: d["label"] for d in DOMAINS}
SKILL_OPTIONS = {"belonging":"Feeling connected and supported", "listening":"Listening and understanding feelings", "autonomy":"Trust, choice and independence", "repair":"Disagreeing and reconnecting", "joy":"Enjoying more time together"}
EXPERIENCES = ["Art & making", "Cooking & food art", "Nature & outdoors", "Games & playful challenges", "Talking & storytelling", "Quiet time together"]
BARRIERS = ["Not enough time", "Different interests", "Tiredness", "Disagreements", "Cost or materials", "Limited accessible space", "Nothing in particular", "Prefer not to say"]
SUPPORT = ["Someone listening", "A hug, if I want one", "Time alone", "Practical help", "A fun activity together", "Being asked what I need", "Prefer not to say"]
STRENGTHS = ["Laughter", "Kindness", "Reliability", "Creativity", "Encouragement", "Listening", "Shared adventures", "Everyday care", "Prefer not to say"]
TIMES = ["5–10 min", "15–20 min", "30–45 min", "It varies"]

PATHWAYS = {
 "belonging":{"name":"The Close Companions","tagline":"Closeness with room to grow","description":"Explore ways to keep a sense of belonging while making room for separate interests and space.","key":"belonging"},
 "listening":{"name":"The Quiet Protectors","tagline":"Making room for feelings and voices","description":"Practise expressing preferences and feelings gently, with listening that does not rush to fix or judge.","key":"listening"},
 "autonomy":{"name":"The Loving Guides","tagline":"Guidance with growing trust","description":"Practise offering choices and support while respecting individuality and age-appropriate privacy.","key":"autonomy"},
 "repair":{"name":"The Strong-Willed Duo","tagline":"Disagree without disconnecting","description":"Practise slowing down, hearing one another and reconnecting after ordinary disagreements.","key":"repair"},
 "joy":{"name":"The Busy but Loving Pair","tagline":"Making space for delight","description":"Find small moments to enjoy one another beyond schoolwork, chores and schedules.","key":"joy"},
}

# Educational activities, not clinical interventions. "age" and "access" are explicit library tags.
ACTIVITIES = [
 {"id":"a01","title":"Two Birds, Two Paths","skill":"belonging","type":"Art & making","minutes":20,"cost":"Free","materials":"Paper and pencils","access":"Can be done seated or at home","age":"10–12","steps":["Each draw a bird and three places or interests it would like to explore.","Share one thing you enjoy together and one thing you enjoy independently.","Choose one way to support each other's interests this week."],"reflect":"How can we be close while still enjoying different things?"},
 {"id":"a02","title":"Together and Apart","skill":"belonging","type":"Talking & storytelling","minutes":10,"cost":"Free","materials":"None","access":"At home; no writing required","age":"10–12","steps":["Each name two things you enjoy doing together.","Each name one thing you like doing on your own.","Agree on a gentle way to ask for company or space."],"reflect":"What helps us feel loved even when we need different amounts of time together?"},
 {"id":"a03","title":"Our Discovery Walk","skill":"belonging","type":"Nature & outdoors","minutes":20,"cost":"Free","materials":"Optional notebook","access":"Adaptable to a balcony, park or window view","age":"10–12","steps":["Take turns noticing something in your surroundings.","Choose one shared discovery and one individual discovery.","Talk about how different interests make the experience richer."],"reflect":"What did I learn about what catches your attention?"},
 {"id":"a04","title":"Colours of Feelings","skill":"listening","type":"Art & making","minutes":20,"cost":"Low-cost","materials":"Paper; crayons or pencils","access":"Seated and non-verbal sharing possible","age":"10–12","steps":["Pick colours for comfortable and uncomfortable everyday feelings.","Make a simple image without needing to explain it.","If you wish, share one part; the listener only reflects what they heard."],"reflect":"What made it easier to share, or to choose not to share?"},
 {"id":"a05","title":"Just Listen","skill":"listening","type":"Talking & storytelling","minutes":10,"cost":"Free","materials":"Timer (optional)","access":"At home; spoken or written","age":"10–12","steps":["Choose an ordinary, low-stakes topic.","One person speaks for two minutes while the other listens without advice.","The listener says: ‘What I heard was…’ then swap."],"reflect":"How did it feel to be listened to without being corrected?"},
 {"id":"a06","title":"The Feeling Forecast","skill":"listening","type":"Nature & outdoors","minutes":15,"cost":"Free","materials":"A window, a view or a short walk","access":"Can be done indoors","age":"10–12","steps":["Notice the sky or weather and name a word that describes it.","If comfortable, pick a weather word for today's mood.","Ask what would feel supportive; sharing is optional."],"reflect":"What helps us respect one another's feelings?"},
 {"id":"a07","title":"Your Plate, Your Way","skill":"autonomy","type":"Cooking & food art","minutes":25,"cost":"Low-cost","materials":"A snack and ordinary kitchen utensils","access":"No cooking or heat required; adapt for dietary needs","age":"10–12","steps":["The daughter chooses a simple snack or food-art idea within available options.","The caregiver asks how to help rather than taking over.","Enjoy the creation without commenting on how it should have looked."],"reflect":"When did a choice help me feel trusted?"},
 {"id":"a08","title":"Follow My Lead","skill":"autonomy","type":"Nature & outdoors","minutes":20,"cost":"Free","materials":"None","access":"Can take place indoors or on an accessible route","age":"10–12","steps":["Agree safety boundaries and the amount of time available.","The daughter chooses what to explore and which details to notice.","The caregiver practises asking rather than directing."],"reflect":"What did it feel like to lead and to support?"},
 {"id":"a09","title":"Choose the Game","skill":"autonomy","type":"Games & playful challenges","minutes":15,"cost":"Free","materials":"Any familiar game or paper and pencil","access":"Adapt rules for mobility, vision or attention needs","age":"10–12","steps":["The daughter chooses a game and explains the rules.","Agree together on any changes needed for fairness.","Let each person lead one round."],"reflect":"How did we negotiate choices while respecting each other?"},
 {"id":"a10","title":"One Plate, Two Ideas","skill":"repair","type":"Cooking & food art","minutes":25,"cost":"Low-cost","materials":"Simple ingredients; plate","access":"No heat needed; adaptable for allergies","age":"10–12","steps":["Each suggests two features for one shared food creation.","Find a way to include both sets of ideas without a winner.","If you disagree, pause and restate what the other hopes for."],"reflect":"What helped when our ideas were different?"},
 {"id":"a11","title":"Pause and Repeat","skill":"repair","type":"Talking & storytelling","minutes":10,"cost":"Free","materials":"None","access":"Can be spoken, typed or written","age":"10–12","steps":["Choose a harmless everyday disagreement (such as music or a game).","Take turns stating your preference.","Before responding, repeat what you heard and ask if you understood correctly."],"reflect":"Did being heard make disagreement feel different?"},
 {"id":"a12","title":"Build It Together","skill":"repair","type":"Art & making","minutes":20,"cost":"Free","materials":"Reused packaging, paper and tape","access":"Seated activity; adapt materials as needed","age":"10–12","steps":["Decide together on something small to build.","Take turns proposing the next step and practise a kind repair if one idea is rejected.","Finish by naming one thing each person contributed."],"reflect":"How did we reconnect after a different opinion?"},
 {"id":"a13","title":"Ten Minutes of Us","skill":"joy","type":"Quiet time together","minutes":10,"cost":"Free","materials":"None","access":"At home; can be done seated","age":"10–12","steps":["Choose ten minutes without phones or tasks.","The daughter picks a comfortable low-pressure way to be together.","End by saying one small thing you enjoyed."],"reflect":"What would make us want to do this again?"},
 {"id":"a14","title":"Tiny Beauty Hunt","skill":"joy","type":"Nature & outdoors","minutes":15,"cost":"Free","materials":"Optional camera or notebook","access":"Can be done at a window or in a room","age":"10–12","steps":["Look for five beautiful or curious details around you.","Show each other one that made you smile.","Choose a detail to remember or sketch."],"reflect":"What did we enjoy noticing together?"},
 {"id":"a15","title":"Five-Minute Food Art","skill":"joy","type":"Cooking & food art","minutes":10,"cost":"Low-cost","materials":"Available fruit or vegetables and a plate","access":"No heat needed; adapt for dietary needs","age":"10–12","steps":["Pick ingredients already available.","Make a tiny funny or beautiful picture together.","Enjoy the process without judging the result."],"reflect":"What made this time feel light and enjoyable?"},
 {"id":"a16","title":"Make a Story","skill":"joy","type":"Talking & storytelling","minutes":10,"cost":"Free","materials":"None","access":"Can be spoken, written or drawn","age":"10–12","steps":["Begin with 'Once upon a time, two birds…'.","Take turns adding one imaginative sentence.","Give the story a silly or surprising ending."],"reflect":"What made us laugh or feel creative together?"},
]

LABELS = {1:"Not true",2:"A little true",3:"Mostly true",4:"Very true"}

def dimension_scores(responses):
    """Only complete domains are scored; all 3 values must be integers 1..4."""
    out = {}
    for dom in DOMAINS:
        vals = [responses.get(f"{dom['key']}_{i}") for i in range(3)]
        if all(type(v) is int and 1 <= v <= 4 for v in vals):
            out[dom["key"]] = round(sum(vals)/3, 2)
    return out

def candidate_pathways(scores, selected_goal=None):
    """Suggestions, never labels: lower dimensions and stated goals inform ordering."""
    ranked = sorted(scores, key=lambda k: (scores[k], KEYS.index(k)))
    if selected_goal in scores:
        ranked = [selected_goal] + [k for k in ranked if k != selected_goal]
    return ranked[:3]

def suitable_activities(skill=None, types=None, max_minutes=None, budget="Any"):
    types = set(types or [])
    return [a for a in ACTIVITIES
        if (skill is None or a["skill"] == skill)
        and (not types or a["type"] in types)
        and (max_minutes is None or a["minutes"] <= max_minutes)
        and (budget == "Any" or budget == "Free and low-cost" or a["cost"] == "Free")]

def choose_activity(skill, prefs, minutes):
    items = suitable_activities(skill=skill)
    if not items: return None
    def rank(a):
        duration_limit = {"5–10 min":10,"15–20 min":20,"30–45 min":45,"It varies":99}.get(minutes,99)
        return (0 if a["type"] in (prefs or []) else 1, 0 if a["minutes"]<=duration_limit else 1, a["minutes"], a["id"])
    return sorted(items,key=rank)[0]

def fictional_answers(role):
    """Fictional inputs only; do not interpret as user research."""
    nums = ([4,4,3, 4,3,3, 2,2,3, 3,3,2, 4,3,4] if role=="daughter"
            else [4,4,4, 4,4,3, 4,3,3, 3,3,3, 4,4,4])
    return {f"{key}_{i}":nums[n*3+i] for n,key in enumerate(KEYS) for i in range(3)}

def safe_compare(a, b):
    """Compare only explicitly passed fictional complete response sets."""
    da, db = dimension_scores(a), dimension_scores(b)
    return [(d["label"], da[d["key"]], db[d["key"]],round(abs(da[d["key"]]-db[d["key"]]),2)) for d in DOMAINS if d["key"] in da and d["key"] in db]

CSS="""
<style>
:root {--rose:#b86c5c;--sage:#6e8069;--cream:#fbf8f3;--ink:#3f3431}
.stApp { background:var(--cream); color:var(--ink); }
h1,h2,h3 {color:#56433d !important;letter-spacing:-.01em}
[data-testid='stMetricValue'] {color:var(--sage)}
.k-note {padding:1rem 1.2rem;border-radius:14px;background:#f2e9df;border-left:4px solid #ae756b;margin:0.6rem 0;}
.k-box {border:1px solid #e8ddd2;background:white;padding:1rem 1.2rem;border-radius:14px;margin:0.7rem 0;}
.k-small {font-size:.87rem;color:#6b625d}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)
logo = Path(__file__).parent / "assets" / "kirilli-logo-web.png"
if logo.exists():
    st.image(str(logo), width=285)
else:
    st.title("🕊️ KIRILLI")
st.markdown("#### Rooted in connection. Free to fly.")
st.caption("The Kirilli Connection Check-In · educational prototype for girls aged 10–12 and mothers/female caregivers")
st.warning("**Demonstration only.** Please use fictional or hypothetical answers. Do not enter real children's responses, names, contact details or personal disclosures. This is not a validated assessment, diagnostic tool or secure pilot data collection service. No database or analytics is connected.")

view = st.sidebar.radio("Explore Kirilli", ["Welcome", "Connection Check-In", "Activity Library", "Fictional paired comparison", "About this prototype"])
st.sidebar.caption("You can explore either questionnaire separately. Only the fictional comparison tab combines two perspectives.")

if view == "Welcome":
    st.header("A place to belong. The freedom to fly.")
    st.write("Kirilli supports connection through listening, care, trust, creativity, nature, play and shared experiences. This early demonstration shows how a learning pathway might be suggested without assigning a fixed label to a family.")
    c1,c2,c3 = st.columns(3)
    c1.metric("Relationship questions", 15)
    c2.metric("Experience & reflection questions", 10)
    c3.metric("Learning activities", len(ACTIVITIES))
    st.markdown("**Explore:** open **Connection Check-In** in the sidebar, choose a demo perspective and load the fictional example to see a complete personalised report.")
    st.info("A real family pilot would require separate informed consent and child assent, safeguarding processes, secure storage, defined sharing permissions and appropriate ethics/privacy review. None of those are implemented here.")

elif view == "Connection Check-In":
    st.header("The Kirilli Connection Check-In")
    role = st.radio("Choose a perspective", ["Daughter", "Mother / caregiver"], horizontal=True)
    role_key = "daughter" if role=="Daughter" else "mother"
    state_prefix = "d" if role_key=="daughter" else "m"
    st.caption("25 prompts in three parts. Answers stay in this browser session and are not submitted to a server-side database. Use hypothetical responses only.")
    if st.button("Load fictional example", key=f"load_{state_prefix}"):
        sample=fictional_answers(role_key)
        for k,v in sample.items(): st.session_state[f"{state_prefix}_{k}"] = v
        st.session_state[f"{state_prefix}_enjoy"]=["Art & making","Nature & outdoors"]
        st.session_state[f"{state_prefix}_try"]=["Cooking & food art","Games & playful challenges"]
        st.session_state[f"{state_prefix}_setting"]="Doing something creative"
        st.session_state[f"{state_prefix}_barriers"]=["Not enough time"]
        st.session_state[f"{state_prefix}_duration"]="15–20 min"
        st.session_state[f"{state_prefix}_next"]="Art & making"
        st.session_state[f"{state_prefix}_strength"]="Kindness"
        st.session_state[f"{state_prefix}_goal"]="autonomy"
        st.session_state[f"{state_prefix}_support"]="Someone listening"
        st.session_state[f"{state_prefix}_habit"]="Take a short walk together"
        st.rerun()
    tabs=st.tabs(["A · Our relationship", "B · How we connect", "C · What we'd like to grow", "My learning profile"])
    with tabs[0]:
        st.caption("Think about the past four weeks. These are illustrative education questions, not a validated scale.")
        for dom in DOMAINS:
            st.subheader(dom["label"])
            for i,q in enumerate(dom[role_key]):
                key=f"{state_prefix}_{dom['key']}_{i}"
                st.radio(q, [1,2,3,4], format_func=lambda x:LABELS[x], index=None, key=key, horizontal=True)
    with tabs[1]:
        st.subheader("How we connect")
        st.caption("Preferences help recommend experiences; they do **not** increase or lower relationship scores.")
        st.multiselect("16. Which activities do you already enjoy together?", EXPERIENCES, key=f"{state_prefix}_enjoy")
        st.multiselect("17. Which activities would you like to try together? (Choose up to three)", EXPERIENCES, max_selections=3, key=f"{state_prefix}_try")
        st.selectbox("18. When does spending time together feel most enjoyable?",["During everyday routines","Outdoors","Doing something creative","Playing","Talking","Quiet moments","Not sure yet"],index=None,key=f"{state_prefix}_setting")
        st.multiselect("19. What makes time together difficult?",BARRIERS,key=f"{state_prefix}_barriers")
        st.selectbox("20. How long would you like an activity to take?",TIMES,index=None,key=f"{state_prefix}_duration")
        st.selectbox("21. What would you like to try this month?",EXPERIENCES,index=None,key=f"{state_prefix}_next")
    with tabs[2]:
        st.subheader("What we'd like to grow")
        st.selectbox("22. What do you already appreciate about your relationship?",STRENGTHS,index=None,key=f"{state_prefix}_strength")
        st.selectbox("23. What would you most like to strengthen?",KEYS,format_func=lambda k:SKILL_OPTIONS[k],index=None,key=f"{state_prefix}_goal")
        st.selectbox("24. What feels most supportive on a difficult day?",SUPPORT,index=None,key=f"{state_prefix}_support")
        st.selectbox("25. What small thing could you enjoy more often?",["Take a short walk together","Make or draw something","Cook a snack together","Play a simple game","Talk for ten minutes","Enjoy quiet time together","Not sure yet"],index=None,key=f"{state_prefix}_habit")
    with tabs[3]:
        responses={f"{d['key']}_{i}":st.session_state.get(f"{state_prefix}_{d['key']}_{i}") for d in DOMAINS for i in range(3)}
        scores=dimension_scores(responses)
        if len(scores)!=len(DOMAINS):
            st.info(f"Complete all 15 relationship questions to see a five-dimension profile ({sum(v is not None for v in responses.values())}/15 answered). You may skip the preference questions.")
        else:
            st.subheader("Your personal connection snapshot")
            st.write("A snapshot of **one perspective**, not a measure of relationship quality, a diagnosis or an assigned identity.")
            high=max(scores.values()); low=min(scores.values())
            for d in DOMAINS:
                val=scores[d['key']]
                st.write(f"**{d['label']}** · {val:.2f} / 4")
                st.progress(val/4)
            strongest=[d['label'] for d in DOMAINS if scores[d['key']]==high]
            growth=[d['label'] for d in DOMAINS if scores[d['key']]==low]
            st.markdown(f"<div class='k-box'><b>Strengths to celebrate</b><br>{', '.join(strongest)}<br><br><b>Areas you may want to explore</b><br>{', '.join(growth)}<br><span class='k-small'>Low scores are conversation starters, not judgements. For concerns about feeling afraid or unsafe, skip joint exercises and seek support from a trusted adult or qualified safeguarding professional.</span></div>",unsafe_allow_html=True)
            goal=st.session_state.get(f"{state_prefix}_goal")
            ideas=candidate_pathways(scores, goal)
            st.subheader("Choose a learning pathway")
            st.caption("These are optional activity themes, **not archetypes assigned to you**. A chosen goal appears first; otherwise lower-scoring dimensions are suggested first.")
            selected=st.selectbox("What would you like to explore?",ideas,format_func=lambda x:f"{PATHWAYS[x]['name']} — {PATHWAYS[x]['tagline']}",key=f"{state_prefix}_path")
            path=PATHWAYS[selected]
            st.markdown(f"<div class='k-box'><b>{path['name']}</b><br><i>{path['tagline']}</i><p>{path['description']}</p></div>",unsafe_allow_html=True)
            prefs=(st.session_state.get(f"{state_prefix}_try") or [])+(st.session_state.get(f"{state_prefix}_enjoy") or [])
            activity=choose_activity(selected,prefs,st.session_state.get(f"{state_prefix}_duration"))
            if activity:
                st.subheader("An experience to try")
                st.markdown(f"**{activity['title']}** · {activity['type']} · {activity['minutes']} min · {activity['cost']}")
                st.caption(f"Materials: {activity['materials']} · Accessibility: {activity['access']}")
                for j,step in enumerate(activity['steps'],start=1): st.write(f"{j}. {step}")
                st.info(f"Reflect together (only if comfortable): {activity['reflect']}")
            st.caption("This personal screen contains no other participant's individual answers. The shared report is **not** enabled for real users.")

elif view == "Activity Library":
    st.header("Kirilli Experience Library")
    st.write("Experiences are tagged by learning skill, type, intended age, duration, cost, accessibility and materials. All are designed as examples for ages 10–12 with a caregiver.")
    col1,col2,col3,col4=st.columns(4)
    with col1: skill=st.selectbox("Skill",["All"]+KEYS,format_func=lambda k:"All skills" if k=="All" else SKILLS[k])
    with col2: types=st.multiselect("Activity type",EXPERIENCES)
    with col3: max_time=st.selectbox("Maximum duration",["Any",10,15,20,25,30,45],format_func=lambda x:"Any time" if x=="Any" else f"{x} minutes")
    with col4: budget=st.selectbox("Cost",["Any","Free only","Free and low-cost"])
    match=suitable_activities(skill=None if skill=="All" else skill, types=types, max_minutes=None if max_time=="Any" else max_time, budget="Free" if budget=="Free only" else budget)
    st.caption(f"{len(match)} experiences match your filters.")
    for a in match:
        with st.expander(f"{a['title']}  ·  {a['minutes']} min  ·  {a['type']}"):
            st.write(f"**Skill:** {SKILLS[a['skill']]}  |  **Age:** {a['age']}  |  **Cost:** {a['cost']}")
            st.write(f"**Materials:** {a['materials']}")
            st.write(f"**Accessibility:** {a['access']}")
            for n,s in enumerate(a['steps'],start=1): st.write(f"{n}. {s}")
            st.info(f"Reflection: {a['reflect']}")

elif view == "Fictional paired comparison":
    st.header("Two perspectives — fictional example")
    st.warning("Fictional data only. This screen does NOT retrieve, match or disclose actual mother–daughter responses. Real sharing permissions and child safeguarding have not been implemented.")
    st.write("The following example shows how two perspectives might differ, without deciding which is correct.")
    comparison=safe_compare(fictional_answers("daughter"),fictional_answers("mother"))
    st.dataframe([{"Dimension":label,"Fictional daughter":daughter,"Fictional caregiver":mother,"Difference":gap} for label,daughter,mother,gap in comparison],hide_index=True,use_container_width=True)
    biggest=max(comparison,key=lambda x:x[3]); st.info(f"In this fictional example, the largest difference in ratings is **{biggest[0]}**. This is an invitation for respectful curiosity, not a verdict about either person's experience.")
    st.markdown("**Possible guided conversation:** ‘What does feeling trusted mean to each of us? Where do we agree, and what small action might help?’")
    st.caption("Future pilot design: private individual reports by default; no automatic response-by-response disclosure; explicit, developmentally appropriate sharing choices and safeguards would be required.")

else:
    st.header("What this prototype does — and does not do")
    st.markdown("""**Included**
- Separate mother/caregiver and daughter wording for 15 relational questions.
- Six activity-preference prompts and four goal/reflection prompts per perspective.
- Five domain scores, presented separately from interests and preferences.
- Strengths, growth areas, optional archetype-inspired learning pathways and an activity recommendation.
- A tagged, filterable library of experiential activities.
- A separate comparison using **fictional** responses only.

**Not included**
- No real participant recruitment, identifiers, consent management, secure database, research export, clinical screening, analytics or automated AI decision-making.
- No true paired participant results or confidential response sharing. Do not deploy this demonstration for live children's data collection.
- No validated instrument, clinical diagnosis or claim of proven effectiveness.

**Before real pilots**: independent questionnaire review, safeguarding and referral arrangements, ethics and privacy reviews appropriate to each country, language/cultural adaptation, secure authentication/storage, retention rules, child assent/caregiver consent, a clear approach to the child's privacy and controlled disclosure, and usability testing.
""")
