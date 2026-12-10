import re
p='term-module.js'
s=open(p,encoding='utf-8').read()

# ===== 7) 权限术语在正式术语库/详情打「权限策略草稿」标签 =====
# 找术语表格行渲染（术语列表 tbody）加标签列
i=s.find('function renderList')
if i<0:
    # 找术语表渲染函数名
    for m in re.finditer(r'function (render\w*Terms?\w*)\(',s):
        print('cand:',m.group(1))
else:
    print('renderList @',i)
