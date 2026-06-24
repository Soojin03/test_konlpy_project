# test2.py
# konlpy 모듈에서 제공하는 메소드의 매개변수 사용 테스트

from konlpy.tag import Okt #클래스 임포트
from konlpy.utils import read_txt #함수 임포트

# 형태소 분석 + 태깅: pos(), morphs(), nouns() 등에 사용하는 매개변수들
# stem: 형태소의 원형을 찾아 반환
# norm: 형태소를 깔끔하게 정리, 불필요한 데이터 삭제

okt = Okt()

# data 폴더에서 텍스트 파일을 읽어와서 분석에 사용
text = read_txt('./data/sample.txt',u'utf-8')
print('norm=True, stem=True')
mal_list = okt.pos(text, norm=True, stem=True)
print(mal_list)

print('norm=False, stem=False')
print(mal_list)

