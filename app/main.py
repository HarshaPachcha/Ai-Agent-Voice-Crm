from app.crm.excel_reader import ExcelReader
from app.crm.excel_writer import ExcelWriter
from app.ai.agent import SalesAgent
from app.ai.conversation import ConversationGenerator
from app.ai.knowledge import KnowledgeBase
from app.voice.text_to_speech import TextToSpeech


class VoiceSalesWorkflow:

    def __init__(self):

        self.file = "data/leads.xlsx"

        self.reader = ExcelReader(self.file)
        self.writer = ExcelWriter(self.file)

        self.agent = SalesAgent()
        self.conversation = ConversationGenerator()

        self.knowledge = KnowledgeBase(
            "data/knowledge_base.txt"
        )

        self.tts = TextToSpeech()

    def start(self):

        leads = self.reader.get_pending_leads()

        print(f"\nFound {len(leads)} Pending Leads\n")

        for lead in leads:

            print("=" * 80)
            print(f"Calling {lead['Name']}")
            print("=" * 80)

            knowledge = self.knowledge.load()

            conversation = self.conversation.generate(
                lead,
                knowledge
            )

            print(conversation)

            try:
                self.tts.speak(conversation)
            except:
                pass

            result = self.agent.chat(
                lead,
                knowledge
            )

            self.writer.update_lead(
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

            print("CRM Updated Successfully\n")