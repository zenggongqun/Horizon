---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 45 条内容中筛选出 7 条重要资讯。

---

**科技新闻**
1. [特朗普拒签芯片出口管制法案，法案仍自动成法](#item-tech-news-1) ⭐️ 8.0/10
2. [MinerU 登上 GitHub 每日趋势榜](#item-tech-news-2) ⭐️ 7.0/10
3. [谷歌 Gemini 的 demolab 演示技能库](#item-tech-news-3) ⭐️ 7.0/10
4. [Anthropic 确认 Claude Desktop 设备检查测试并称已关闭](#item-tech-news-4) ⭐️ 7.0/10
5. [Asahi Linux 7.4 进展报告](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI 称 AI 已证明更强 BSD 猜想，结果尚待验证](#item-tech-news-6) ⭐️ 7.0/10
7. [中国发现针对 Windows AI 开发环境的窃密挖矿木马](#item-tech-news-7) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [特朗普拒签芯片出口管制法案，法案仍自动成法](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

美国总统特朗普表示不会签署《2026 年出口管制现代化法案》，认为该法案“没有必要”且损害美中关系，但也不行使否决权；据 AP 报道，法案将于 2027 年 1 月 1 日自动成法。报道概述的条款将总处理性能（TPP）、DRAM 带宽等芯片门槛写入联邦法律，明确限制英伟达 Blackwell 级别 AI 芯片对华出口，并加入位置验证、远程云算力访问许可、代工逐笔许可，以及受控芯片对华和澳门累计出货不得超过美国境内交付量 50% 的要求。法案还把管制延伸至 ASML、东京威力科创等关键设备及已售设备的维护服务，要求盟友在 150 天内对齐规则，并首次纳入针对“模型蒸馏”的条款，同时把单次民事罚款上限从 30 万美元提高到 120 万美元或交易金额的 4 倍。上述具体条款来自 Telegram 对 AP 报道的转述概览，尚需以法案正式文本核实。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 此前美国对华先进芯片限制主要依赖商务部行政规则，总统或行政部门保有较大裁量权；新法案把具体性能门槛写入法律，意味着放松管制需由国会修法。据 ABC News 报道，该法案在国会获得一致通过，特朗普此次允许其不经签署生效被视为一次立场反转。

**「影响」** 对已向中国客户交付设备的半导体设备商而言，已售设备的维护和技术服务被纳入许可制，会直接增加 ASML 等厂商的合规负担；同时，若盟友未在 150 天内对齐管制，美国商务部被要求扩大域外管辖，欧盟委员会和荷兰政府已对此表示反对。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://abcnews.com/Politics/trump-sign-chip-export-control-bill-become-law/story?id=139199507">Trump says he won&#x27;t sign chip export control bill but will ...</a></li>
<li><a href="https://www.nbcnews.com/business/markets/export-controls-nvidia-asml-trump-stocks-rcna615947">New export controls put global AI chip industry on edge</a></li>

</ul>
</details>

**标签**: `#export controls`, `#semiconductors`, `#AI hardware`, `#US-China policy`, `#Nvidia`

---

<a id="item-tech-news-2"></a>
### [MinerU 登上 GitHub 每日趋势榜](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

MinerU 出现在 12 月 28 日的 GitHub 每日趋势榜；这个以 Python 编写的项目当前总星标为 87,566，当日新增 963 星。仓库描述称，它能把 PDF、Office 等复杂文档转换为供 LLM 和 Agent 工作流使用的 Markdown/JSON。该条目仅展示趋势榜与仓库描述，没有披露新版本、发布说明或独立测试结果。

github · opendatalab · 12月28日 07:24

**「背景」** 在检索增强生成和 Agent 工作流中，版式复杂的 PDF、图片与 Office 文档通常需要先解析成机器可读的 Markdown 或 JSON，才能进入后续检索与抽取。MinerU 官方文档列出的输出包括 Markdown、结构化内容和 Middle JSON，并支持 CPU、CUDA、Apple Silicon MPS、WebGPU 以及 Docker 部署。

**「影响」** 对需要把复杂 PDF、图片或 Office 文档接入检索、抽取管线的开发者，MinerU 是一个可评估的开源解析选项；但该趋势榜条目未提供转换准确率、吞吐或具体兼容性限制，生产选型前应核对版本说明并自行测试。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://opendatalab.github.io/MinerU/">MinerU - MinerU - opendatalab.github.io</a></li>

</ul>
</details>

**标签**: `#document parsing`, `#LLM`, `#open source`, `#Python`, `#agentic workflows`

---

<a id="item-tech-news-3"></a>
### [谷歌 Gemini 的 demolab 演示技能库](https://github.com/google-gemini/demolab) ⭐️ 7.0/10

google-gemini/demolab 是谷歌 Gemini 团队的官方演示仓库，使用 JavaScript 编写，提供用于构建和复现 Gemini 模型演示的技能、提示词与脚本。该仓库目前累计获得 11,481 颗星，单日新增 504 颗，并因此出现在 GitHub 每日趋势列表中。

github · google-gemini · 12月28日 07:24

**「背景」** 据其 GitHub 页面介绍，仓库中的技能由 Gemini 团队设计并测试，用户既可以按需安装单个技能，也可以安装完整的 DemoLab 插件，配合常用的 AI 编码助手和包管理器使用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/google-gemini/demolab">GitHub - google - gemini / demolab : Skills , prompts , and scripts used...</a></li>

</ul>
</details>

**标签**: `#Gemini`, `#AI demos`, `#prompt engineering`, `#open source`, `#JavaScript`

---

<a id="item-tech-news-4"></a>
### [Anthropic 确认 Claude Desktop 设备检查测试并称已关闭](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic 已确认，部分 Claude Desktop 账号曾被纳入一项名为 Umber Finch 的设备检查测试，并称该测试已经关闭。流传的离线测试记录称，Windows 版模块执行了 153 次系统查询并生成含 136 个字段的报告，涉及系统语言与时区、设备唯一标识、硬件、代理与监听端口、键鼠操作、安全启动与 TPM 状态及虚拟机特征，还会探测 7890 端口以判断是否使用 Clash 等代理内核；Claude Code 也被指另有账号 ID、工作目录和 Git 分支等采集逻辑。Anthropic 表示，该测试旨在识别违反政策的账号农场和转售 Claude 访问权限者，没有读取聊天内容，若未来决定纳入防滥用机制会进一步说明工作方式。相关讨论还指该模块以加密二进制分发并由服务器控制解密，因此“trojan”的定性仍缺乏独立证据。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** Claude 的设备检查并非首次被记录：一份社区整理的风险控制报告已提到 \`device\_check\_token\` 流程，并指出 OAuth/设备检查请求中的 \`anthropic-device-id\` 头与 \`claude.ai\` 同名 cookie 是两种身份，服务器可分别记录“安装”和“登录会话”。该报告属于社区分析而非 Anthropic 的完整说明，但为理解本次设备标识与代理端口检查提供了技术背景。

**「影响」** 使用代理、虚拟机或受控网络的 Claude Desktop 组织，在允许类似设备检查前需要把 7890 端口探测、代理与虚拟机特征以及 136 字段设备报告纳入终端隐私和合规评估，否则内部网络环境可能被服务端识别。Anthropic 已关闭此次测试，但表示未来可能把相关机制用于防滥用。

**「社区讨论」** 有评论者（tekacs）称，模块文件 \`resources/umber-finch.bin\` 为 255 KB 加密二进制，本地没有密钥；服务器启用后经 \`/device\_check\_token\` 下发密钥，随后回报也加密，因此即使抓包也无法查看发送内容。多名评论者据此质疑这种“先运行加密代码、再要求信任”的做法，并把讨论延伸到 Claude Code 等具备本地命令执行能力的代理在连接第三方推理服务时的信任风险；这些是评论者观点，并非对恶意行为的独立验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md">claude -risk-control- report /README.en.md at main...</a></li>

</ul>
</details>

**标签**: `#AI security`, `#privacy`, `#Claude Desktop`, `#reverse engineering`, `#opaque binaries`

---

<a id="item-tech-news-5"></a>
### [Asahi Linux 7.4 进展报告](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 7.0/10

Asahi Linux 发布了针对 Linux 7.4 的进展报告，介绍其面向 Apple Silicon 的 Linux 支持持续开发。报告重点涉及硬件逆向工程与驱动实现细节，属于阶段性进度说明；现有材料未提供可独立核验的性能数据或完整兼容性清单。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** Asahi Linux 为 Apple Silicon Mac 开发 Linux 内核与驱动支持，并通过向内核邮件列表提交补丁推进上游化。项目页面称 Linux 7.4 已发布，项目随之发布这份进展报告；Phoronix 将其描述为项目在 2026 年底的阶段性总结。

**「社区讨论」** 评论者称赞报告的技术深度，尤其提到对 Apple 触控板 Taptic Engine 的拆解；也有用户报告在 M1 Pro 上以 NixOS 使用 Asahi Linux 的正面体验。另有潜在用户表示会因 Touch ID 尚未支持而暂缓安装，并询问 M1 Air 上睡眠耗电问题是否已改善，说明外设兼容和电源管理仍是采用障碍。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>
<li><a href="https://www.phoronix.com/news/Asahi-Linux-EOY2026">Asahi Linux Ending Out 2026 With Trackpad Improvements... - Phoronix</a></li>

</ul>
</details>

**标签**: `#asahi-linux`, `#linux`, `#apple-silicon`, `#drivers`, `#open-source`

---

<a id="item-tech-news-6"></a>
### [OpenAI 称 AI 已证明更强 BSD 猜想，结果尚待验证](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI 声称其内部 AI 已证明伯奇和斯温纳顿-戴尔（BSD）猜想的更强形式，并已在 GitHub 发布结果，距其 12 月 19 日提出较弱形式的证明仅 6 天。OpenAI 称，模型在过程中提出两个新数学理论，其中一个单独横跨 4 篇配套长文。这些证明仍需独立审查和验证，因此目前只能视为 OpenAI 的声明，而非已确认的数学结果。

telegram · zaihuapd · 12月27日 13:53

**「背景」** 12 月 19 日，OpenAI 先公布了 BSD 猜想的较弱形式；MIT 数学系域名下的一份页面显示，其弱 BSD 及相关结果的 Lean 导出以五个比较器挑战表述，48 项检查全部通过，使用 Lean v4.34.1 和 Mathlib v4.34.1。滑铁卢大学域名下的一份相关页面列出的当前声明包括数域上阿贝尔簇和 Q 上椭圆曲线的强 BSD，以及 Q 上椭圆曲线的黎曼假设等。BSD 猜想是七大千禧年大奖难题之一。

**「影响」** 在独立审查完成前，数学界尚不能把更强 BSD 视为已证定理，也不应据此认定千禧年问题已解决；此前较弱形式的正式证明虽已由独立数学家检查，其书面论证仍有待同行评审，说明形式化检查与同行评审是两道不同关口。Clay 数学研究所对每个千禧年问题设有 100 万美元奖金，只有首个正确解可获得。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://math.mit.edu/~drew/openai-bsd/">Lean exports of OpenAI ’s proofs of weak BSD and related results</a></li>
<li><a href="https://www.math.uwaterloo.ca/~mrubinst/openai_bsd/">OpenAI&#x27;s proof of the strong Birch and Swinnerton-Dyer conjecture</a></li>
<li><a href="https://en.wikipedia.org/wiki/Millennium_Prize_Problems">Millennium Prize Problems - Wikipedia</a></li>
<li><a href="https://latent.tokyo/en/articles/2026-12-21-openai-bsd-rank-lean">OpenAI claims a proof of the BSD rank conjecture. An MIT ...</a></li>

</ul>
</details>

**标签**: `#AI for mathematics`, `#OpenAI`, `#BSD conjecture`, `#theorem proving`, `#research verification`

---

<a id="item-tech-news-7"></a>
### [中国发现针对 Windows AI 开发环境的窃密挖矿木马](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

国家计算机病毒应急处理中心等机构近日通报，在中国境内发现一款针对 Windows 平台人工智能开发环境的木马病毒，它伪装成 Windows 系统服务并在后台长期驻留。该木马通过延时休眠和反调试规避检测，可运行 7 款挖矿程序、挖掘 30 余个币种，并窃取 Claude Code、Cursor IDE、Telegram、Discord 以及 18 款浏览器中保存的登录凭据。通报称这可能造成敏感信息泄露和经济损失；现有材料为对该通报的转述，未列出样本哈希或具体查杀方案。

telegram · zaihuapd · 12月28日 06:00

**「背景」** 本次通报由国家计算机病毒应急处理中心（CVERC）与计算机病毒防治技术国家工程实验室联合发布，相关样本依托国家计算机病毒协同分析平台在境内被发现并支撑分析。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.cctv.cn/2026/12/28/ARTIpx7gTF7pR5CJdEfAF4AV261228.shtml">我国境内发现针对人工智能开发环境的木马病毒_新闻频道_央视网 (cctv....</a></li>

</ul>
</details>

**标签**: `#malware`, `#AI development security`, `#credential theft`, `#cryptomining`, `#Windows`

---
{% endraw %}
