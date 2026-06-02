# modul utilitas

def get_valid_option(pesan_input):
	while True:
		option_list = ["A", "B", "C", "D"]
		option = input(pesan_input).upper()
		if option in option_list:
			return option
		else:
			print("option is not valid!!")