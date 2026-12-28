---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 108 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [Asahi Linux 7.4 进展报告详解 Apple 触控板与 Taptic Engine](#item-tech-news-1) ⭐️ 8.0/10
2. [Claude Desktop 加密设备检查模块引争议](#item-tech-news-2) ⭐️ 7.0/10
3. [报告称 M4 Max 上 Linux 续航最高达 2.8 倍](#item-tech-news-3) ⭐️ 7.0/10
4. [SHA-512 缩减轮数碰撞攻击推进至 38 步](#item-tech-news-4) ⭐️ 7.0/10

**财经新闻**
1. [特朗普拒签《2026 年出口管制现代化法案》，但不行使否决权，法案将于 1 月 1 日自动成法](#item-finance-news-1) ⭐️ 9.0/10
2. [特朗普称美国对古巴发动“精确打击”](#item-finance-news-2) ⭐️ 8.0/10
3. [新加坡起诉 Megaspeed，涉英伟达芯片转运](#item-finance-news-3) ⭐️ 7.0/10

**全球热点**
1. [特朗普称美国对古巴发动“精准打击”](#item-world-news-1) ⭐️ 9.0/10
2. [塞尔维亚学生主导运动宣布总统选举获胜](#item-world-news-2) ⭐️ 8.0/10
3. [喀麦隆 Tiakola 演唱会人群挤压致 21 人死亡，主办方被拘留](#item-world-news-3) ⭐️ 8.0/10
4. [被罢免的前总理谢赫·哈西娜现身印度边境，称将返回孟加拉国](#item-world-news-4) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Asahi Linux 7.4 进展报告详解 Apple 触控板与 Taptic Engine](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 发布了 Linux 7.4 进展报告，梳理其面向 Apple Silicon Mac 的持续支持工作。报告的一处重点是对 Apple 触控板与 Taptic Engine 的深入技术解析。这是阶段性的进展更新，并非一次性交付全部功能或完成对 Apple Silicon 的完整支持。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** Asahi Linux 此前的进展更新曾列出 M3 机型的扬声器与耳机音频、CPU 频率切换、big.LITTLE 调度、WiFi、蓝牙、NVMe、键盘和触控板等工作，而 Linux 7.4 已包含首批面向 Apple M4 与 MacBook Neo 的设备树（tool-2-3）。具体到触控板，Taptic Engine 通过 HID 请求配置，并可经由触控板发送自身 HID 报告的同一接口接收这些请求；Yicong 为此编写了 HID 驱动，使其能够像 macOS 那样被正确初始化和配置（tool-2-1）。

**「影响」** 对使用 M4 Pro、M4 Max 或 M5 设备的用户来说，兼容性仍有待后续内核推进：外部报道显示 Linux 7.5 才在设备树层面为这些芯片的原生支持打基础，因此 7.4 周期的进展不能视为这些机型已经获得对等支持（tool-3-3）。

**「社区讨论」** 评论区有读者赞赏报告对硬件细节的拆解，称其 Apple 触控板解析比此前所见都更深入。也有用户表示会等到 Touch ID 获得支持后再安装，并有 M1 Air 用户询问近期的休眠耗电问题是否已有改善。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>
<li><a href="https://pasqualepillitteri.it/en/news/20370/linux-7-4-first-device-trees-apple-m4-macbook-neo">Linux 7 . 4 Arrives With First Device Trees for Apple M4, MacBook Neo</a></li>
<li><a href="https://www.linuxjournal.com/content/linux-75-lays-groundwork-native-apple-m4-pro-m4-max-and-m5-mac-support">Linux 7.5 Lays the Groundwork for Native Apple ... | Linux Journal</a></li>

</ul>
</details>

**标签**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware reverse engineering`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Claude Desktop 加密设备检查模块引争议](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic 承认曾对部分 Claude Desktop 账号运行名为 Umber Finch 的设备检查测试，称其目的是识别违反政策的账号农场和访问权限转售者，并已关闭该测试。一份中文摘要和 Hacker News 讨论称，该模块在 Windows 版离线测试中执行了 153 次系统查询、生成含 136 个字段的报告，涵盖设备唯一标识、硬件、语言与时区、代理与监听端口、键鼠操作、安全启动/TPM 状态和虚拟机特征，还检测 7890 端口以判断是否使用 Clash 等代理内核。评论进一步称，该模块对应 255 KB 的加密二进制 resources/umber-finch.bin，本地没有解密密钥，需服务端通过 /device\_check\_token 下发密钥，且回传 Anthropic 的报告也会被加密；Claude Code 命令行版另有包含账号 ID、工作目录和 Git 分支的采集逻辑。帖子标题将此事称为“木马”，但 Anthropic 仅确认了设备检查测试，未确认恶意意图；该公司表示不读取聊天内容，若未来纳入反滥用机制会说明其工作方式。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 此前一份第三方逆向分析报告针对 Windows 版 Claude Desktop 19.39161.4 的安装包进行了拆解，审查了设备检查封装和加密文件，并明确说明没有进行实时抓包。这提供了本次争议的前情：客户端中的加密设备检查逻辑此前已被观察到，但静态拆包无法单独证明它实际向服务端发送了什么。

**「影响」** 对在代理、虚拟机或共享设备环境中使用 Claude Desktop 的用户，设备唯一标识、代理与监听端口、TPM/安全启动和虚拟机特征都在这次 136 字段报告的采集范围内；如果 Anthropic 未来把此类设备检查纳入反滥用机制，这些环境特征可能成为账号识别或限制的依据，管理员应提前评估是否允许客户端在这些环境中运行并回传相关信息。

**「社区讨论」** 评论区最有信息量的补充来自 tekacs：他称 resources/umber-finch.bin 约 255 KB、只有密文且本地没有密钥，服务端开启相应开关后才会通过 /device\_check\_token 下发密钥，并在回传时再次加密，因此即使抓包也难以审计。争议随后转向信任：AlexErrant 批评“自认好人便可为所欲为”的逻辑，nperez 表示信任受损，Humans 则称连接第三方推理服务、拥有本机 shell 的 Claude Code 类工具本身就有被远程下发工具调用的风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md">claude -risk-control- report /README.en.md at main...</a></li>

</ul>
</details>

**标签**: `#security`, `#privacy`, `#anthropic`, `#claude-desktop`, `#supply-chain`

---

<a id="item-tech-news-3"></a>
### [报告称 M4 Max 上 Linux 续航最高达 2.8 倍](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 7.0/10

一份个人博客报告声称，在 M4 Max 版 MacBook 上使用 Linux，电池续航最高可达原来的 2.8 倍。提交者在 Hacker News 讨论中给出的空闲功耗是 Linux 2.56W、macOS 4.78W，称前者低 46%，空闲续航分别为 39 小时和 21 小时；他还称静态桌面不再产生 GPU 唤醒，后台任务运行在能效核上。报告同时注明测试采用低亮度、每次仅采样 12 秒，因此这些数字属于特定配置下的初步测量，尚非独立复现或上游发布。

hackernews · cwaffles · 12月28日 00:56 · [社区讨论](https://news.ycombinator.com/item?id=51080048)

**「背景」** Apple Silicon Mac 上的 Linux 支持主要来自 Asahi Linux 等社区项目，该项目旨在为这些机器提供完整的 Linux 体验。搜索摘要还称，报告涉及的电池修复已进入 Linux 7.4，并在移植到较新内核后保住了续航表现。

**「影响」** 对考虑在 M4 Max MacBook 上使用 Linux 的开发者，若该结果在常见亮度和持续负载下成立，空闲续航可能显著延长；但 12 秒、低亮度的采样不足以证明编译等高负载场景同样受益，切换前应按实际工作负载复测。

**「社区讨论」** 讨论中，kbuck 认为若这些数字成立，Linux 版 MacBook 会更有吸引力；cedws 提到 Apple 只让 Rosetta 使用硬件 TSO，并猜测 Linux 用户会受限。jcims 则分享了旧笔记本在 Windows 下过热、运行 Linux 时更凉快的经历，但这些都属于个人观点或经验。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://axxzywastaken.github.io/aurora-feed/">M 4 Max on Linux : up to 2.8× the battery life</a></li>
<li><a href="https://asahilinux.org/">Asahi Linux</a></li>

</ul>
</details>

**标签**: `#Linux`, `#Apple Silicon`, `#power management`, `#battery life`, `#Asahi Linux`

---

<a id="item-tech-news-4"></a>
### [SHA-512 缩减轮数碰撞攻击推进至 38 步](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

一篇新论文报告了对缩减轮数 SHA-512 的碰撞攻击进展，据 Hacker News 讨论中引用的论文数据，攻击现已覆盖 80 步中的 38 步，找到一次 38 步碰撞的代价从一年前的 2^99 降至 2^53.58（约 1,479 V100-小时），内存需求为 7.06 GiB。37 步的代价为 2^52.39 次压缩函数计算、99 MiB 内存；而推进到 39 步则跃升至 2^93.01，约多出 2^39.4 倍工作量。作者称该方法同样适用于 SHA-256 的 38–39 步（即 64 轮中的约 60%）。完整 80 步的 SHA-512 未被攻破，这些仍是学术性缩减轮数结果，而非对实际部署算法的破解。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是 NIST SHA-2 哈希族（FIPS PUB 180-4）中的 64 位成员，评估其缩减轮数版本的抗碰撞性，是衡量该算法剩余安全裕度的常用方法。相关攻击的公开记录长期由维基百科等资料汇总，但可能并不总是最新。

**「影响」** 对使用标准全轮 SHA-512 的系统而言，目前无需任何改动；值得注意的是 38 步到 39 步之间代价出现约 2^39.4 倍的悬崖式跃升，说明该技术尚不能廉价地推广到更高步数。由于论文称同类方法可作用于 SHA-256 的 38–39 步，安全团队更应关注的是这一系列的长期进展速度，而非眼前的具体风险。

**「社区讨论」** 评论者普遍认为标题容易误导：stymaar 指出 80 步中的 38 步只是对大幅削弱版本的有效攻击；strenholme 称 SHA-512 已知有 57 轮的攻击，而 SHA-256/512 发布约 25 年至今未被攻破。gustavocesarmar 强调真正的信息量在于 38 步之后的悬崖（2^53.58 到 2^93.01）；xyzmrm 则指出去年至今进展显著，并提到共同作者 Hongbo Yu 也曾参与 2005 年攻破 MD5 和 SHA-1 的论文。另有评论者（512bitCrypto）主张应坚持更大的密钥与内部状态裕度，认为 AI 正在加速攻击改进。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Hash_function_security_summary">Hash function security summary - Wikipedia</a></li>
<li><a href="https://eprint.iacr.org/2026/3595">New Collision Attacks on SHA - 512 | IACR Cryptology ePrint Archive</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#SHA-512`, `#collision attacks`, `#cryptanalysis`, `#security`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普拒签《2026 年出口管制现代化法案》，但不行使否决权，法案将于 1 月 1 日自动成法](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 9.0/10

美国总统特朗普表示不会签署《2026 年出口管制现代化法案》，称其“没有必要”、损害美中关系，但也不会行使否决权，法案将于 2027 年 1 月 1 日自动生效。据该摘要，法案把英伟达 Blackwell 级 AI 芯片的对华出口禁令等性能门槛写入法律，并将单次违规的民事罚款上限从 30 万美元提高到 120 万美元或交易额的 4 倍。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 此前美国对华芯片限制多依赖商务部行政规则，行政部门拥有较大裁量空间；该法案在众议院以 331 票对 0 票、参议院一致通过后送交总统，并把具体性能门槛写入联邦法律，今后若要放宽需经国会修法（tool-2-3、tool-2-2）。

**「影响」** 按该摘要列出的条款，英伟达等企业对华销售顶级 AI 芯片将被禁止，受关注国家实体通过境外云数据中心远程租用美国受管制芯片算力的渠道也需申请许可，三星和 SK 海力士在华存储工厂获得豁免但仍须每年申请特定设备许可。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://finance.yahoo.com/technology/ai/articles/congress-passes-sweeping-ai-chip-224311451.html">Congress passes sweeping AI chip and tool export curbs, sending bill...</a></li>
<li><a href="https://fortune.com/2026/12/22/nvidias-300-billion-day-meets-a-331-0-vote-and-a-156-billion-dip-tech-chips-geopolitics-china/">Nvidia ’s $300 billion day meets a 331-0 vote — and a $150... | Fortune</a></li>

</ul>
</details>

**标签**: `#US export controls`, `#semiconductors`, `#Nvidia`, `#AI chips`, `#US-China relations`

---

<a id="item-finance-news-2"></a>
### [特朗普称美国对古巴发动“精确打击”](https://www.ft.com/content/ea06101e-e5c6-45a7-847b-5936f5a9525e?syn-25a6b1a6=1) ⭐️ 8.0/10

特朗普表示，美国已对古巴的无人机和导弹项目发动“精确打击”，此前已进行数日军事集结。

rss · Financial Times · 12月28日 07:17

**「背景」** 据多家媒体报道，特朗普周一在社交平台 Truth Social 发文宣布此次行动，称打击目标是哈瓦那港的一处军事设施；此前美国已对古巴实施数月经济制裁。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/28/cuba-precision-strike-trump-missile.html">Trump says U.S. launched a ‘precision strike’ against Cuba</a></li>
<li><a href="https://www.cnn.com/2026/12/28/politics/us-strike-cuba-trump-hnk">US launches strike on Cuba, Trump says | CNN Politics</a></li>
<li><a href="https://www.politico.com/news/2026/12/28/trump-announces-strike-on-cuba-01228208">Trump announces &#x27;precision&#x27; strike on Cuba - POLITICO</a></li>

</ul>
</details>

**标签**: `#geopolitics`, `#US foreign policy`, `#Cuba`, `#defense`, `#market risk`

---

<a id="item-finance-news-3"></a>
### [新加坡起诉 Megaspeed，涉英伟达芯片转运](https://www.ft.com/content/505f737a-3daa-4140-83c4-b9749207d811?syn-25a6b1a6=1) ⭐️ 7.0/10

新加坡已对云服务商 Megaspeed 提起刑事诉讼，指其涉嫌协助将英伟达芯片走私至中国；据《金融时报》报道，这是针对此类云服务商的首起刑事案件。

rss · Financial Times · 12月28日 05:54

**「背景」** 此前，新加坡云服务商 Megaspeed International 已因涉嫌违反美国出口管制、将英伟达人工智能芯片转往中国而接受美国调查；新加坡警方此次提出的两项指控称，其以欺诈方式购买并转移了 576 台装有英伟达芯片的服务器。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.freemalaysiatoday.com/category/highlight/2026/12/28/singapore-charges-megaspeed-with-financial-crimes">Singapore charges Megaspeed with financial crimes | FMT</a></li>
<li><a href="https://apnews.com/article/singapore-megaspeed-charges-nvidia-chips-transfers-98d10c6a918aaebd940a7efabb7768c2">Singapore charges Megaspeed in widening Nvidia chip probe ...</a></li>

</ul>
</details>

**标签**: `#Nvidia`, `#export controls`, `#semiconductor smuggling`, `#Singapore`, `#cloud computing`

---

## 全球热点

<a id="item-world-news-1"></a>
### [特朗普称美国对古巴发动“精准打击”](https://www.theguardian.com/world/2026/dec/28/cuba-attack-trump-administration) ⭐️ 9.0/10

美国总统特朗普 12 月 28 日在社交媒体“真实社交”发文称，美军已对古巴发动“精确打击”，声称击中一处军事设施和一座海军船厂，并称古巴全部进攻性武器以及进攻性无人机和导弹项目已被摧毁；这些说法主要来自特朗普本人的帖文，尚无独立核实。据新华社援引美国媒体报道，打击发生于美东时间 28 日凌晨 2 时，目标是古巴军事基础设施，哈瓦那四座仓库被击中；两名美国官员称此次打击“规模有限”，目前没有进一步行动计划。报道还提到，华盛顿此前对古巴实施石油封锁和制裁，严重破坏了古巴的卫生系统与公共服务；关于此次打击的具体规模、伤亡和成效，报道均未提供，原始报道的正文也被截断。

rss · The Guardian · 12月28日 07:45

**「潜在影响」** 如果美方所说的打击得到证实，这将是美国直接对主权国家古巴使用武力，可能显著加剧美古对抗并影响加勒比地区的安全形势；但在伤亡、打击范围与独立核实信息尚不明确的情况下，此事是否会升级或引发后续行动仍不确定。

**标签**: `#美国对古巴军事打击`, `#美古关系`, `#国际安全与地缘政治`, `#特朗普政府`, `#制裁与石油封锁`

---

<a id="item-world-news-2"></a>
### [塞尔维亚学生主导运动宣布总统选举获胜](https://www.bbc.co.uk/news/articles/cw2447qzr0vro?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

塞尔维亚学生主导的运动宣布在总统选举中获胜。该运动候选人拉多米尔·赛契奇（Radomir Saičić）根据民意调查机构 CRTA 的初步数据获得 83.7%的选票。上述结果尚未获得官方确认，目前仅有这一家机构的初步数据。

rss · BBC World · 12月28日 03:10

**标签**: `#Serbia`, `#presidential election`, `#student-led movement`, `#CRTA`, `#preliminary results`

---

<a id="item-world-news-3"></a>
### [喀麦隆 Tiakola 演唱会人群挤压致 21 人死亡，主办方被拘留](https://www.bbc.co.uk/news/articles/c3n0019vj08do?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

喀麦隆 Ngoa-Ekelle 军事体育场举行的 Tiakola 演唱会发生人群挤压事件，造成 21 人死亡。一名政府部长表示，到场观众人数远远超过场馆容量；主办方已被拘留。目前公开信息有限，调查规模及后续政策影响尚不明确。

rss · BBC World · 12月28日 01:13

**「影响与后续」** 主办方被拘留，表明官方已就事件启动问责程序；由于细节有限，尚不清楚调查范围是否会扩大到活动审批、场馆容量核定和现场人群管理。

**标签**: `#Cameroon`, `#crowd crush`, `#disaster`, `#public safety`, `#accountability`

---

<a id="item-world-news-4"></a>
### [被罢免的前总理谢赫·哈西娜现身印度边境，称将返回孟加拉国](https://www.theguardian.com/world/2026/dec/28/sheikh-hasina-arrives-india-bangladesh-border-return) ⭐️ 8.0/10

孟加拉国被罢免的前总理谢赫·哈西娜（Sheikh Hasina）于周一在印度边境首次公开露面，这是她自 2024 年以来的首次公开现身。她计划经贝纳波尔陆路口岸（Benapole Land Port）从自我流亡中返回孟加拉国，尽管她面临死刑判决。报道称，她于 2024 年 8 月在一场导致其政府倒台的学生主导起义后逃往印度；与此同时，孟加拉国国内暴力事件造成至少 1 人死亡、20 人受伤。她的返回能否成行以及国内动荡的实际规模目前仍未得到确认。

rss · The Guardian · 12月28日 06:27

**「潜在影响」** 如果哈西娜按计划返回，可能在孟加拉国引发新一轮政治紧张与社会动荡，并给印度与孟加拉国关系带来压力；但影响程度取决于其是否真正成行及当地局势如何演变，目前尚不确定。

**标签**: `#Bangladesh politics`, `#Sheikh Hasina`, `#South Asia`, `#political instability`, `#exile return`

---

## GitHub 全球趋势

### [周榜 TOP 10](https://github.com/trending?since=weekly)

1. [google/GNM](https://github.com/google/GNM) · 新增 6,797 星
2. [openhackai/OpenHack](https://github.com/openhackai/OpenHack) · 新增 3,707 星
3. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · 新增 8,024 星
4. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 4,365 星
5. [deepseek-ai/3FS](https://github.com/deepseek-ai/3FS) · 新增 2,004 星
6. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) · 新增 7,331 星
7. [fastrepl/anarlog](https://github.com/fastrepl/anarlog) · 新增 3,474 星
8. [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) · 新增 2,930 星
9. [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) · 新增 3,217 星
10. [mlflow/mlflow](https://github.com/mlflow/mlflow) · 新增 1,320 星

### [月榜 TOP 10](https://github.com/trending?since=monthly)

1. [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · 新增 31,941 星
2. [jesdga95/basalt](https://github.com/jesdga95/basalt) · 新增 8,194 星
3. [langbot-app/LangBot](https://github.com/langbot-app/LangBot) · 新增 8,307 星
4. [p-e-w/heretic](https://github.com/p-e-w/heretic) · 新增 6,906 星
5. [stablyai/orca](https://github.com/stablyai/orca) · 新增 75,708 星
6. [openai/plugins](https://github.com/openai/plugins) · 新增 5,056 星
7. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) · 新增 18,300 星
8. [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) · 新增 3,641 星
9. [mksglu/context-mode](https://github.com/mksglu/context-mode) · 新增 10,519 星
10. [MengTo/Skills](https://github.com/MengTo/Skills) · 新增 5,889 星

### 项目与应用场景

- **google/GNM**：参数化人体模型与感知栈的开放生态，首推GNM头部模型，用于人体建模与头部感知研究。
- **openhackai/OpenHack**：开源渗透测试框架，用于安全测试与漏洞验证。
- **Leonxlnx/cinetic**：用代码生成电影级产品启动影片与动效设计，由编码代理导演，适用于宣传视频制作。
- **Thysrael/Horizon**：个人AI新闻雷达，聚合筛选信息、减少噪音，用于高效获取新闻。
- **deepseek-ai/3FS**：高性能分布式文件系统，针对AI训练与推理负载，用于大规模AI存储。
- **kalil0321/reverse-api-engineer**：将网站逆向为类型化API客户端，配合Claude Code、Cursor等编码代理使用。
- **fastrepl/anarlog**：开源本地优先的AI记事本，用于私密会议记录，数据存本地SQLite并自备模型密钥。
- **sickn33/agentic-awesome-skills**：提供4000多个可复用AI代理技能，含本地目录发现与插件，供Claude Code等复用。
- **HKUDS/Vibe-Trading**：个人交易代理，用于辅助用户进行交易决策。
- **mlflow/mlflow**：开源AI工程平台，用于调试、评估、监控和优化LLM与ML模型应用。
- **BaaRai/ARTEX**：AI自主渗透测试系统，自托管、模型无关、带证据支持，用于自动化安全测试。
- **jesdga95/basalt**：针对NVIDIA Blackwell优化的本地推理引擎，用于本地运行模型。
- **langbot-app/LangBot**：可在多个聊天平台工作的AI代理，支持工作流、知识与插件，用于构建聊天机器人。
- **p-e-w/heretic**：免训练的语言模型修改工具，可去除审查、抑制废话、减少谄媚，用于调整模型行为。
- **stablyai/orca**：用自有订阅运行多个机器人代理，支持桌面、移动与远程运行，用于管理代理队伍。
- **openai/plugins**：暂无法确认应用场景，请查看项目说明。
- **VoltAgent/awesome-design-md**：汇集品牌设计系统的DESIGN.md文件，放入项目可让编码代理生成匹配的UI。
- **google-gemini/gemini-skills**：面向Gemini API、SDK及模型与代理交互的技能集合，用于Gemini开发。
- **mksglu/context-mode**：本地插件，将工具输出移出编码代理上下文，用沙箱与SQLite全文搜索减少上下文占用。
- **MengTo/Skills**：面向设计师和构建者的代理技能，用于Codex、Claude、Cursor等AI编码代理构建设计与应用。
{% endraw %}
