import json
from review_utils import load_reviews, summarize


def main():
    try:
        rating, success, skipped = load_reviews('reviews.txt')
    except FileNotFoundError:
        print('找不到 reviews.txt')
        return

    summary = summarize(rating)

    print(f'成功讀取 {success} 筆，跳過 {skipped} 筆')
    print(f'{" Review Summary ":=^26}')
    for name, info in summary.items():
        print(f'{name:<15}{info["count"]} 則  {info["avg"]:.2f}')

    # 最多評論的遊戲（用昨天學的 max + key）
    top = max(summary, key=lambda name: summary[name]['count'])
    print(f'評論最多的遊戲：{top}（{summary[top]["count"]} 則）')

    with open('review_summary.json', 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()