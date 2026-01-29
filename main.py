import logging
import os

from pypdfium2 import PdfDocument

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

	logging.info(msg = '処理が正常に終了しました。')