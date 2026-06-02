# main.py

from utils import get_valid_option
from question_manager import QuestionBank

class Exam:
	"""docstring for Exam"""
	def __init__(self, list_question):
		# menerima tumpukan kartu soal saat ujian dimulai
		self.list_question = list_question
		self.correct_score = 0
		self.wrong_score = 0

	def start(self):
		print("Ujian Akhir Semester")

		for i, question in enumerate(self.list_question):
			print(f"\n--- Nomor. {i+1}")

			# tampilkan soal
			question.display_question()

			# tampilkan input untuk menjawab soal
			user_answer = get_valid_option("Choose answer (A,B,C,D) : ")

			# cek jawaban
			is_correct = question.check_answer(user_answer)

			# hitung skor berdasarkan jawaban
			if is_correct:
				print("Correct Answer")
				self.correct_score += 1

			else:
				print("Wrong Answer")
				self.wrong_score += 1

	def show_result(self):
		total_question = self.correct_score + self.wrong_score
		score = (self.correct_score / total_question) * 100 if total_question > 0 else 0

		print("Result Exam")
		print("Correct Answer = ", self.correct_score)
		print("Wrong Answer   = ", self.wrong_score)
		print(f"Final Score   = {score:.2f} % ")
			
if __name__ == '__main__':
	# buat soal
	question_bank = QuestionBank("question_data.txt")

	# baca file question_bank
	question_bank.load_data()

	# ambil tumpukan soal yang sudah jadi dan diacak
	question_stack = question_bank.get_random_questions()

	# menberikan tumpukan soal
	inspector = Exam(question_stack)

	# Mulai Ujian
	inspector.start()

	# Selesai Ujian dan tampilkan hasil

	inspector.show_result()