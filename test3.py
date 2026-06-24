# 공공 데이터 포털(https://www.data.go.kr)에서 csv파일 다운
# csv 파일을 읽어 들여서, 읽어 들인 데이터에서 가장 많이 사용된 명사 찾기

import codecs
import csv
from konlpy.tag import Okt

from test2 import mal_list #리스트 임포트

okt = Okt()
word_dic = {}
lines = []

# 파일변수 = open('파일명.확장자', '열기모드')
# 파일변수.read(), 파일변수.write()
# 파일 처리가 끝나면 반드시 파일변수.close()

# csv 파일에서 데이터 읽어들이기: codecs 모듈이 제공하는 함수 이용
# 파일 입출력이 끝나면, 자동 close되게 하려면 with resource문 사용
with open('./data/sample2.csv') as raws: #파일변수: raws
    reader = csv.reader(raws) #csv 파일 읽기 용 객체
    for row in reader:
        lines.append(row)
        # print(row)
# with-------------------------------------------------------------

# 저장 구조: [[...], [...], ...]
for line in lines:
    # print(''.join(line)) #'구분자'.join(리스트) ->str 반환// 지금은 구분자가 공백: list 안의 값들을 공백으로 구분해서 하나의 문자열을 만듦
    mal_list = okt.pos(''.join(line))
    # print(mal_list)

# 명사들을 수집해서 반복되는 명사 count
for word in mal_list:
    # print(word)
    if word[1] == 'Noun':
        if not word[0] in word_dic: #word_dic에 해당 단어가 없다면
            word_dic[word[0]] = 0 #{단어: 0} 저장

        word_dic[word[0]] += 1 #해당 단어가 있다면, 단어(키)의 값을 1증가 시켜라

# print(word_dic)

# 단어 빈도수에 대해 내림차순 정렬 처리
keys = sorted(word_dic.items(), key=lambda x: x[1], reverse=True)

# 50개까지 정렬 결과 출력
# for word, count in keys[:50]:
    # print(f'{word}:{count}',end=',')

# wordcloud 차트 만들기
# wordcloud 패키지 설치하고 사용함 => matplotlib 자동 설치됨

from wordcloud import WordCloud
import matplotlib.pyplot as plt

wordcloud = WordCloud(
    font_path='./font/malgunsl.ttf',
    background_color='white',
    width=1000, height=800)
wordcloud.generate_from_frequencies(word_dic)

# plt.figure(figsize=(10,10))
# plt.imshow(wordcloud)
# plt.axis('off')
# plt.show()

# wordcloud 모양을 원하는 도형 모양으로 변경하기
# mask 옵션 사용함
from PIL import Image
import numpy as np

img = Image.open('./images/heart.png')
imgArray = np.array(img) #이미지의 각 픽셀을 숫자 배열로 변홚마

wordcloud = WordCloud(
    font_path='./font/malgunsl.ttf',
    background_color='white',
    width=400, height=400,
    max_font_size=100, #빈도수가 가장 큰 글자의 크기 지정
    mask=imgArray #사용하고자 하는 이미지의 수치 배열
)

wordcloud.generate_from_frequencies(word_dic)

plt.figure(figsize=(10,10))
plt.imshow(wordcloud)
plt.axis('off')
plt.show()