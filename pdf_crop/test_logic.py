import re

def parse_page_ranges(range_str, total_pages):
    pages = set()
    parts = re.split(r'[,\s]+', range_str.strip())
    
    for part in parts:
        if not part:
            continue
        if '-' in part:
            try:
                start, end = map(int, part.split('-'))
                for p in range(start - 1, end):
                    if 0 <= p < total_pages:
                        pages.add(p)
            except ValueError:
                raise ValueError(f"잘못된 범위 형식: {part}")
        else:
            try:
                p = int(part) - 1
                if 0 <= p < total_pages:
                    pages.add(p)
            except ValueError:
                raise ValueError(f"잘못된 페이지 번호: {part}")
    
    return sorted(list(pages))

# 테스트 케이스
def test_parsing():
    total = 20
    
    # 케이스 1: 콤마와 범위 혼합
    result1 = parse_page_ranges("1, 3, 5-7", total)
    assert result1 == [0, 2, 4, 5, 6], f"Error in Case 1: {result1}"
    
    # 케이스 2: 공백만 있는 경우
    result2 = parse_page_ranges(" 10 ", total)
    assert result2 == [9], f"Error in Case 2: {result2}"
    
    # 케이스 3: 범위 밖 무시
    result3 = parse_page_ranges("1, 25", total)
    assert result3 == [0], f"Error in Case 3: {result3}"
    
    print("모든 테스트 통과!")

if __name__ == "__main__":
    try:
        test_parsing()
    except Exception as e:
        print(f"테스트 실패: {e}")
