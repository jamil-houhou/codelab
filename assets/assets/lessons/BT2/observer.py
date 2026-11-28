class Newsletter:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, notify):
        self.subscribers.append(notify)

    def publish(self, news):
        for notify in self.subscribers:
            notify(news)

def email_user(news):
    print("Email:", news)

def sms_user(news):
    print("SMS:", news)

paper = Newsletter()
paper.subscribe(email_user)
paper.subscribe(sms_user)
paper.publish("Exam on Monday")
