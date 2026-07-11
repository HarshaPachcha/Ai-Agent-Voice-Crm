from app.crm.excel_reader import ExcelReader
from app.crm.excel_writer import ExcelWriter

from app.ai.agent import SalesAgent
from app.ai.knowledge import KnowledgeBase
from app.ai.conversation import ConversationGenerator

from app.voice.text_to_speech import TextToSpeech

FILE = "data/leads.xlsx"

# -----------------------------
# Initialize Components
# -----------------------------
reader = ExcelReader(FILE)
writer = ExcelWriter(FILE)

kb = KnowledgeBase("data/knowledge_base.txt")

conversation = ConversationGenerator()
agent = SalesAgent()
tts = TextToSpeech()

# -----------------------------
# Read Pending Leads
# -----------------------------
pending_leads = reader.get_pending_leads()

print(f"\nFound {len(pending_leads)} Pending Leads\n")

if not pending_leads:
    print("✅ No Pending Leads Found.")
    exit()

# -----------------------------
# Process Each Pending Lead
# -----------------------------
# -----------------------------
# Process First Pending Lead
# -----------------------------

lead = pending_leads[0]

print("\n" + "=" * 80)
print(f"📞 Calling Lead : {lead['Name']}")
print("=" * 80)

# Load Knowledge Base
knowledge = kb.load()

# Generate AI Conversation
conversation_text = conversation.generate(
    lead,
    knowledge
)

print("\n🤖 AI SALES CONVERSATION\n")
print(conversation_text)

# Speak Conversation
try:
    print("\n🔊 Speaking Conversation...\n")
    tts.speak(conversation_text)
except Exception as e:
    print("Text-to-Speech Error:", e)

# Generate CRM JSON
print("\nGenerating CRM Update...\n")

result = agent.chat(
    lead,
    knowledge
)

print("CRM DATA")
print(result)

# Update Excel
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

print("\n✅ CRM Updated Successfully")
print(f"Lead ID : {lead['Lead ID']}")
print(f"Customer : {lead['Name']}")
print(f"Status : {result['status']}")
print(f"Qualification : {result['qualification']}")