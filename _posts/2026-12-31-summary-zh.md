---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 123 条内容中筛选出 11 条重要资讯。

---

**科技新闻**
1. [Ladybird 独立浏览器引擎发布 Windows alpha 版](#item-tech-news-1) ⭐️ 8.0/10
2. [40C3 演讲：用精心构造的转义序列指纹识别终端模拟器](#item-tech-news-2) ⭐️ 8.0/10
3. [美五机构呼吁加速后量子迁移，NIST 设 2027 年禁用期限](#item-tech-news-3) ⭐️ 8.0/10
4. [NIST 密码算法过渡页面列出后量子迁移与弃用时间线](#item-tech-news-4) ⭐️ 7.0/10

**财经新闻**
1. [金融法、银行业监督管理法修订及央行法修改获通过](#item-finance-news-1) ⭐️ 9.0/10
2. [特朗普签署法案 禁止中国关联汽车在美销售至少至 2042 年](#item-finance-news-2) ⭐️ 9.0/10
3. [Woolworths 称网络攻击造成 6.47 亿美元损失](#item-finance-news-3) ⭐️ 7.0/10

**全球热点**
1. [希腊禁止内阁部长在 Predator 监控软件审判中作证](#item-world-news-1) ⭐️ 8.0/10
2. [土耳其旅游大巴坠崖致 23 死 25 伤](#item-world-news-2) ⭐️ 8.0/10
3. [特朗普签署立法禁止中国汽车进入美国市场](#item-world-news-3) ⭐️ 7.0/10
4. [俄乌新年停火似乎正在维持](#item-world-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Ladybird 独立浏览器引擎发布 Windows alpha 版](https://ladybird.org/posts/windows-alpha/) ⭐️ 8.0/10

独立开源浏览器引擎 Ladybird 现已提供 Windows 版本，目前仍处于 alpha 阶段。该项目从零编写自有引擎，不基于 Chromium，此前用户已在其他桌面平台上试用。

hackernews · frabjoused · 12月30日 16:50 · [社区讨论](https://news.ycombinator.com/item?id=51120999)

**「背景」** Ladybird 是一个完全独立、从零实现的浏览器引擎，而非 Chromium 的分支或封装，这也是它受到关注的主要原因。此次 Windows 版本发布使该引擎在原有的 macOS 等桌面平台之外多了一个可供测试的平台。

**「影响」** Ladybird 网站显示，alpha 版目前覆盖 Windows、macOS 和 Linux；项目仓库提示该软件仍属 alpha，部分网站无法正常工作，也会偶发崩溃，并鼓励用户在浏览器内直接报告坏站。因此，Windows 用户现在可以试用这一非 Chromium 引擎，但不宜把它当作日常主力浏览器。

**「社区讨论」** 有用户（Rezo）认为 Ladybird 是首个适合嵌入的非 Chromium 引擎，指出其性能、运行时体积、API 和许可证都有优势，并称自己已把它用作终端图形框架的渲染后端，预期会出现基于它的 Electron/Tauri 类方案。另一名在 macOS 上试用的用户（gregsadetsky）报告，重 canvas 绘制站点略慢于 Chrome，某个高强度 WebAssembly 乐器约有 50–100ms 的额外延迟，但仍认为从零自研的成果令人印象深刻。也有用户（botanical）表示会继续使用 Firefox，以免进一步分散非企业控制的浏览器市场；另有用户（spapas82）给出的粗略内存数据是：空白启动约 112MB，打开 Google 约 204MB，播放 YouTube 视频约 570MB，打开 5–6 个重站点约 1.5GB，关闭后回落到约 180MB。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ladybird.org/">Ladybird is a truly independent web browser , backed by a non-profit.</a></li>
<li><a href="https://github.com/LadybirdBrowser/ladybird">GitHub - LadybirdBrowser/ ladybird : Truly independent web browser</a></li>

</ul>
</details>

**标签**: `#Ladybird`, `#browser engines`, `#open source software`, `#Windows`, `#web platform`

---

<a id="item-tech-news-2"></a>
### [40C3 演讲：用精心构造的转义序列指纹识别终端模拟器](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 8.0/10

40C3 的一场演讲演示了：向终端模拟器输入几 KB 精心构造的转义序列，就能从中提取可识别该模拟器软件的信息，涉及自动响应的计时侧信道、Unicode 字符宽度差异，以及演讲中点名的 kitty 文件系统相关泄露。演讲者由上述现象出发，讨论了终端在被动接收输入时如何“自报家门”，而非依赖程序主动查询版本号。讨论区补充了更多指纹识别方法（光标位置报告延迟、字符宽度测量），也提出质疑：这类探测是否可靠、是否应该在用户不知情时进行。

hackernews · ryan-c · 12月30日 13:37 · [社区讨论](https://news.ycombinator.com/item?id=51118740)

**「背景」** 终端模拟器需要响应标准转义序列查询（例如光标位置报告、设备属性查询），TUI 程序和 shell 才能正常布局与判断色彩支持。正是这些必须自动给出的回复，以及回复的格式、字符宽度度量和耗时差异，构成了被动识别的信息通道。

**「影响」** 对需要匿名性的场景（例如通过 SSH 登录远程主机，或在聊天服务器上运行终端类应用），终端自动回复的差异可能暴露所用模拟器甚至版本；评论中提到的 ttyscan 一类工具可用于自查本机终端是否容易被这样识别。对应用开发者而言，一条被讨论的替代做法是直接询问用户期望的色彩与显示能力，而不是依赖可能出错的自动探测启发式。

**「社区讨论」** jquast 表示自己研究该问题多年，指出可利用独特的 Unicode 字符宽度测量识别不自报身份的终端，并称光标位置报告（CPR）自动响应的延迟也是非常好的识别指标，为此维护了 ttyscan 与 blessed 中的相关脚本。nuc1e0n 认为，用“不可靠的启发式”自动探测 256 色或 24 位色支持既不可靠，也构成隐私侵犯，更好的做法是把输出展示给用户并询问他们看到什么或想要什么；icecheese 则给出一个正面用例：ASCII 艺术编辑器 Durdraw 若知道用户正在使用的字体，导出 PNG/GIF 时就能更准确地还原画面。piekvorst 表示自己并不使用终端模拟器，而是用 9term 与 Acme 搭配普通文本区域，Bender 则询问演讲中的指纹识别代码是否会在之后公开。

**标签**: `#terminal emulators`, `#fingerprinting`, `#security-privacy`, `#escape sequences`, `#conference talk`

---

<a id="item-tech-news-3"></a>
### [美五机构呼吁加速后量子迁移，NIST 设 2027 年禁用期限](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

美国国家安全局等五家机构 12 月 30 日发布联合声明，呼吁加快迁往后量子密码。NIST 同日更新指南：小于 384 位的椭圆曲线算法现已弃用，2027 年 12 月 31 日后禁用；声明还点名 DSA、已弃用的 Diffie-Hellman 组和配对密码，称这三类最脆弱、需立即缓解。指南将 RSA 等算法列为 2028 年底后弃用，并拟在 2032 年底后全面禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景」** 后量子密码指旨在抵御量子计算攻击的公钥密码算法，通常用于替代 RSA 和椭圆曲线等现有机制。对依赖这些算法的系统而言，迁移会涉及密钥交换、签名及相关协议，而不只是替换一个算法库。

**「影响」** 按这份指南，仍使用小于 384 位椭圆曲线的系统需在 2027 年底前完成迁移；使用 DSA、已弃用 Diffie-Hellman 组和配对密码的系统被要求立即采取缓解措施；RSA 等算法则从 2028 年底后进入弃用阶段，并需为 2032 年底后的拟议禁用做规划。相关组织和供货商因此需要先盘点现有算法与协议依赖，再安排替换顺序。

**「社区讨论」** Hacker News 上，LawnGnome 反驳了“只是重复上次公告”的说法，认为此次对算法类别和具体算法的指导更具体，官方来源仍有价值；jawns 则称这是同一公告的重申，但紧迫性更高。另有评论者关注新期限将如何影响 NIST 800-171/CMMC 2.0 中的 FIPS 加密要求，并注意到此次对 Diffie-Hellman 和配对密码的强调。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Post-quantum_cryptography">Post - quantum cryptography - Wikipedia</a></li>
<li><a href="https://passwork.pro/blog/post-quantum-password-security/">Post - quantum password security: What changes and what to do</a></li>

</ul>
</details>

**标签**: `#post-quantum cryptography`, `#NIST`, `#cryptography policy`, `#cybersecurity`, `#software migration`

---

<a id="item-tech-news-4"></a>
### [NIST 密码算法过渡页面列出后量子迁移与弃用时间线](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 7.0/10

NIST 计算机安全资源中心（CSRC）的“加密算法过渡”页面汇总了从现有公钥算法迁往后量子算法的阶段时间表；社区评论引述该页面称，2028 年 12 月 31 日之后，RSA 以及 P-384 及以上曲线上的椭圆曲线密码都将被列为弃用。页面底部另提供 JSON 格式的算法状态列表；评论者认为，如果 NIST 持续更新，这个列表可以作为定期检查算法状态变化的可机读观测点。评论者也指出，这个页面本身没有新突破，主要变化是把目标从“换到更大的曲线”收紧为“完全后量子”。目前流传的具体日期都来自评论者对页面的转述，所给材料未包含页面原文。

hackernews · jacobedawson · 12月30日 22:47 · [社区讨论](https://news.ycombinator.com/item?id=51125724)

**「背景」** NIST 正在加速将容易受到量子计算攻击的公钥算法（如 RSA 和椭圆曲线密码）替换为 ML-KEM（FIPS 203）、ML-DSA（FIPS 204）和 SLH-DSA（FIPS 205）。根据相关报道，NIST 于 2026 年 10 月 27 日发布了最终的后量子过渡报告。据该报道，RSA 在所有认可的安全强度下都将在 2030 年后弃用、2035 年后禁用。另一份数据集按算法和密钥长度逐项列出批准、可用、弃用、受限、禁用等状态，便于按条目追踪。

**「影响」** 这套 NIST 后量子密码迁移路线图同时支撑美国联邦政府的迁移里程碑，包括行政命令 14412 和 OMB 备忘录 M-26-15 设定的节点；这使联邦机构及其供应商需要盘点加密资产、测试 ML-KEM 与后量子签名标准，并安排预算和迁移进度。对联邦以外的用户来说，按评论引述的节点，仍在生产环境中使用 RSA 或 P-384 及更大曲线椭圆曲线密码的系统（包括常见 SSH 密钥与 TLS 证书链）也需要在 2028 年底之前规划替换路径。

**「社区讨论」** 争论主要集中在时间表是否合理：有评论者认为，“要么有风险、要么完全没风险”的问题一直排到 2028 年之后，在当下节奏中过于宽松，当前不应再制定两年后的时间表；也有人推测，NIST 收紧进度是因为实验室已看到算法容易被更高效破解的早期迹象（这属于个人猜测，评论者同时承认，古典计算机距离破解仍很遥远）。此外，有评论者认为这个页面没有提供上个月之外的新信息，并认为具体公告可能要等到一月中旬假期结束后发布；另有普通开发者询问现在生成 SSH 密钥和 JWT 该用什么算法，但没有得到解答。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition">Cryptographic Algorithm Transition Timelines | CSRC</a></li>
<li><a href="https://shattered.io/rsa-4096-vs-2048-vs-3072-key-size-nist-2030-deprecation-2026/">RSA 4096 vs 2048 vs 3072: All Deprecated After 2030 [2026]</a></li>
<li><a href="https://huggingface.co/datasets/referencesource/nist-cryptographic-algorithm-deprecation-schedule">referencesource/ nist - cryptographic - algorithm - deprecation -schedule...</a></li>
<li><a href="https://evertrust.io/newsroom/nist-ir-8547-post-quantum-cryptography-transition/">Newsroom - NIST IR 8547: The Post - Quantum Cryptography ...</a></li>
<li><a href="https://www.itechguides.com/why-federal-it-leaders-must-act-now-to-deliver-nists-post-quantum-cryptography-transition/">Why Federal IT Leaders Must Act Now on NIST PQC</a></li>

</ul>
</details>

**标签**: `#post-quantum cryptography`, `#NIST standards`, `#security migration`, `#public-key cryptography`, `#software engineering`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [金融法、银行业监督管理法修订及央行法修改获通过](https://www.chinanews.com.cn/cj/2026/12-31/10757944.shtml) ⭐️ 9.0/10

十四届全国人大常委会第二十六次会议 12 月 31 日表决通过金融法、新修订的银行业监督管理法，以及修改中国人民银行法的决定，三项法律均自 2027 年 4 月 1 日起施行。

rss · 中新网财经 · 12月31日 07:19

**「背景」** 现行银行业监督管理法自 2004 年施行、2006 年对个别条款作过修正；其修订草案于 2025 年 12 月提请全国人大常委会首次审议，提出强化穿透式监管，即穿透识别最终投资者和底层资产风险。

**「影响」** 据修订草案公开征求意见时披露，草案共 6 章 80 条，拟完善监管举措并加强金融消费者权益保护，相关要求的变化将直接作用于银行业机构及其客户。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.news.cn/fortune/20251222/d9ab5966edf64c27aee1a767a64626a1/c.html">news.cn/fortune/20251222/d9ab5966edf64c27aee 1 a767a64626a 1 /c.html</a></li>
<li><a href="https://news.qq.com/rain/a/20251227A06BLM00">银 行 业 监 督 管 理 法 修 订 草案公开征求意见_腾讯 新 闻</a></li>

</ul>
</details>

**标签**: `#金融立法`, `#银行业监管`, `#中国人民银行法`, `#全国人大常委会`

---

<a id="item-finance-news-2"></a>
### [特朗普签署法案 禁止中国关联汽车在美销售至少至 2042 年](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 9.0/10

美国总统特朗普 12 月 30 日签署法案，禁止与中国有关联的汽车及相关软件、车联网硬件在美国进口、制造和销售，禁令至少持续到 2042 年。法案允许美国商务部无限期延长禁令，并规定对违规行为处以民事罚款；针对中国重型卡车和巴士的禁令将在 2032 年前生效。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 该法案由美国国会通过，名为《2026 年联网汽车安全法案》，两党议员以国家安全和就业为由推动，是华盛顿数十年来最重大的汽车行业举措之一。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.zerohedge.com/political/congress-passes-chinese-car-ban-until-2042-sends-bill-trumps-desk">Congress Passes Chinese Car Ban Until 2042 , Sends... | ZeroHedge</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#automotive industry`, `#regulation`, `#national security`, `#import ban`

---

<a id="item-finance-news-3"></a>
### [Woolworths 称网络攻击造成 6.47 亿美元损失](https://www.bbc.co.uk/news/articles/cm933gg8dwl2o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

澳大利亚超市巨头 Woolworths 表示，此次网络攻击已造成 10 亿澳元（约 6.47 亿美元）的损失；黑客入侵其系统后，该公司于本月早些时候关闭了网站。

rss · BBC Business · 12月31日 01:52

**「背景」** 据《卫报》报道，这是 Woolworths 在数日内遭遇的第二次网络攻击，其澳大利亚和新西兰的网上购物服务因此下线。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/business/2026/dec/08/woolworths-online-shopping-shut-down-across-australia-and-new-zealand-after-second-cyberattack">Australia Post reveals 5m customers affected by cyber - attack while...</a></li>

</ul>
</details>

**标签**: `#cybersecurity`, `#retail`, `#Woolworths`, `#Australia`, `#corporate incident`

---

## 全球热点

<a id="item-world-news-1"></a>
### [希腊禁止内阁部长在 Predator 监控软件审判中作证](https://www.theguardian.com/world/2026/dec/31/greece-cabinet-ministers-barred-trial-predator-spyware-surveillance) ⭐️ 8.0/10

希腊政府周三援引 1976 年、1985 年和 2019 年禁止披露可能损害希腊利益和国家安全信息的法律，禁止内阁部长在围绕以色列制造 Predator 监控软件丑闻的标志性审判中作证。部长们原定自 1 月 15 日起作证，政府表示此举对保障国家安全是必要的。该审判正值议会选举前数月，相关丑闻已令政府严重难堪，报道并称监控软件公司创始人的上诉正在审理。

rss · The Guardian · 12月31日 06:00

**「影响」** 这一禁令可能限制原定于 1 月 15 日开始的庭审证词来源，并使政府在选举前围绕监控丑闻的问责和司法透明度面临更严格审视。

**标签**: `#希腊`, `#Predator监控丑闻`, `#司法审判`, `#政府透明度`, `#国家安全`

---

<a id="item-world-news-2"></a>
### [土耳其旅游大巴坠崖致 23 死 25 伤](https://www.chinanews.com.cn/gj/2026/12-31/10757833.shtml) ⭐️ 8.0/10

当地时间 12 月 31 日凌晨，一辆从土耳其迪亚巴克尔驶往格鲁吉亚首都第比利斯的旅游大巴，在埃尔祖鲁姆至阿尔特温公路上坠入约 50 米深的山谷。埃尔祖鲁姆省省长表示，事故造成 23 人死亡、25 人受伤，伤者已被送往当地医院救治。另有报道援引土方官员称，这辆大巴载着游客前往格鲁吉亚庆祝新年，车辆在结冰路面失控后坠崖；目前伤亡数字仍可能随救援和救治进展调整。

rss · 中新网国际 · 12月31日 05:01

**「救援与安全影响」** 25 名伤者已被送往当地医院接受治疗；事故发生在冬季结冰路面，再次提示山区长途客运在恶劣天气下面临的交通安全风险。

**标签**: `#土耳其`, `#重大交通事故`, `#大巴坠崖`, `#人员伤亡`, `#埃尔祖鲁姆`

---

<a id="item-world-news-3"></a>
### [特朗普签署立法禁止中国汽车进入美国市场](https://www.bbc.co.uk/news/articles/cr622xg3x9z9o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

BBC 报道称，美国总统特朗普已签署一项立法，禁止中国汽车进入美国市场。报道称，这是华盛顿数十年来规模最大的汽车产业行动之一，背景是对国家安全和就业的担忧。报道未提供该措施的具体范围、生效时间、执行方式及法律依据，相关细节仍有待确认。

rss · BBC World · 12月31日 07:20

**标签**: `#美国贸易政策`, `#中美关系`, `#汽车产业`, `#国家安全`, `#立法`

---

<a id="item-world-news-4"></a>
### [俄乌新年停火似乎正在维持](https://www.bbc.co.uk/news/articles/ckz66dxqwvqyo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 BBC 报道，俄罗斯与乌克兰之间的新年停火将持续至 1 月 1 日傍晚，此前双方均发动了致命打击。该停火目前似乎仍在维持，但现有信息仅有一句，未提供停火范围、监督机制或是否出现违反情况的细节，局势尚未得到确认。

rss · BBC World · 12月31日 06:49

**标签**: `#俄乌战争`, `#停火协议`, `#国际安全`, `#地缘政治`

---

## GitHub 全球趋势

### [周榜 TOP 10](https://github.com/trending?since=weekly)

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 8,288 星
2. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 新增 7,338 星
3. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) · 新增 7,506 星
4. [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) · 新增 4,788 星
5. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 新增 8,594 星
6. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · 新增 8,092 星
7. [opendatalab/MinerU](https://github.com/opendatalab/MinerU) · 新增 3,770 星
8. [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) · 新增 2,790 星
9. [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) · 新增 2,399 星
10. [anhao/ai-pose-gallery-zh](https://github.com/anhao/ai-pose-gallery-zh) · 新增 2,377 星

### [月榜 TOP 10](https://github.com/trending?since=monthly)

1. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 新增 24,528 星
2. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · 新增 14,739 星
3. [google-gemini/demolab](https://github.com/google-gemini/demolab) · 新增 9,640 星
4. [jesdga95/basalt](https://github.com/jesdga95/basalt) · 新增 8,831 星
5. [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · 新增 34,314 星
6. [langbot-app/LangBot](https://github.com/langbot-app/LangBot) · 新增 8,916 星
7. [stablyai/orca](https://github.com/stablyai/orca) · 新增 81,784 星
8. [openai/plugins](https://github.com/openai/plugins) · 新增 5,336 星
9. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) · 新增 20,045 星
10. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 9,290 星

### 项目与应用场景

- **Thysrael/Horizon**：用AI构建个人新闻雷达，聚合过滤资讯，适用于减少信息噪声、获取专属新闻信号。
- **0x0funky/agent-sprite-forge**：将请求转为2D游戏美术的Agent技能，生成角色、动作、地图及可在浏览器游玩的游戏。
- **kalil0321/reverse-api-engineer**：逆向分析网站并生成带类型的API客户端，适配Claude Code、Codex、Cursor等编程工具。
- **NVIDIA/NOCA**：NVIDIA开源的计算机使用Agent与CLI，在隔离目标机上执行桌面、浏览器和终端工作流。
- **nextlevelbuilder/ui-ux-pro-max-skill**：为多平台专业UI/UX设计提供设计智能的AI技能，辅助生成高质量界面方案。
- **Panniantong/Agent-Reach**：让AI Agent通过单一CLI读取和搜索多个社交平台内容，无需API费用，用于互联网信息获取。
- **opendatalab/MinerU**：将PDF、Office等复杂文档转为LLM可用的Markdown/JSON，适用于Agentic工作流的数据预处理。
- **sergebulaev/linkedin-skills**：面向LinkedIn的Claude技能集，可在终端撰写帖子、评论、分析信息流并规划发布节奏。
- **hacksider/Deep-Live-Cam**：仅需单张图片即可实时换脸和一键生成视频深伪，适用于实时面部替换与视频制作。
- **anhao/ai-pose-gallery-zh**：开源AI角色参考工作台与ComfyUI插件，提供角色设定、姿势、服装、肖像四合一图库。
- **BitterSecurity/Decepticon**：面向红队的自主黑客Agent，用于自动化渗透测试与攻击模拟。
- **Leonxlnx/cinetic**：通过代码生成电影感发布影片与动态设计，由编程Agent执导，适用于产品发布视觉制作。
- **google-gemini/demolab**：包含构建与复现Gemini模型演示的技能、提示词和脚本，适用于模型演示开发。
- **jesdga95/basalt**：针对NVIDIA Blackwell优化的本地推理引擎，适用于本地模型推理部署。
- **BaaRai/ARTEX**：自托管、模型无关的AI自主渗透测试系统，提供有证据支撑的漏洞发现，适用于安全评估。
- **langbot-app/LangBot**：可在聊天中工作的AI Agent平台，支持工作流、知识库、插件及多种即时通讯平台机器人。
- **stablyai/orca**：用自有订阅运行一组机器人（如Claude Code、Codex）的平台，支持桌面端、移动端和远程运行时。
- **openai/plugins**：暂无法确认应用场景，请查看项目说明。
- **VoltAgent/awesome-design-md**：收集热门品牌设计系统的DESIGN.md分析文件，放入项目可让编程Agent生成匹配的UI。
{% endraw %}
