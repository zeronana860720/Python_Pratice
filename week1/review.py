# 讀檔
import json

success = 0
skipped = 0
rating = {}
try:
    with open('reviews.txt','r',encoding='utf-8') as f:
        for line_no , line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            # print(f'{line_no} , {line}')
            try:
                name, score, comment = line.split('|', maxsplit=2)
                name = name.strip()
                score = int(score.strip())
                # if score > 5 or score < 1 :

                if not 1<= score <= 5:
                    raise ValueError('分數必須介於1~5')
            except ValueError:
                print(f'第 {line_no} 行格式錯誤,已跳過 {line} ')
                skipped += 1
            else:
                print(name, score)
                if name not in rating:
                    rating[name] = []
                rating[name].append(score)
                success += 1

except FileNotFoundError as e:
    print(f'找不到reviews.txt {e}')

print(f'成功讀取 {success} 筆, 跳過 {skipped} 筆')
print(f'{" Review Summary ":=^26}')
summary = {}
for name, scores in rating.items():
    count = len(scores)
    avg = sum(scores)/count
    summary[name] = {'count':count, 'avg':round(avg,2)}
    # round(avg,2) -> 四捨五入到小數第二位
    print(f'{name:<15}{count}則 {avg:.2f}')

max_count = max(len(scores) for scores in rating.values())
for name, scores in rating.items():
    if len(scores) == max_count:
        print(f'評論最多的遊戲: {name} ({max_count} 則)')

with open('reviews_summary.json','w',encoding='utf-8') as f:
    json.dump(summary,f,ensure_ascii=False,indent=4)