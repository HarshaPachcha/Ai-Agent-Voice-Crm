from datetime import datetime, timedelta


class MeetingScheduler:

    def schedule(self, qualified: bool):

        if qualified:
            meeting_date = (datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d")
            meeting_time = "11:00 AM"

            follow_up = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

            return {
                "meeting_date": meeting_date,
                "meeting_time": meeting_time,
                "follow_up": follow_up
            }

        return {
            "meeting_date": "",
            "meeting_time": "",
            "follow_up": ""
        }