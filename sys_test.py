import sys

print(f"전체 명령어 리스트: {sys.argv}")

if len(sys.argv) > 1:
	filename = sys.argv[1]
	print(f"--> 선택된 파일: {filename}")
else:
	print("--> 경고: 파일 이름을 입력해 주세요!")
