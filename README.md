# 机会地图 · GOD 复盘

**目的可以指导行动，但不应该限制观察。**

从一家店、一件东西，或一句「我一直想不明白」开始。你挑出自己在意的细节，AI 帮你把平时省略的判断说出来。等关系看清楚了，再回到经营者的位置，想想谁能得到什么、为什么可能选择你。

[下载 WorkBuddy 安装包](dist/opportunity-map-workbuddy-v1.0.2.zip?raw=true) · [查看技能正文](skills/opportunity-map/SKILL.md) · [读一段完整对话](examples/repair-shop.md)

## 先试一句

> 用机会地图陪我做一次 GOD 复盘。我们从一家社区修鞋店开始，一步一步来。

你可以只回一个编号，也可以改写选项。想自己先找翻转，就说「讲完原解读先停」。想留下一份结果，就说「把刚才的发现整理成一页商业机会提案」。

## 安装

### WorkBuddy 桌面版

1. 下载 [opportunity-map-workbuddy-v1.0.2.zip](dist/opportunity-map-workbuddy-v1.0.2.zip?raw=true)，保持压缩状态。GitHub 的 **Code → Download ZIP** 包含整个仓库，不能直接当作这个安装包。
2. 打开 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，选择刚才的 ZIP。
3. 在「已安装」中确认「机会地图 · GOD 复盘」已启用。在新任务中选用该技能，输入上面的开场白。

参考腾讯的[技能导入指南](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)和[技能包结构](https://open.workbuddy.cn/docs/skill)。本仓库提供本地导入包。

### Codex

将 [skills/opportunity-map](skills/opportunity-map) 整个目录复制到个人技能目录 `~/.agents/skills/`，或项目内的 `.agents/skills/`。确认文件路径以 `skills/opportunity-map/SKILL.md` 结尾。新开对话，输入以下内容。

> 用 $opportunity-map 和我复盘一次。先请我选观察对象。

详见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。其他支持 Agent Skills 的工具可以使用同一个技能目录。若只能输入文字，可将 [SKILL.md](skills/opportunity-map/SKILL.md) 中第二条分隔线后的正文复制到新对话，再写下想讨论的事。

## 它如何工作

| 对话阶段 | 你来做 | AI 来做 |
| --- | --- | --- |
| 观察 | 确定事物，选择因素，说出不满 | 从事物本身展开关联，用一句话保留你的负面评价 |
| 设想 | 选一条想继续讨论的具体情形 | 写出相反评价，列出能独立支持它的具体情形 |
| 假设 | 选一条值得重新思考的假设 | 说出人们可能默认的判断，找出一个连接点 |
| 翻转 | 可以自己改写，也可以让 AI 先想 | 重新解读同一层关系，说清新发现，停下来等你回应 |
| 经营 | 说「继续」或提出自己的构思 | 找出让翻转成立的条件，讲清交付、付费方、商家回报与未知 |

如果你只有期待，也可以直接说。AI 会从“假如这份期待已经实现”开始想，保留你对现状的看法。

机会地图止于发现。它可以帮你区分一项独立服务、产品改进和顾客选你的理由。它不会替你选项目，也不把推演写成市场验证。

## 使用与维护

欢迎下载、安装，用于个人或团队的经营复盘。技能本身只含文字指令，不需要额外的 API 密钥、插件或脚本。对话由你选择的 AI 客户端处理。

通用版和 WorkBuddy 版共用一份正文。维护者修改技能后，可在仓库根目录用 Python 3.9 或以上版本执行以下命令。第一行生成 ZIP，第二行只检查内容是否一致。

```sh
python3 tools/package.py
python3 tools/package.py --check
```
