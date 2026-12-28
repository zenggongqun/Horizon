---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 44 items, 8 important content pieces were selected

---

**Technology News**
1. [Asahi Linux publishes 7.4 progress report on Apple Silicon support](#item-tech-news-1) ⭐️ 8.0/10
2. [Trump won't sign 2026 chip export bill; it becomes law Jan. 1](#item-tech-news-2) ⭐️ 8.0/10
3. [JSON Huang: parsing JSON on GPUs with parallel scan](#item-tech-news-3) ⭐️ 7.0/10
4. [Anthropic says it disabled encrypted Umber Finch check in Claude Desktop](#item-tech-news-4) ⭐️ 7.0/10
5. [Nvidia AI chips use 6–9% of global EUV capacity, up from 1% in 2023](#item-tech-news-5) ⭐️ 7.0/10
6. [Practical 38-Step SHA-512 Collisions, Full 80-Step Hash Unbroken](#item-tech-news-6) ⭐️ 7.0/10
7. [OpenAI claims AI proved stronger form of BSD conjecture](#item-tech-news-7) ⭐️ 7.0/10
8. [中国机构预警针对 Windows AI 开发环境的木马，窃取凭据并盗用算力](#item-tech-news-8) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Asahi Linux publishes 7.4 progress report on Apple Silicon support](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux has published its Linux 7.4 progress report, covering continued work to run Linux on Apple Silicon Macs. The report includes a detailed explanation of the Apple trackpad and Taptic Engine, which commenters highlighted as unusually deep. The item does not include the full report text, so specific changes, availability, and compatibility details are not independently available here.

hackernews · hjun1052 · Dec 27, 10:13 · [Discussion](https://news.ycombinator.com/item?id=51072336)

**「Background」** Asahi Linux is an effort to bring Linux to Apple Silicon Macs; its progress reports cover kernel patches and hardware-enablement work. A secondary summary of the Linux 7.4 report says it spans upstream kernel patches, a fix for 96 kHz speaker playback on M1 MacBook Air and Pro, a new MSR video-processing driver, improved trackpad palm rejection, and M3 virtualization support. The report also describes a HID driver for the Taptic Engine that allows the actuator to be initialized and configured much as macOS does.

**「Community discussion」** Commenters praised the report's trackpad and Taptic Engine explanation as unusually deep, with one quoting its description of wavefront interference. Other users said they are holding off on installing because Touch ID is unsupported or because of historical battery-life and sleep-bug concerns, and one said the project remains tarnished for them by an earlier site-access block.

<details><summary>References</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>
<li><a href="https://news.lavx.hu/article/asahi-linux-s-linux-7-4-report-spans-m3-vms-msr-video-offload-and-trackpad-fixes">Asahi Linux&#x27;s Linux 7.4 report spans M3 VMs, MSR video ...</a></li>

</ul>
</details>

**Tags**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware enablement`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Trump won't sign 2026 chip export bill; it becomes law Jan. 1](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

President Donald Trump said he will not sign the Export Controls Modernization Act of 2026, calling it unnecessary and harmful to U.S.-China relations, but he also will not veto it; without his signature, the bill is set to become law on January 1, 2027. The legislation would turn prior Commerce Department rules into statute, writing in performance thresholds such as total processing performance and DRAM bandwidth and barring exports to China of Nvidia Blackwell-class AI chips. It would also require location-verification mechanisms for controlled chips, direct Commerce to issue a cloud-access licensing rule within 60 days, cap cumulative China and Macau shipments of a controlled chip at 50% of U.S. deliveries, and extend permitting to maintenance of foreign chipmaking equipment. Civil penalties would rise from $300,000 to $1.2 million or four times the transaction value, and Commerce would have to notify Congress 15 days before approving certain licenses.

telegram · zaihuapd · Dec 28, 01:01

**「Background」** The Export Controls Modernization Act of 2026 followed a rare bipartisan push in the final days of the 119th Congress, Al Jazeera reported. Earlier U.S. limits on advanced AI-chip exports to China relied mainly on Commerce Department regulations that the executive branch could revise.

**「Impact」** For chipmakers, foundries and cloud providers serving Chinese customers, the practical burden is new licensing and traceability: remote access to controlled U.S. AI chips would require permits, and foreign equipment suppliers would need authorization to maintain tools already sold. ASML is among the most exposed because it supplies advanced lithography equipment, and CGTN reported pushback from Japan, South Korea and Europe; the source summary notes that Samsung and SK Hynix's China memory fabs are exempt but still need annual permits for specified equipment.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/28/trump-refuses-to-sign-us-congresss-effort-to-restrict-chip-sales-to-china">Trump refuses to sign US Congress’s effort to restrict chip sales to...</a></li>
<li><a href="https://news.cgtn.com/news/2026-12-26/Japan-South-Korea-Europe-push-back-against-US-chip-export-controls-1Tc42Gf2sE0/p.html">Japan, South Korea, Europe push back against US chip export ...</a></li>
<li><a href="https://www.nbcnews.com/business/markets/export-controls-nvidia-asml-trump-stocks-rcna615947">New export controls put global AI chip industry on edge</a></li>

</ul>
</details>

**Tags**: `#芯片出口管制`, `#AI芯片`, `#半导体供应链`, `#美国政策`, `#云算力`

---

<a id="item-tech-news-3"></a>
### [JSON Huang: parsing JSON on GPUs with parallel scan](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

A technical post explains “JSON Huang,” an algorithm for parsing JSON on GPUs by applying a parallel prefix-sum scan to a state machine expressed with monoids. The write-up covers the implementation and tradeoffs and links to the \`pleasant\` library, but it does not present end-to-end benchmarks against CPU parsers such as simdjson. The author says requests for simdjson comparisons prompted local work on throughput and energy efficiency, guided by \`graph.profile\(\)\` measurements of each computation-graph stage.

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**「Background」** The post follows requests to compare the GPU parser with simdjson, a widely used CPU JSON parser built around SIMD instructions and microparallel algorithms.

**「Impact」** Teams considering GPU JSON parsing should benchmark their own document sizes and batch shapes first: no end-to-end throughput or energy result is supplied, and data-transfer overhead can erase gains for small inputs.

**「Community discussion」** Commenters focused on when GPU parsing pays off: resarytrew argued that overhead will likely erase gains for small documents and that transfer costs must be measured, especially for large files or batches that remain on the GPU. The author acknowledged the benchmark requests and said local work aims to beat simdjson in throughput and efficiency, while ashvardanian said StringZilla v6’s release candidate already includes SIMD CPU and GPU backends for strings.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/simdjson/simdjson">GitHub - simdjson/simdjson: Parsing gigabytes of JSON per ... GitHub - simdjson/json_benchmark_results: Extensive benchmark ... A Rust library takes JSON parsing to the GPU | StartupHub.ai JSON Huang · 83 HN comments | Zeli simdjson Benchmark - OpenBenchmarking.org Some simdjson benchmarks</a></li>

</ul>
</details>

**Tags**: `#GPU computing`, `#JSON parsing`, `#parallel algorithms`, `#performance engineering`, `#open source`

---

<a id="item-tech-news-4"></a>
### [Anthropic says it disabled encrypted Umber Finch check in Claude Desktop](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic has acknowledged that Claude Desktop included an encrypted device-check module called Umber Finch and says it has turned the test off. According to the report, an offline Windows test produced 153 system queries and a 136-field report covering hardware identifiers, language and time zone, proxy and listening ports including port 7890 used by Clash, Secure Boot and TPM state, VM indicators, and keyboard and mouse activity; Claude Code reportedly has separate collection logic for account ID, working directory, and Git branch. Anthropic said the test ran only on some Claude Desktop accounts to identify account farms and people reselling Claude access, that it did not read chats, and that it would explain the mechanism if it becomes part of anti-abuse enforcement.

hackernews · stefan\_ · Dec 28, 02:32 · [Discussion](https://news.ycombinator.com/item?id=51080837)

**「Background」** External write-ups describe the module as resources/umber-finch.bin, unlocked at runtime by a key from Anthropic's server; the claims trace to a reverse-engineering write-up and a viral X post rather than Anthropic documentation \(tool-1-1, tool-1-2\). One account says the offline test used Claude Desktop for Windows version 20.3155.1, and that Anthropic's Addy Osmani said on December 27, 2026 that the check was turned off \(tool-1-2\).

**「Impact」** For organizations that review endpoint software, the practical consequence is that standard inspection may not reveal what the client collects: the module is an encrypted binary whose key and report path are gated server-side, so IT teams should require documentation of the gate before broad deployment or restrict Claude Desktop in sensitive environments.

**「Community discussion」** Commenters debated how to characterize the risk: one said the 255 KB encrypted blob had no local decryption key and sent its report back encrypted, making traffic inspection ineffective, while another asked how a 136-field list could be known if the payload was opaque. Others argued more broadly that Claude Code is effectively a remote-access risk when connected to a third-party inference provider, and one criticized Anthropic's "we're the good guys" rationale for opaque code.

<details><summary>References</summary>
<ul>
<li><a href="https://explainx.ai/blog/claude-desktop-umber-finch-device-check-136-fields-claimed-vs-verified-december-2026">Claude Desktop Umber Finch: 136 Fields, Verified? | explainx ...</a></li>
<li><a href="https://xerj.org/science/umber-finch-claude-desktop-device-check">Umber Finch: Claude Desktop Device Check, 153 Queries - xerj.org</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#privacy`, `#Claude Desktop`, `#supply-chain security`, `#transparency`

---

<a id="item-tech-news-5"></a>
### [Nvidia AI chips use 6–9% of global EUV capacity, up from 1% in 2023](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI estimates that Nvidia's AI chips now use 6–9% of global extreme-ultraviolet \(EUV\) lithography capacity, up from about 1% in 2023. The data insight presents the figure as an estimate of Nvidia's share of world EUV capacity rather than a measured allocation or a figure reported by Nvidia.

hackernews · acossta · Dec 27, 13:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「Background」** EUV lithography is used for advanced chip production, and ASML is the sole manufacturer of EUV lithography tools. A July 2026 analysis estimated that about 280 EUV machines running 24/7 could service roughly 30 million advanced wafer starts per year, with every chipmaker sharing that pipeline.

**「Impact」** Epoch AI projects Nvidia's share of global EUV capacity at 6.3–11.0% for the first half of 2027; if that projection holds, Nvidia's AI chips would absorb a larger portion of global EUV capacity and leave a smaller share for other chipmakers.

**「Community discussion」** Commenters focused on supply-chain concentration: one called the reliance on a single Dutch EUV supplier a vulnerable spot that could slow AI, while another said Nvidia's 6–9% share was lower than expected.

<details><summary>References</summary>
<ul>
<li><a href="https://liveinthefuture.org/stories/asml-euv-bottleneck-ai-chip-ceiling">ASML Builds 60 Machines a Year. They&#x27;re the Bottleneck for ...</a></li>
<li><a href="https://ai-tldr.dev/releases/epoch-nvidia-euv-capacity-share/">Epoch AI — Nvidia&#x27;s AI chips use 6–9% of world EUV capacity ...</a></li>

</ul>
</details>

**Tags**: `#AI hardware`, `#semiconductors`, `#EUV lithography`, `#Nvidia`, `#supply chain`

---

<a id="item-tech-news-6"></a>
### [Practical 38-Step SHA-512 Collisions, Full 80-Step Hash Unbroken](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

New cryptanalysis extends practical collision attacks on SHA-512 to 38 of its 80 steps, with the 38-step attack reported at 2^53.58 compressions and about 7.06 GiB of memory, down from a prior 2^99 estimate. The paper also reports that the methods apply to 38–39 steps of SHA-256. Neither the full 80-step SHA-512 nor the full 64-step SHA-256 is broken, and work jumps to 2^93.01 compressions at 39 steps.

hackernews · quantumauditlab · Dec 27, 11:10 · [Discussion](https://news.ycombinator.com/item?id=51072633)

**「Background」** SHA-512 is the 64-bit member of NIST's SHA-2 family specified in FIPS 180-4 and runs 80 steps. Cryptanalysts study step-reduced variants to measure how much security margin remains before an attack could threaten the full function; a collision in a reduced-round variant does not by itself invalidate the standard hash.

**「Impact」** The concrete consequence is for cryptanalysts and anyone using reduced-round SHA-512: the eprint abstract notes that prior practical collisions with the standard IV reached 36 steps, while 37-, 38-, and 39-step attacks were theoretical at 2^75.2, 2^99.0, and about 2^101 compressions. Developers deploying full SHA-512 or SHA-256 have no migration action to take on this result alone.

**「Community Discussion」** Commenters broadly read the paper as specialist progress on a heavily weakened variant, not a break of deployed SHA-512: one noted that known attacks already reach 57 rounds and that SHA-2 has remained unbroken after 25 years, while another stressed the cliff from 38 to 39 steps—work rises from 2^53.58 to 2^93.01 compressions \(roughly 750 billion times\) after memory had jumped from 99 MiB at 37 steps to 7.06 GiB at 38. One commenter argued for larger security margins, asserting that AI is accelerating cryptanalysis.

<details><summary>References</summary>
<ul>
<li><a href="https://eprint.iacr.org/2026/3595">New Collision Attacks on SHA - 512 | IACR Cryptology ePrint Archive</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#SHA-512`, `#collision attacks`, `#cryptanalysis`, `#reduced-round attacks`

---

<a id="item-tech-news-7"></a>
### [OpenAI claims AI proved stronger form of BSD conjecture](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI says an internal AI system has produced a proof of a stronger form of the Birch and Swinnerton-Dyer conjecture, one of the seven Millennium Prize problems, and posted the result on GitHub six days after a weaker-form proof on Dec. 19. OpenAI says the model also proposed two new mathematical theories in the process, one of which alone spans four long companion papers. Abhishek Saha, a London-based mathematics professor, said the work shows signs reminiscent of recursive self-improvement. Both proofs still require independent review and verification.

telegram · zaihuapd · Dec 27, 13:53

**「Background」** The stronger claim follows OpenAI's Dec. 19 claim of a proof of the weaker rank part of BSD. An independent mathematician had checked a formal Lean proof, but the written argument still awaited peer review, and MIT hosted verification files for the Lean proofs.

**「Impact」** For mathematicians, the practical next step is independent checking of the stronger proof and its four-paper theory before the result can be cited as established mathematics.

<details><summary>References</summary>
<ul>
<li><a href="https://latent.tokyo/en/articles/2026-12-21-openai-bsd-rank-lean">OpenAI claims a proof of the BSD rank conjecture. An MIT ...</a></li>
<li><a href="https://math.mit.edu/~drew/openai-bsd/">Verification files for Lean proofs of the weak Birch and ...</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#AI for mathematics`, `#BSD conjecture`, `#proof verification`

---

<a id="item-tech-news-8"></a>
### [中国机构预警针对 Windows AI 开发环境的木马，窃取凭据并盗用算力](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心等机构发布预警称，境内发现一种针对 Windows 平台人工智能开发环境的复合型木马。该木马伪装成 Windows 系统服务在后台长期驻留，借助延时休眠和反调试等手段规避检测，可调用 7 款挖矿程序挖掘 30 余个币种，并窃取 Claude Code、Cursor IDE 等 AI 编程助手、Telegram 与 Discord 等即时通讯软件以及 18 款浏览器中保存的登录凭据。目前公开通报未给出样本哈希、感染指标、受影响版本或修复指引，相关信息来自二手摘要。

telegram · zaihuapd · Dec 28, 06:00

**「背景」** 国家计算机病毒应急处理中心于 12 月 28 日发布该预警报告，并与其技术支持单位计算机病毒防治技术国家工程实验室通过国家计算机病毒协同分析平台开展样本分析。该中心是中国负责计算机病毒监测、预警与应急响应的官方机构。

**「影响与建议」** 受影响的是在 Windows 上使用 AI 编程助手和桌面通讯工具的开发者：一旦主机被植入，这些程序与浏览器中保存的登录凭据可能被窃取，同时本机 CPU 和 GPU 算力会被长期占用。由于本次通报未附带样本哈希和感染指标，仅凭该通告难以进行主机排查和检测规则部署，开发者应优先轮换相关凭据并关注后续技术细节。

<details><summary>References</summary>
<ul>
<li><a href="https://www.toutiao.com/article/7724217485536379430/">国家计算机病毒应急处理中心预警：我国境内发现针对AI开发环境的木马...</a></li>
<li><a href="https://finance.sina.com.cn/tech/roll/2026-12-28/doc-inkfshhn6142734.shtml">专盯Windows AI开发者！我国发现新型木马病毒：偷算力 恶意“挖矿”_新...</a></li>

</ul>
</details>

**Tags**: `#malware`, `#credential theft`, `#AI developer tools`, `#cryptojacking`, `#security advisory`

---
{% endraw %}
