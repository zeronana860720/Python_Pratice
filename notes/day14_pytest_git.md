# Day 14 pytest + Git

### assert

```python
def test_total_price():
    assert total_price(7980, 2) == 15960
```
- 測試檔名必須是test_開頭
- 測試函式必須要是 test_ 開頭才能被pytest讀到並且抓取
- pytest week2/14_testing -v 看測試訊息用的

### pytest.fixture
```python
@pytest.fixture
# 測試用數據建立的時候用,方便確保每次都呼叫同一組數據
# 參數名稱 = fixture名稱 每次測試都會拿到一份新的不會互相影響
def games():
    return {"Zelda": 7980, "Tetris": 1500, "Mario": 6500, "Kirby": 3000}

def test_find_price_found(games):
    # games -> 就是剛剛建立的
    assert find_price(games, "Zelda") == 7980
```

### pytest.raises
- 預期區塊裡會發生這個錯誤，發生了才算 PASSED；沒報錯或報別種錯都算 FAILED
- 不能用assert 測報錯會讓測試失敗
### match 
錯誤訊息有沒有匹配
```python
def test_apply_discount_rate_negative():
    with pytest.raises(ValueError, match="0～1"):
        apply_discount(1000, -0.1)
```

### Git
- 分支流程:
git switch -c 分支名 → 修改、commit → git switch main → git merge 分支名 → git branch -d 分支名
- `git add .` .代表目前資料夾 加入所有修改
- commit 前綴 feat/fix/test/docs/style
- `git log --oneline`(一次只顯示一行)： Head -> main 現在位置 origin/main Github上位置