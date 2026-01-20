"""
Reminder System Module
Manages data submission reminders and notifications
"""

from datetime import datetime, timedelta
import calendar
import config

class ReminderSystem:
    def __init__(self, submission_day=None, reminder_days_before=None):
        self.submission_day = submission_day or config.SUBMISSION_DAY
        self.reminder_days_before = reminder_days_before or config.REMINDER_DAYS_BEFORE
    
    def get_next_submission_date(self, from_date=None):
        """
        Calculate the next submission date
        """
        if from_date is None:
            from_date = datetime.now()
        
        # Get the submission day for current month
        year = from_date.year
        month = from_date.month
        
        # Check if submission day is valid for this month
        last_day = calendar.monthrange(year, month)[1]
        submission_day = min(self.submission_day, last_day)
        
        submission_date = datetime(year, month, submission_day)
        
        # If the submission date has passed, move to next month
        if from_date.date() > submission_date.date():
            if month == 12:
                year += 1
                month = 1
            else:
                month += 1
            
            last_day = calendar.monthrange(year, month)[1]
            submission_day = min(self.submission_day, last_day)
            submission_date = datetime(year, month, submission_day)
        
        return submission_date
    
    def get_reminder_dates(self, submission_date=None):
        """
        Calculate all reminder dates before submission
        """
        if submission_date is None:
            submission_date = self.get_next_submission_date()
        
        reminder_dates = []
        for days_before in self.reminder_days_before:
            reminder_date = submission_date - timedelta(days=days_before)
            reminder_dates.append({
                'date': reminder_date,
                'days_before': days_before,
                'message': self._generate_reminder_message(days_before, submission_date)
            })
        
        return reminder_dates
    
    def _generate_reminder_message(self, days_before, submission_date):
        """
        Generate reminder message based on days before submission
        """
        if days_before == 1:
            urgency = "⚠️ URGENT"
        elif days_before <= 3:
            urgency = "⚡ HIGH PRIORITY"
        else:
            urgency = "📌 REMINDER"
        
        message = f"""
{urgency}: DATA SUBMISSION REMINDER
{'=' * 60}

Dear Price Monitor,

This is a reminder that price data submission is due in {days_before} day(s).

Submission Deadline: {submission_date.strftime('%B %d, %Y (%A)')}

Required Data:
- Store prices for all monitored products
- Date of price collection
- Store name and location
- Product name and unit

Coverage: {config.CITY}

Please ensure all data is accurate and complete before submission.

{'=' * 60}
System: {config.SYSTEM_NAME}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        return message
    
    def check_reminders_today(self, today=None):
        """
        Check if any reminders are due today
        """
        if today is None:
            today = datetime.now()
        
        submission_date = self.get_next_submission_date(today)
        reminder_dates = self.get_reminder_dates(submission_date)
        
        reminders_today = []
        for reminder in reminder_dates:
            if reminder['date'].date() == today.date():
                reminders_today.append(reminder)
        
        return reminders_today
    
    def is_submission_day(self, today=None):
        """
        Check if today is the submission day
        """
        if today is None:
            today = datetime.now()
        
        submission_date = self.get_next_submission_date(today)
        return today.date() == submission_date.date()
    
    def get_submission_status(self, today=None):
        """
        Get current status of data submission timeline
        """
        if today is None:
            today = datetime.now()
        
        submission_date = self.get_next_submission_date(today)
        days_until = (submission_date.date() - today.date()).days
        
        status = {
            'submission_date': submission_date,
            'days_until_submission': days_until,
            'is_submission_day': days_until == 0,
            'is_overdue': days_until < 0,
            'next_reminders': self.get_reminder_dates(submission_date)
        }
        
        return status
    
    def display_submission_calendar(self, year=None, month=None):
        """
        Display a calendar view with submission dates highlighted
        """
        if year is None:
            year = datetime.now().year
        if month is None:
            month = datetime.now().month
        
        # Get calendar for the month
        cal = calendar.monthcalendar(year, month)
        month_name = calendar.month_name[month]
        
        # Get submission day for this month
        last_day = calendar.monthrange(year, month)[1]
        submission_day = min(self.submission_day, last_day)
        
        output = f"\n{month_name} {year} - Data Submission Calendar\n"
        output += "=" * 40 + "\n\n"
        output += "Mo Tu We Th Fr Sa Su\n"
        output += "-" * 20 + "\n"
        
        for week in cal:
            week_str = ""
            for day in week:
                if day == 0:
                    week_str += "   "
                elif day == submission_day:
                    week_str += f"[{day:2d}]"  # Highlight submission day
                else:
                    week_str += f" {day:2d} "
            output += week_str + "\n"
        
        output += "\n[  ] = Data Submission Day\n"
        
        return output
    
    def generate_reminder_report(self):
        """
        Generate a comprehensive reminder report
        """
        today = datetime.now()
        status = self.get_submission_status()
        
        report = f"""
╔══════════════════════════════════════════════════════════════╗
║              DATA SUBMISSION REMINDER REPORT                  ║
╚══════════════════════════════════════════════════════════════╝

Current Date: {today.strftime('%B %d, %Y (%A)')}
Coverage: {config.CITY}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

NEXT SUBMISSION
• Date: {status['submission_date'].strftime('%B %d, %Y (%A)')}
• Days Until Deadline: {status['days_until_submission']} days
• Status: {'🔴 OVERDUE' if status['is_overdue'] else '✅ ON TRACK' if status['days_until_submission'] > 3 else '⚠️ APPROACHING'}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

UPCOMING REMINDERS
"""
        for i, reminder in enumerate(status['next_reminders'], 1):
            report += f"\n{i}. {reminder['date'].strftime('%B %d, %Y')} ({reminder['days_before']} days before)"
        
        report += f"""

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUBMISSION REQUIREMENTS
✓ Complete price data for all monitored products
✓ Store names and locations verified
✓ Dates of price collection recorded
✓ Product names and units specified
✓ Data accuracy double-checked

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

System: {config.SYSTEM_NAME} v{config.VERSION}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        return report
