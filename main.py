import logging
import os

from pypdfium2 import PdfDocument, PdfTextPage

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

	logging.info(msg = '処理が正常に終了しました。')