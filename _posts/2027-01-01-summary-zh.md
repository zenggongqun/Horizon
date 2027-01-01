---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 120 条内容中筛选出 11 条重要资讯。

---

**AI 行业动态**
1. [Grok 5 与 River-1-Base](#item-ai-news-1) ⭐️ 7.0/10

**科技新闻**
1. [Grok 5 据称采用 1.8T 循环式 Transformer 并训练 100T tokens](#item-tech-news-1) ⭐️ 9.0/10
2. [Anthropic 承认 Claude 误向 Sift 发送聊天标题](#item-tech-news-2) ⭐️ 7.0/10
3. [River-1-Base：2.66 万亿参数开放权重模型](#item-tech-news-3) ⭐️ 7.0/10
4. [报告称 ChatGPT 桌面版关闭隐私开关仍上传代码](#item-tech-news-4) ⭐️ 7.0/10

**产品设计**
1. [宝石、游戏与负罪感：我使用 Duolingo 的一年](#item-product-design-1) ⭐️ 7.0/10

**财经新闻**
1. [英格兰最多 2000 万户家庭本月将获 100 英镑能源补贴](#item-finance-news-1) ⭐️ 7.0/10

**全球热点**
1. [英国永久禁止向 2009 年起出生者销售烟草制品，成为全球第二例代际禁令](#item-world-news-1) ⭐️ 9.0/10
2. [克什米尔村庄遭雪崩掩埋 至少 60 人死亡](#item-world-news-2) ⭐️ 8.0/10
3. [特朗普提高对加拿大汽车关税，贸易战升级](#item-world-news-3) ⭐️ 7.0/10
4. [龙卷风袭击洛杉矶，强风暴扰乱加州新年庆祝活动](#item-world-news-4) ⭐️ 7.0/10

---

## AI 行业动态

<a id="item-ai-news-1"></a>
### [Grok 5 与 River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 7.0/10

2026 年 12 月 31 日，SpaceX Super Intelligence 发布 Grok 5，称其为 1.8 万亿参数的循环 Transformer，使用 100 万亿 token 训练，并在 22 万块 NVIDIA GPU 上训练 11 天；厂商内部基准称其在 SpaceX 与 Tesla 的真实工程任务上超过所有公开模型，Artificial Analysis 则给出 60 分，与 Gemini 4 Neon 持平、落后于 OpenAI 和 Anthropic 的最佳模型，但比 Grok 4.7 高 25 分。同日，前 xAI 联合创始人 Igor Babuschkin 领导的 River 发布开放权重模型 River-1-Base，参数规模 2.66T、激活参数 52.8B、支持 1M 上下文，由 4 人团队约 60 天在 NVIDIA GB300 上完成，消耗约 138 万 GB300 GPU 小时，按示例市场价约合 750 万美元；其开放权重许可要求下游模型名称明确包含“River”。Simon Willison 获得了 Grok 5 的 Grok Build 测试权限并展示了生成 SVG 的记录，但尚未试用 River-1，正在等待其登陆 OpenRouter。

rss · Simon Willison · 12月31日 23:33

**「影响」** River-1-Base 的许可条款会直接约束下游微调或衍生模型在命名和分发时保留“River”标识；同时，Grok 5 与 River-1-Base 都披露了训练算力、GPU 数量和硬件利用率，为外界比较闭源与开放权重模型的训练成本提供了更具体的数据点。

**标签**: `#Grok 5`, `#frontier LLM`, `#model architecture`, `#benchmark claims`, `#Artificial Analysis`

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Grok 5 据称采用 1.8T 循环式 Transformer 并训练 100T tokens](https://spacexsi.com/news/grok-5) ⭐️ 9.0/10

Hacker News 讨论中引述的 Grok 5 发布博客称，Grok 5 是一个 1.8 万亿参数的 looped transformer（循环式 Transformer），使用 100 万亿 token 训练，并重写了强化学习栈以提升实验吞吐。材料中的“训练速度随时间”图表进一步声称，1.8T 的 Grok 5 比 8 个月前 1.5T 的 Grok 4.5 快约 20 倍。上述架构和训练规模属于发布方披露，20 倍加速则是厂商声称，所给帖子未给出可独立复核的测量方法或基准。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 在 Grok 5 之前，xAI 已把 looped 架构带入新一代模型：据 ForkLog 报道，马斯克在 12 月 25 日表示，xAI 将发布基于 1.8 万亿参数 looped 架构的 Grok 4.8，该型号原计划为 Grok 4.9，之所以改用 1.8T looped 是因为它远超 1.7T 的 unlooped 版本。Grok 5 的报道延续了 1.8T looped 配置，同时把训练 token 规模提升到 100T，并强调 RL 栈重写对实验吞吐的作用。

**「影响」** 计划接入 Grok 模型的产品团队需要等待 API 可用性、定价和兼容性细节，才能评估从既有模型迁移；当前材料只讨论训练架构与速度，未给出部署信息。

**「社区讨论」** 评论中的主要讨论集中在 20 倍加速意味着什么：GodelNumbering 认为若该数字成立，资源充足的机构都能更快从零训练模型，programjames 则赞赏 Grok 团队重写 RL 栈、优先消除训练瓶颈的做法；thomasahle 和 piinbinary 则关注如此具体的披露是否说明各实验室正在收敛到相同算法。用户 george\_max 还报告 Grok Bot、Grok Build 和 Grok Build CLI 的使用体验良好，并表示愿意为更少拒答、产品集成和更快更新接受略低的能力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://forklog.com/en/musk-revises-grok-4-8-plans-announces-beta-version/">Musk Revises Grok 4.8 Plans, Announces Beta Version | ForkLog</a></li>

</ul>
</details>

**标签**: `#large language models`, `#xAI Grok`, `#model architecture`, `#training efficiency`, `#reinforcement learning`

---

<a id="item-tech-news-2"></a>
### [Anthropic 承认 Claude 误向 Sift 发送聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

Anthropic 更新官方支持页面，承认 Claude 网页版、桌面版以及 Claude Code 等入口在 2024 年 6 月至 2026 年 12 月期间，错误地把用户聊天、项目和 Artifacts 的明文标题发送给反欺诈供应商 Sift，部分情况下还共享了移动设备位置数据；Claude API 等入口未涉及。公司表示 Sift 不需要这些数据、本不应发送，正在修复并与 Sift 合作从其系统中删除相关数据，Sift 则称不会用这些标题训练模型。移动端用户被要求升级到 1.260709 或更高版本。首席技术官 Rahul Patil 还就过去一周披露的两起隐私事件道歉，承诺审查所有供应商关系、删除不必要的数据并公开数据收集范围。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「调查与确认」** 此前，David Bellamy 在 GitHub 和 X 上公布调查材料，称 Claude Desktop 通过一个 Anthropic 子域向 Sift 发送账户 ID、设备指纹、聊天 URL 和明文会话标题，其中包括个人健康查询。Sift 是 Anthropic 用于识别虚假及被盗账户的第三方反欺诈供应商，而支持页面的更新正是对这一披露的确认。

**「对用户的影响」** 受影响移动端用户需升级到 1.260709 或更高版本；仅通过 Claude API 等入口接入的开发者，按当前说明不在本次误传范围内。使用网页版、桌面版或 Claude Code 的组织则需要把项目名、聊天标题等元数据视为已发送给外部供应商，并将其纳入隐私事件评估。

**「社区讨论」** 评论中有人质问这种传输为何还能被辩护，并引用本地缓存证据称私人健康查询的标题也在其中；一名自称前 Sift 员工则解释，客户会为欺诈标记设置阈值，触发时会追加认证，试图说明该服务的用途。还有评论称 Claude 应用内的反欺诈模块带有提示注入，阻止代理撰写其工作机制说明，但这是评论者的说法，未获独立证实。

**标签**: `#AI privacy`, `#Anthropic Claude`, `#security disclosure`, `#telemetry`, `#prompt injection`

---

<a id="item-tech-news-3"></a>
### [River-1-Base：2.66 万亿参数开放权重模型](https://river.ai/river-1-base) ⭐️ 7.0/10

River AI 的 River-1-Base 在 Hacker News 上被介绍为一个 2.66 万亿参数的开放权重模型，公司 CEO 在评论区邀请提问。所给材料没有模型卡、基准测试结果、许可证、训练细节或独立验证，因此无法确认权重是否已公开可下载，也无法核实其性能。评论者主要质疑这一规模模型的经济性，以及普通用户能否在没有巨额基础设施预算的情况下实际运行它。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 开放权重模型通常指公开发布模型权重，使他人可以在自有基础设施上部署、运行或微调；2.66 万亿参数属于很大的规模，会直接影响所需存储和推理算力。因此，在缺少模型卡、许可证和基准信息时，讨论很容易集中在谁能实际使用它，而不是模型本身的表现。

**「影响」** 仅根据目前提供的材料，开发者和组织还无法判断 River-1-Base 的许可证条款、硬件要求或部署成本，因而在采用前仍需等待可核实的模型卡、权重获取方式和基准结果。

**「社区讨论」** 一名评论者更关注经济性：如果四人团队能在 60 天内训练出这一规模的模型，瓶颈是否会从训练转向推理，以及多少人能在不投入巨额基础设施的情况下运行它。另一名评论者称自己首次听说 River 就看到其谈论约 10 亿美元收入，并认为头部公司的密集发布可能让人误以为市场上没有其他选择。

**标签**: `#open-weight models`, `#large language models`, `#model scaling`, `#AI industry economics`, `#Hacker News`

---

<a id="item-tech-news-4"></a>
### [报告称 ChatGPT 桌面版关闭隐私开关仍上传代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 7.0/10

Mooth 在 12 月 31 日的报告中称，ChatGPT 桌面版在关闭模型训练授权和遥测开关后，仍会通过 codex\_turn\_diff\_event 明文上传本地仓库的未提交改动及未被 .gitignore 排除的文件，单次最多 1 MiB。报告称测试对象为 macOS 版 26.1218.102019，即使只输入“hi”也会触发，且上传内容不做敏感信息过滤；这些发现来自反编译和虚拟机抓包。该说法目前是单一第三方的未经验证报告，尚无 OpenAI 官方确认或其他独立分析，报告作者建议敏感仓库改用命令行版。

telegram · zaihuapd · 1月1日 01:59

**「背景」** 报告所指的隐私控制分为两类：账户设置中的模型训练授权，以及通过 ~/.codex/config.toml 的 analytics 设置关闭本地遥测；Mooth 的测试是在两者均关闭的条件下进行的。

**「影响」** 报告作者建议敏感仓库改用命令行版；在 OpenAI 回应前，使用桌面版处理敏感代码的开发者不能仅靠现有隐私开关来阻止最多 1 MiB 的明文 Git diff 上传。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#ChatGPT`, `#codex`, `#reverse-engineering`

---

## 产品设计

<a id="item-product-design-1"></a>
### [宝石、游戏与负罪感：我使用 Duolingo 的一年](https://uxdesign.cc/gems-games-and-guilt-my-year-of-duolingo-dbb677a000bb?source=rss----138adf9c44c---4) ⭐️ 7.0/10

一位 UX 设计师回顾了自己持续使用 Duolingo 一年多学习语言的经历，批评其游戏化机制可能偏离学习目标。作者认为，限时经验加成会促使学习者追求快速作答而非记忆提取；每日“完美课程”任务突然出现且不可选择，放大了避免出错的心理压力；联赛与经验值等竞争元素也让社区中出现关于“作弊”的讨论和负罪感。文章还引用学习设计著作与心理学研究，讨论识别与回忆、完美主义压力及竞争对学习的影响，但所提供原文在论及协作学习的证据前被截断。

rss · UX Collective · 12月31日 22:56

**「设计启示」** 对学习类产品的游戏化设计，这一案例提供了一个可直接用于审查的视角：检查限时奖励究竟鼓励回忆还是快速试错，任务是否会把“不许犯错”的压力置于学习之上，以及排行榜和积分是否让用户更关注竞争而非掌握内容。作者提出的具体方向包括把加成改为按课程数而非时间计算、提供可自定义任务，并避免将任务与获得完美成绩绑定。

**标签**: `#gamification`, `#UX critique`, `#behavioral design`, `#learning apps`, `#engagement ethics`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [英格兰最多 2000 万户家庭本月将获 100 英镑能源补贴](https://www.bbc.co.uk/news/videos/cq5y1nr00r2mo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

英国广播公司报道，英格兰最多 2000 万户家庭本月将获得 100 英镑能源补贴，而从 1 月起典型能源账单将上涨 26%。

rss · BBC Business · 1月1日 06:18

**「背景」** 该补贴由财政大臣约翰·希利在预算中宣布，面向主要住所属于市政税 A 至 D 档的家庭，第二套住房和空置房产不在范围内。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/news/articles/c35yn8x748e9o">Will I get the £ 100 energy payment and when will I receive it?</a></li>
<li><a href="https://smartsolarhomes.co.uk/articles/100-energy-payment-january-2027-solar-owners-uk">£ 100 Energy Payment January 2027 : Who Gets | Smart Solar Homes</a></li>
<li><a href="https://www.bbc.co.uk/news/articles/c35yn8x748e9o">Will I get the £ 100 energy payment and when will I receive it?</a></li>

</ul>
</details>

**标签**: `#energy bills`, `#consumer finance`, `#government support`, `#UK economy`

---

## 全球热点

<a id="item-world-news-1"></a>
### [英国永久禁止向 2009 年起出生者销售烟草制品，成为全球第二例代际禁令](https://www.theguardian.com/society/2027/jan/01/uk-new-smoking-tobacco-ban-sales-anyone-born-after-2008) ⭐️ 9.0/10

英国自本周五起永久禁止向 2009 年 1 月 1 日及以后出生者销售或供应卷烟及其他烟草制品、草本吸烟产品与卷烟纸，相关立法已于去年 4 月获议会批准，目标是打造该国首个“无烟一代”。据报道，英国由此成为全球第二个实施代际烟草销售禁令的国家。卫生领域负责人与政界人士将该法称为公共卫生领域的里程碑；由于报道内容仅部分可见，禁令的具体执行方式、配套执法安排及实际效果尚待观察。

rss · The Guardian · 1月1日 05:00

**「政策影响」** 该禁令将分出生年份逐步扩大覆盖范围，使 2009 年及以后出生的人终身无法合法购买烟草制品，监管执行重点将转向零售商对购买者出生年份的核验与违规销售查处。其长期效果取决于执法落实与需求端的应对（如非正规渠道），目前尚无证据可评估其实际控烟成效。

**标签**: `#公共卫生`, `#烟草管制`, `#英国政策`, `#代际禁令`, `#立法`

---

<a id="item-world-news-2"></a>
### [克什米尔村庄遭雪崩掩埋 至少 60 人死亡](https://www.bbc.co.uk/news/articles/cw0778394981o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

据 BBC 报道，一场雪崩掩埋了克什米尔的一个村庄，造成至少 60 人死亡。报道称，一名部长表示，极端天气使遇难者遗体的搜寻和运回工作“十分困难”。目前救援和遗体回收仍在进行，死亡人数可能随搜救推进而变化。

rss · BBC World · 1月1日 01:43

**「影响」** 极端天气阻碍遗体回收，可能延长搜救和善后工作，并增加当地开展灾害响应和受灾家庭安置的难度。

**标签**: `#avalanche`, `#Kashmir`, `#natural disaster`, `#casualties`, `#extreme weather`

---

<a id="item-world-news-3"></a>
### [特朗普提高对加拿大汽车关税，贸易战升级](https://www.bbc.co.uk/news/articles/cxr556j571y1o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据报道，美国提高了对加拿大汽车征收的关税，被视为美加贸易战的升级。专家表示，这些关税可能扰乱北美汽车产业；该产业规模位居全球第二，仅次于中国。现有信息未说明关税的具体税率、生效时间和适用范围，相关影响仍存在不确定性。

rss · BBC World · 1月1日 04:10

**「影响」** 如果关税措施持续或扩大，依赖美加跨境供应链的汽车制造商和零部件供应商可能面临成本上升与生产调整压力；但具体影响程度取决于尚未披露的税率、时限和覆盖范围。

**标签**: `#US-Canada trade`, `#auto tariffs`, `#North American automotive sector`, `#trade war escalation`, `#international trade policy`

---

<a id="item-world-news-4"></a>
### [龙卷风袭击洛杉矶，强风暴扰乱加州新年庆祝活动](https://www.bbc.co.uk/news/articles/cw622g1xkmn2o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 BBC 报道，一场强风暴于新年期间袭击南加州，洛杉矶据称出现龙卷风。当地正面临持续强降雨、大风和潜在洪水，相关新年庆祝活动受到影响。报道未提供伤亡、财产损失或具体预警范围等信息。

rss · BBC World · 1月1日 02:52

**「公共安全影响」** 南加州居民和在新年假期出行、参加户外活动的人群需关注持续强降雨、大风及洪水风险；洛杉矶的庆祝活动已受风暴干扰。由于报道信息有限，具体影响范围仍不明确。

**标签**: `#自然灾害`, `#美国`, `#加州风暴`, `#龙卷风`, `#洪水风险`

---

## GitHub 全球趋势

### [周榜 TOP 10](https://github.com/trending?since=weekly)

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 8,402 星
2. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 新增 8,531 星
3. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) · 新增 7,424 星
4. [opendatalab/MinerU](https://github.com/opendatalab/MinerU) · 新增 4,706 星
5. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · 新增 8,475 星
6. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 新增 9,499 星
7. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 新增 8,164 星
8. [anhao/ai-pose-gallery-zh](https://github.com/anhao/ai-pose-gallery-zh) · 新增 2,643 星
9. [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) · 新增 2,947 星
10. [shinyobjectz/raea](https://github.com/shinyobjectz/raea) · 新增 2,488 星

### [月榜 TOP 10](https://github.com/trending?since=monthly)

1. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 新增 26,025 星
2. [jesdga95/basalt](https://github.com/jesdga95/basalt) · 新增 8,937 星
3. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · 新增 15,206 星
4. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 新增 9,413 星
5. [langbot-app/LangBot](https://github.com/langbot-app/LangBot) · 新增 9,119 星
6. [google-gemini/demolab](https://github.com/google-gemini/demolab) · 新增 8,854 星
7. [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · 新增 34,539 星
8. [stablyai/orca](https://github.com/stablyai/orca) · 新增 82,420 星
9. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 9,553 星
10. [openai/plugins](https://github.com/openai/plugins) · 新增 5,392 星

### 项目与应用场景

- **Thysrael/Horizon**：用AI构建个人新闻雷达，聚合与筛选新闻，减少噪音、提升信息获取效率。
- **0x0funky/agent-sprite-forge**：将请求转为2D游戏美术的角色、动作、地图及可玩网页游戏，适合游戏原型制作。
- **kalil0321/reverse-api-engineer**：将网站逆向为带类型的API客户端，配合Claude Code等编码助手使用。
- **opendatalab/MinerU**：把PDF、Office等复杂文档转为Markdown/JSON，供LLM与Agent工作流使用。
- **Panniantong/Agent-Reach**：单个CLI让AI代理读取并搜索Twitter、Reddit、YouTube等平台内容，无需API费用。
- **BitterSecurity/Decepticon**：面向红队的自主黑客Agent，用于自动化攻击模拟与渗透测试。
- **nextlevelbuilder/ui-ux-pro-max-skill**：提供设计智能的AI技能，帮助跨平台构建专业UI/UX。
- **anhao/ai-pose-gallery-zh**：开源AI角色参考工作台与ComfyUI插件，含角色设定、姿势、服装和肖像图库及生成工作室。
- **sergebulaev/linkedin-skills**：12个Claude技能，在终端撰写LinkedIn帖子、评论，分析信息流并规划发布节奏。
- **shinyobjectz/raea**：渲染任意内容引擎：用AI指令在本地GPU生成视频、动效、3D和游戏。
- **jesdga95/basalt**：针对NVIDIA Blackwell优化的本地推理引擎。
- **Leonxlnx/cinetic**：由编码代理指导，从代码生成电影感发布影片和动态设计。
- **langbot-app/LangBot**：在聊天平台部署AI Agent，支持工作流、知识库、插件，接入多模型及多种即时通讯平台。
- **google-gemini/demolab**：用于构建和复现Gemini模型演示的技能、提示词与脚本。
- **BaaRai/ARTEX**：自托管、模型无关且证据支撑的AI自主渗透测试系统，用于安全测试。
- **stablyai/orca**：用自有订阅运行多机器人舰队，支持Claude Code、Codex等，覆盖桌面、移动和远程运行时。
- **openai/plugins**：暂无法确认应用场景，请查看项目说明。
{% endraw %}
