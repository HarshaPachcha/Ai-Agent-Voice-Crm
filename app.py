import streamlit as st

from app.crm.excel_reader import ExcelReader
from app.crm.excel_writer import ExcelWriter
from app.ai.agent import SalesAgent
from app.ai.knowledge import KnowledgeBase
from app.ai.conversation import ConversationGenerator

FILE = "data/leads.xlsx"

st.set_page_config(
    page_title="AI Voice Sales Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Voice Sales Agent")

reader = ExcelReader(FILE)
writer = ExcelWriter(FILE)
agent = SalesAgent()
conversation = ConversationGenerator()
kb = KnowledgeBase("data/knowledge_base.txt")

pending = reader.get_pending_leads()

st.success(f"Pending Leads : {len(pending)}")

if st.button("Start Calling"):

    for lead in pending:

        st.divider()

        st.subheader(f"📞 Calling {lead['Name']}")

        chat = conversation.generate(
            lead,
            kb.load()
        )

        st.text_area(
            "Sales Conversation",
            chat,
            height=300
        )

        result = agent.chat(
            lead,
            kb.load()
        )

        writer.update_lead(
            lead_id=lead["Lead ID"],
            status=result["status"],
            qualification=result["qualification"],
            requirements=result["requirements"],
            objections=result["objections"],
            meeting_date=result["meeting_date"],
            meeting_time=result["meeting_time"],
            follow_up_date=result["follow_up_date"],
            summary=result["summary"]
        )

        st.success("CRM Updated Successfully")

st.sidebar.title("Assignment Progress")

st.sidebar.checkbox("Excel CRM", value=True)

st.sidebar.checkbox("AI Conversation", value=True)

st.sidebar.checkbox("Knowledge Base", value=True)

st.sidebar.checkbox("Gemini AI", value=True)

st.sidebar.checkbox("CRM Update", value=True)

st.sidebar.checkbox("Voice", value=True)