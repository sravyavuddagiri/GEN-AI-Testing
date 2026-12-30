class ChatTest:
    def __init__(self, test_id, question, expected_keyword, actual_answer):
        self.test_id = test_id
        self.question = question
        self.expected_keyword = expected_keyword
        self.actual_answer = actual_answer
    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"
    def report(self):
        return f"{self.test_id} | {self.run()}"
test1 = ChatTest("GT01", "What is Python?", "programming",
                 "Python is a programming language")
test2 = ChatTest("GT02", "What is RAG?", "retrieval",
                 "RAG(Retrieval Augmented Generation) uses document search")
test3 = ChatTest("GT03", "What is java?", "object-oriented",
                 "Java is an object-oriented language")
test4 = ChatTest("GT04", "What is AI?", "intelligence",
                 "mimic of human brain")
test5 = ChatTest("GT05", "What is SQL?", "database",
                 "SQL is used for database operations")
chat_tests = [test1, test2, test3, test4, test5]
pass_count = 0
fail_count = 0
for test in chat_tests:

    print(test.report())

    if test.run() == "PASS":
        pass_count += 1
    else:
        fail_count += 1
print("\nTotal:", len(chat_tests))
print("PASS:", pass_count)
print("FAIL:", fail_count)