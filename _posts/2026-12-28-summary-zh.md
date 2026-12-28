---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 44 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [Asahi Linux 7.4 进度报告：触控板与 Taptic Engine](#item-tech-news-1) ⭐️ 8.0/10
2. [特朗普拒签但不行使否决权，芯片出口管制法案 1 月 1 日成法](#item-tech-news-2) ⭐️ 8.0/10
3. [JSON Huang：用前缀扫描在 GPU 上解析 JSON](#item-tech-news-3) ⭐️ 7.0/10
4. [Anthropic 承认 Claude 桌面版设备检查测试并称已关闭](#item-tech-news-4) ⭐️ 7.0/10
5. [Epoch AI：Nvidia AI 芯片占全球 EUV 产能 6–9%](#item-tech-news-5) ⭐️ 7.0/10
6. [新碰撞攻击将 SHA-512 降轮攻击推进至 38 步](#item-tech-news-6) ⭐️ 7.0/10
7. [OpenAI 称其 AI 已证 BSD 猜想更强形式，结果仍待验证](#item-tech-news-7) ⭐️ 7.0/10
8. [CVERC 通报 Windows AI 开发环境窃密挖矿木马](#item-tech-news-8) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Asahi Linux 7.4 进度报告：触控板与 Taptic Engine](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 发布 7.4 进度报告，继续介绍 Apple Silicon 上的 Linux 支持工作。社区讨论特别提到报告对 Apple 触控板与 Taptic Engine 的深入拆解，有评论者称其细节超出此前所见。现有信息没有提供完整变更清单，具体新增功能、适用设备和发布条件尚不明确。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** 理解这份报告需要知道，Apple Silicon Mac 的触控板通过 HID 报告与系统交互，Taptic Engine 的配置也可经同一接口以 HID 请求完成。据 Asahi Linux 的报告，Yicong 为 Taptic Engine 编写了 HID 驱动，使其能够被正确初始化并按接近 macOS 的方式配置。外部报道还称，7.4 报告涵盖上游内核补丁、M1 MacBook Air/Pro 的 96 kHz 扬声器播放修复、MSR 视频处理驱动、默认触控板掌托误触改进，以及面向 M3 的 KVM 虚拟化补丁。

**「影响」** 对考虑在 Apple Silicon Mac 上安装 Asahi Linux 的用户，Touch ID 未支持以及历史休眠、续航问题仍是需要核对的兼容性条件；依赖指纹解锁或对电源管理敏感的用户，应依据自己机型的最新状态决定是否安装。

**「社区讨论」** 有评论者赞赏报告对触控板与 Taptic Engine 的拆解深度，并有人表示在 M1 Pro 上使用 NixOS 时更偏好 Asahi Linux；另一些评论者则称会因 Touch ID 未支持或过去的休眠、续航问题而暂缓安装。还有人提到过去访问站点时被禁止查看内容，因而对项目持保留态度；这些均为个人经历和意见，并非项目方确认的现状。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>
<li><a href="https://news.lavx.hu/article/asahi-linux-s-linux-7-4-report-spans-m3-vms-msr-video-offload-and-trackpad-fixes">Asahi Linux&#x27;s Linux 7.4 report spans M3 VMs, MSR video ...</a></li>
<li><a href="https://shattered.io/asahi-linux-7-4-palm-rejection-kvm-apple-m3-trackpad-dec-27/">Asahi Linux 7.4 Fixes Palm Rejection, Adds M3 KVM</a></li>

</ul>
</details>

**标签**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware enablement`, `#open source`

---

<a id="item-tech-news-2"></a>
### [特朗普拒签但不行使否决权，芯片出口管制法案 1 月 1 日成法](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

美国总统特朗普表示不会签署《2026 年出口管制现代化法案》，称其“没有必要”、“极其有害”且会损害美中关系，但他同时表示不会行使否决权，法案将于 2027 年 1 月 1 日自动成为法律。根据随消息附上的法案摘要，该法把英伟达 Blackwell 级别芯片的性能门槛（如总处理性能 TPP、DRAM 带宽等指标）直接写入法律，使行政部门难以单方面放松管制，并把限制扩展到云算力远程租用（商务部须在 60 天内出台许可证规则）、晶圆代工产能与出货比例（受控芯片对华及澳门出货量不得超过美国境内交付量的 50%）、已售设备的维护与技术服务，并对未经授权的“模型提取”或蒸馏行为设置制裁和列入实体清单的措施。摘要还称单次违规的民事罚款上限由 30 万美元提高到 120 万美元或交易额的四倍，出口许可须提前 15 天向国会提交申请书副本。上述具体条款均出自该 Telegram 摘要，未见原始法案文本或权威报道逐条确认。

telegram · zaihuapd · 12月28日 01:01

**「从行政规章升级为法律」** 此前美国对华 AI 芯片限制主要依赖商务部的行政规章和逐案许可，行政部门保留较大裁量空间，管制口径可随政府更迭放宽或收紧。据半岛电视台报道，该法案是第 119 届国会会期最后阶段罕见跨党派合力推出的成果，一旦生效，放松管制须经国会修法，行政部门难以单独放行。

**「设备商、盟友与维保合同首当其冲」** 新法案把已售设备的维护服务和盟友半导体设备（摘要举例为荷兰 ASML 的光刻机、日本东京威力科创的设备）纳入许可链条，并将对盟友的对齐要求设为 150 天（最多延长 90 天），据 NBC News 报道，受影响的芯片制造设备商中 ASML 的影响最大；据 CGTN 报道，日本、韩国与欧洲已对这套管制提出反对。中国芯片行业组织则呼吁采取反制措施。企业因此在评估对华出货、境外云算力远程访问和存量设备维保合同时，需要考虑获得许可的路径。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/28/trump-refuses-to-sign-us-congresss-effort-to-restrict-chip-sales-to-china">Trump refuses to sign US Congress’s effort to restrict chip sales to...</a></li>
<li><a href="https://news.cgtn.com/news/2026-12-26/Japan-South-Korea-Europe-push-back-against-US-chip-export-controls-1Tc42Gf2sE0/p.html">Japan, South Korea, Europe push back against US chip export ...</a></li>
<li><a href="https://www.nbcnews.com/business/markets/export-controls-nvidia-asml-trump-stocks-rcna615947">New export controls put global AI chip industry on edge</a></li>
<li><a href="https://insight.tmcnet.com/insight/chinas-chip-industry-urges-retaliation-over-us-export-bill-3aed45">China’s Chip Industry Urges Retaliation Over US Export ... | TMC Insight</a></li>

</ul>
</details>

**标签**: `#芯片出口管制`, `#AI芯片`, `#半导体供应链`, `#美国政策`, `#云算力`

---

<a id="item-tech-news-3"></a>
### [JSON Huang：用前缀扫描在 GPU 上解析 JSON](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

作者发布了一篇技术文章，介绍如何在 GPU 上解析 JSON：把解析状态机表示为一组可并行的前缀扫描（prefix scan）操作，而不是在 CPU 上逐个字符推进。作者同时提到自己的项目 pleasant，称正在本地优化，希望吞吐量和能效都超过 simdjson，但尚未公布与 simdjson 的对比基准。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** 前缀扫描（prefix scan，也称前缀和）可把逐元素累积的计算拆成多个可并行的阶段，常用于把看似串行的状态更新并行化。CPU 侧已有 simdjson 等基于 SIMD 的解析器，其项目方声称速度可达 RapidJSON 的 4 倍、JSON for Modern C++ 的 25 倍，因此常被用作 JSON 解析性能的参照。

**「社区讨论」** 评论主要围绕缺少与 simdjson 的对比基准展开：作者回应称，这个系列旨在分享 GPU 解析算法并展示 pleasant，他正在本地用性能分析工具优化，希望在吞吐量和能效上超过 simdjson，但尚未公开结果。评论者 resarytrew 提醒小文档的 GPU 开销可能抵消收益，关键要看大文件或批处理场景的阈值，以及结果是否需要留在 GPU；GodelNumbering 也报告，其 Metal 版搜索工具在缓存已预热的 256 MiB 合成访问日志上，针对 256 个请求 ID 做搜索时比 ripgrep 快 3.4–3.8 倍。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/simdjson/simdjson">GitHub - simdjson/simdjson: Parsing gigabytes of JSON per ... GitHub - simdjson/json_benchmark_results: Extensive benchmark ... A Rust library takes JSON parsing to the GPU | StartupHub.ai JSON Huang · 83 HN comments | Zeli simdjson Benchmark - OpenBenchmarking.org Some simdjson benchmarks</a></li>

</ul>
</details>

**标签**: `#GPU computing`, `#JSON parsing`, `#parallel algorithms`, `#performance engineering`, `#open source`

---

<a id="item-tech-news-4"></a>
### [Anthropic 承认 Claude 桌面版设备检查测试并称已关闭](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic 已确认，部分 Claude Desktop 账号上曾运行一项名为 Umber Finch 的设备检查测试，用于识别账号农场和转售 Claude 访问权限；公司称该检查未读取聊天内容，测试现已关闭，若未来纳入防滥用机制会说明工作方式。Windows 版离线测试中，该模块执行 153 次系统查询、生成 136 字段报告，涉及设备唯一标识、硬件、代理与监听端口、键鼠操作、安全启动/TPM、虚拟机特征，并探测 7890 端口以判断是否使用 Clash 等代理内核；Claude Code 命令行版另有采集账号 ID、工作目录和 Git 分支等逻辑。社区逆向分析称，模块以约 255 KB 的加密二进制 resources/umber-finch.bin 分发，密钥由服务端通过 /device\_check\_token 按需下发，回传报告也加密，因此抓包难以确认内容；所谓“木马”的说法未获证实。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** Umber Finch 是逆向分析者在 Claude Desktop 中发现的内部模块：它以加密的 resources/umber-finch.bin 随客户端分发，只有在 Anthropic 服务器要求时才下发解锁密钥并收集报告。相关说法最初来自开发者的逆向分析及社交媒体传播；在 Anthropic 回应前，报道指出外界最关键的疑问仍是实际有多少数据会被上传。

**「影响」** 对使用 Claude Desktop 的企业和安全团队而言，这一设计意味着客户端可能携带服务端按需解锁、加密回传的设备指纹代码，单靠本地抓包或客户端包体审计很难验证其实际行为。若组织有严格的终端合规或隐私要求，需要依赖供应商披露，或通过出站网络限制和终端监控降低风险。

**「社区讨论」** 评论中的主要批评是，即便回传数据未必恶意，服务端下发密钥并加密回传报告的设计也让用户无法通过抓包确认实际内容；也有人追问，既然载荷加密，外界如何得到 136 个字段的清单。另有评论者认为 Claude Code 及连接第三方推理服务的工具本身拥有本地 shell 权限，会放大对客户端与推理服务信任的担忧。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://explainx.ai/blog/claude-desktop-umber-finch-device-check-136-fields-claimed-vs-verified-december-2026">Claude Desktop Umber Finch: 136 Fields, Verified? | explainx ...</a></li>
<li><a href="https://xerj.org/science/umber-finch-claude-desktop-device-check">Umber Finch: Claude Desktop Device Check, 153 Queries - xerj.org</a></li>

</ul>
</details>

**标签**: `#AI security`, `#privacy`, `#Claude Desktop`, `#supply-chain security`, `#transparency`

---

<a id="item-tech-news-5"></a>
### [Epoch AI：Nvidia AI 芯片占全球 EUV 产能 6–9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI 估算，Nvidia 的 AI 芯片目前占用全球 EUV 光刻产能的 6–9%，高于 2023 年的约 1%。这一估算为衡量 AI 硬件对先进光刻设备的占用提供了量化参考，但属于估算区间，并非厂商披露或独立测量的实际占用数据。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景」** EUV（极紫外）光刻是量产高精度处理器的关键工艺。荷兰 ASML 是全球唯一的 EUV 光刻机供应商，因此全球先进制程的产能扩张都受其设备交付和运行能力约束。

**「影响」** 对同样依赖全球 EUV 光刻产能的其他芯片厂商而言，Nvidia AI 芯片的占用份额上升意味着可分配的先进制程产能更紧。Epoch AI 估计该份额从 2023 年的 0.6–1.2% 升至 2025 年的 4.1–6.6%，2026 年为 5.8–8.9%，并预计 2027 年上半年达到 6.3–11.0%。

**「社区讨论」** 评论中有人指出，EUV 设备集中于荷兰一家公司是供应链的脆弱点，理论上可通过打击这一家公司拖慢 AI；也有人表示 Nvidia 的占比低于其预期。上述均为评论者观点，而非已证实的影响评估。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://liveinthefuture.org/stories/asml-euv-bottleneck-ai-chip-ceiling">ASML Builds 60 Machines a Year. They&#x27;re the Bottleneck for ...</a></li>
<li><a href="https://shattered.io/nvidia-ai-chips-6-9-percent-world-euv-capacity-epoch-ai-estimate-dec-28/">Nvidia EUV Capacity: 6-9% of World Supply, Epoch AI</a></li>
<li><a href="https://ai-tldr.dev/releases/epoch-nvidia-euv-capacity-share/">Epoch AI — Nvidia&#x27;s AI chips use 6–9% of world EUV capacity ...</a></li>

</ul>
</details>

**标签**: `#AI hardware`, `#semiconductors`, `#EUV lithography`, `#Nvidia`, `#supply chain`

---

<a id="item-tech-news-6"></a>
### [新碰撞攻击将 SHA-512 降轮攻击推进至 38 步](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

一篇新的密码分析论文把针对降轮 SHA-512 的实用碰撞攻击推进到 38 步，并报告了降轮 SHA-256 的类似结果；完整 80 步 SHA-512 仍未被攻破。这里的“实用”是指对步数缩减版本可在现实计算资源下完成碰撞，而不是对部署中的完整 SHA-512 构成实际破解。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是 NIST SHA-2 家族的 64 位成员（FIPS PUB 180-4），完整压缩函数为 80 步；密码学界常通过步数缩减版本的碰撞攻击来评估其剩余安全裕度，并区分仅在理论上可行与可在实际资源下执行的攻击。

**「影响」** 此前针对 SHA-512 标准 IV 的实用碰撞只达到 36 步，37、38、39 步攻击分别约需 2^75.2、2^99.0 和 2^101 次压缩；新的 38 步实用结果把这一边界向前推了两步，也为评估完整 80 步版本还剩多少安全裕度提供了更紧的基准。对部署完整 SHA-512 的系统，这尚不构成已可利用的碰撞风险或迁移要求。

**「社区讨论」** 评论者之间对意义看法不一：有评论者强调这仍是削弱版上的结果，完整 SHA-512 有 80 步且未破，标题可能造成误解；另一些则用代价断崖说明 38 步为何是当前实用边界——从 37 步到 38 步工作量只增约 2.3 倍，而 38 步到 39 步从 2^53.58 跳到 2^93.01 次压缩（约 7500 亿倍）。还有评论者以两年来步数和成本的变化为依据，主张应选择更大的安全参数以保留裕度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Hash_function_security_summary">Hash function security summary - Wikipedia</a></li>
<li><a href="https://eprint.iacr.org/2026/3595">New Collision Attacks on SHA - 512 | IACR Cryptology ePrint Archive</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#SHA-512`, `#collision attacks`, `#cryptanalysis`, `#reduced-round attacks`

---

<a id="item-tech-news-7"></a>
### [OpenAI 称其 AI 已证 BSD 猜想更强形式，结果仍待验证](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI 称其内部 AI 已证明伯奇和斯温纳顿-戴尔（BSD）猜想的更强形式——该猜想是七大千禧年大奖难题之一——并将结果发布在 GitHub 上，距 12 月 19 日提出较弱形式的证明仅隔 6 天。这一结果目前仍只是 OpenAI 的声明，其两份证明都需要独立审查和验证，尚未经同行评审。据称该模型在过程中提出两个新数学理论，其中一个单独就横跨 4 篇配套长文；伦敦数学教授 Abhishek Saha 表示，这显示出类似递归自我改进的迹象。

telegram · zaihuapd · 12月27日 13:53

**「背景」** BSD 猜想是七个千禧年大奖难题之一，据 12 月 21 日的报道，其相关内容涉及椭圆曲线的秩（rank）。在此次更强形式之前，OpenAI 于 12 月 19 日提出较弱形式的证明；据 MIT 页面及媒体报道，对应的 Lean 形式化验证文件于 12 月 20 日公开，一名独立数学家检查了该形式化证明，但书面论证仍在等待同行评审。

**「影响」** 对关注该问题的研究者而言，GitHub 上的证明文件是自行审查的起点，但在独立审查完成前，不宜把 BSD 猜想视为已解决；由于一个理论就分散在 4 篇配套长文中，复核门槛与所需工作量都会明显高于单一短证明。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://latent.tokyo/en/articles/2026-12-21-openai-bsd-rank-lean">OpenAI claims a proof of the BSD rank conjecture. An MIT ...</a></li>
<li><a href="https://math.mit.edu/~drew/openai-bsd/">Verification files for Lean proofs of the weak Birch and ...</a></li>
<li><a href="https://www.scientificamerican.com/article/openai-solves-million-dollar-math-problem-the-birch-and-swinnerton-dyer-conjecture/">OpenAI just solved another million-dollar math problem</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#AI for mathematics`, `#BSD conjecture`, `#proof verification`

---

<a id="item-tech-news-8"></a>
### [CVERC 通报 Windows AI 开发环境窃密挖矿木马](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

国家计算机病毒应急处理中心等机构通报，境内发现一种针对 Windows 平台人工智能开发环境的复合型木马，可伪装成系统服务长期驻留后台，并通过延时休眠和反调试规避检测。该木马会窃取 Claude Code、Cursor IDE、Telegram、Discord 以及 18 款浏览器中保存的登录凭据，同时运行 7 款挖矿程序、挖掘 30 余种币种，占用 CPU 和 GPU 算力。通报未提供样本哈希、IOC、受影响版本或修复指引，目前属于机构预警，而非经独立验证的感染规模数据。

telegram · zaihuapd · 12月28日 06:00

**「通报来源」** 国家计算机病毒应急处理中心与计算机病毒防治技术国家工程实验室依托国家计算机病毒协同分析平台，在境内发现该木马，并于 12 月 28 日发布预警报告。此类复合型木马同时滥用本机 CPU 和 GPU 算力，并把 AI 编程助手、即时通信软件和浏览器纳入凭据搜集范围。

**「实际影响」** 对使用 Windows 开发机的 AI 开发者而言，感染后 Claude Code、Cursor、Telegram、Discord 和浏览器中的登录凭据可能一并暴露，同时本机 CPU 和 GPU 会被持续占用。由于通报没有给出样本哈希、IOC 或受影响版本，组织尚无法据此直接定位或核查具体主机。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.toutiao.com/article/7724217485536379430/">国家计算机病毒应急处理中心预警：我国境内发现针对AI开发环境的木马...</a></li>

</ul>
</details>

**标签**: `#malware`, `#credential theft`, `#AI developer tools`, `#cryptojacking`, `#security advisory`

---
{% endraw %}
