import sys


def parse_line(line):
    """解析一行評論，回傳 (遊戲名稱, 分數)。

    格式錯誤或分數不在 1～5 時，丟出 ValueError。
    """
    name, score, _ = line.split('|',maxsplit=2)
    # 用不到的變數取名叫 _
    name = name.strip()
    score = int(score.strip())
    # if 1<=score<=5:
    #     return name, score
    # else:
    #     raise ValueError('分數必須介於1~5')
    if not 1 <= score <= 5:
        # guard clause：先把不合格的擋掉，最後回傳：
        raise ValueError('分數必須介於1~5')
    return name, score


def load_reviews(path):
    """讀取評論檔案。

    回傳 (rating, success, skipped)：
    - rating：{遊戲名稱: [分數, 分數, ...]}
    - success：成功讀取的筆數
    - skipped：跳過的筆數
    """
    path = 'reviews.txt'
    rating = {}
    success = 0
    skipped = 0

    with open(path,'r',encoding='utf-8') as f:
        for line_no , line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            try :
                name, score = parse_line(line)
            except ValueError:
                print(f'第 {line_no} 行格式錯誤，已跳過：{line}')
                skipped += 1
            else:
                if name not in rating:
                    rating[name] = []
                rating[name].append(score)
                success += 1
    return rating, success, skipped



def summarize(rating):
    """計算每款遊戲的評論數和平均分數。

    回傳：{遊戲名稱: {'count': 則數, 'avg': 平均（小數 2 位）}}
    """
    summary = {}
    for name, scores in rating.items():
        count = len(scores)
        avg = round(sum(scores) / count, 2)
        summary[name] = {'count': count, 'avg': avg}
    return summary



if __name__ == '__main__':
    # print(parse_line('Zelda | 5 | 神作！'))
    # print(parse_line('Mario Kart | 9 | 分數超出範圍'))
    # rating, success, skipped = load_reviews('reviews.txt')
    # print(rating)
    # print(success, skipped)
    rating, success, skipped = load_reviews('reviews.txt')
    print(summarize(rating))