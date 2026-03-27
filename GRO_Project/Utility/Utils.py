from openpyxl import load_workbook
import random
import string

class RandomData:
    def random_string(length=4):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    def random_email():
        return RandomData.random_string(6) + "@gmail.com"

    def random_phone():
        return "9" + "".join(random.choice("0123456789") for _ in range(9))

    def random_ACnumber():
        return "0" + "".join(random.choice("0123456789") for _ in range(12))
class Utils():
    def read_excel(file_name, sheet):
        datalist = []
        wb = load_workbook(filename=file_name)
        sh = wb[sheet]
        rowww = sh.max_row
        colll = sh.max_column

        for i in range(2, rowww + 1):
            row = []
            for j in range(1, colll + 1):
                row.append(sh.cell(row=i, column=j).value)
            datalist.append(row)
            print(row, datalist)
        return datalist