import logging
import os
import re

from pypdfium2 import PdfDocument, PdfTextPage
from re import Match

YEN = r"(\d{1,3}(?:,\d{3})*|\d+)"
PAYSLIP_LABEL_NAME = {
	'総支給額': rf"総支給額/GrossPay\s*\s*{YEN}",
	'通勤手当': rf"通勤手当計/Travel|通勤手当|Travel\s*{YEN}",
	'住民税': rf"住民税/Inhab\.Tax\s*{YEN}",
	'所得税': rf"所得税/IncomeTax\s*{YEN}",
	'健康保険': rf"健康保険/Health\s*{YEN}",
	'厚生年金': rf"厚生年金/Welfare\s*{YEN}",
	'雇用保険': rf"雇用保険/EmployIns\s*{YEN}",
}

if __name__ == '__main__':
	logging.basicConfig(
		level = logging.INFO,
		format = '[{levelname}]: {message}',
		style = '{'
	)

	directory: str = f""	#TODO: ディレクトリパス
	file_object: PdfDocument = PdfDocument(
		input = f"",	#TODO: ファイルパス
		password = None,
		autoclose = True
	)

	page_object: PdfTextPage = file_object[0].get_textpage()
	import_text = page_object.get_text_bounded(
		top = None,
		left = None,
		right = None,
		bottom = None,
		errors = 'strict'
	)

	payslip_items = {}
	for label, regular_expression in PAYSLIP_LABEL_NAME.items():
		search_text: Match = re.search(regular_expression, import_text)
		if search_text:
			payslip_items[label] = int(re.sub(r"\D", '', search_text.group(1)))
		else:
			payslip_items[label] = None

	logging.info(msg = '処理が正常に終了しました。')