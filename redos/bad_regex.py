import re
import time

bad_pattern = re.compile('(a+)+$')

text_input = 'a!'

def test(text_input):
    print(f'[{text_input}] {len(text_input)}', end='')
    start_time = time.perf_counter()
    bad_pattern.match(text_input)
    end_time = time.perf_counter()
    print(f' => {end_time - start_time}')



for i in range(30):
    test(text_input)
    text_input = 'a' + text_input

