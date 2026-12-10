import re
p='index.html'
h=open(p,encoding='utf-8').read()

# 修1) rvTabBiz 初始 active：click glossaryTabReview 时如果从未切过子页签，确保 biz 激活
old='''              if (rvPanel) rvPanel.hidden = idx !== 1; if (polPanel) polPanel.hidden = idx !== 3; if (idx === 1) window.__rvRender?.(); if (idx === 3) window.__polRender?.();'''
new='''              if (rvPanel) { rvPanel.hidden = idx !== 1; if (idx === 1) { if (!document.getElementById("rvTabPerm")?.classList.contains("active")) window.__rvSwitchTab?.("biz"); window.__rvRender?.(); } }
              if (polPanel) { polPanel.hidden = idx !== 3; if (idx === 3) window.__polRender?.(); }'''
assert old in h,'fix1'
h=h.replace(old,new,1)

# 修2) 财务池补低置信度风险条目（对齐 PRD：低置信+风险标签演示）
old='''      const pool = isHr ? [
        { type: "perm", name: "薪酬仅人力及本人可见", def: "薪酬数据仅人力资源部及本人可见", rule: "人力部·全部可见；本人·人员id=用户id", src: "制度句式「仅…可见」" },
        { type: "biz", name: "月度应发薪资", def: "员工月度应发薪资总额", syn: ["工资"], src: "定义句式「是指」" },
      ] : [
        { type: "perm", name: "财务数据仅本部门可见", def: "财务人员只可以本部门财务数据，只有财务总监可以看全部部门数据", rule: "财务人员·部门ID=用户部门；财务总监·不限", src: "制度句式「只可以」" },
        { type: "biz", name: "含税总价", def: "合同签订的含税总价款", syn: ["含税价"], src: "定义句式「是指」" },
        { type: "biz", name: "结算金额", def: "竣工结算确认的金额", syn: [], src: "定义句式「是指」" },
      ];'''
new='''      const pool = isHr ? [
        { type: "perm", name: "薪酬仅人力及本人可见", def: "薪酬数据仅人力资源部及本人可见", rule: "人力部·全部可见；本人·人员id=用户id", src: "制度句式「仅…可见」", conf: "high", risk: "" },
        { type: "biz", name: "月度应发薪资", def: "员工月度应发薪资总额", syn: ["工资"], src: "定义句式「是指」", conf: "mid", risk: "" },
      ] : [
        { type: "perm", name: "财务数据仅本部门可见", def: "财务人员只可以本部门财务数据，只有财务总监可以看全部部门数据", rule: "财务人员·部门ID=用户部门；财务总监·不限", src: "制度句式「只可以」", conf: "high", risk: "" },
        { type: "biz", name: "含税总价", def: "合同签订的含税总价款", syn: ["含税价"], src: "定义句式「是指」", conf: "high", risk: "" },
        { type: "biz", name: "结算金额", def: "竣工结算确认的金额", syn: [], src: "定义句式「是指」", conf: "mid", risk: "" },
        { type: "perm", name: "管理层看全部数据", def: "管理层可查看全部部门数据", src: "表述模糊", conf: "low", risk: "主体不明：未定义管理层范围" },
      ];'''
assert old in h,'fix2'
h=h.replace(old,new,1)

open(p,'w',encoding='utf-8').write(h)
print('fix1-2 done')
