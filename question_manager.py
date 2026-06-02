# question_manager

import random
from models import Question

class QuestionBank:
	"""docstring for QuestionBank"""
	def __init__(self, file_name):
		# menyimpan file mana yang mau dibaca
		self.file_name = file_name
		# menyiapkan list kosong untuk menampung kartu soal
		self.list_question = []

	def load_data(self):
		try:
			with open(self.file_name, "r") as file:
				# baca baris per baris
				for line in file:
					# bersihkan spasi/enter di ujung
					row_question = line.strip()

					# pisahkan teks berdasarkan "|"
					data = row_question.split("|")

					quest_text = data[0]
					option_answer = data[1]

					# pisahkan pilihan jawaban berdasarkan ","
					answer = option_answer.split(",")
					correct_answer = answer[0]

					# bungkus jadi objek
					new_question = Question(quest_text, answer, correct_answer)

					# masukkan ke dalam list
					self.list_question.append(new_question)
				
		except FileNotFoundError:
			print("Error, file question_data.txt is not found!!")
			exit()


	def get_random_questions(self):
		random.shuffle(self.list_question)
		return self.list_question
