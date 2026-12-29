---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 128 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [OpenSSH 10.7 发布：大量安全修复与后量子密码初步回应](#item-tech-news-1) ⭐️ 8.0/10
2. [Claude Desktop 加密设备检查模块曝光，Anthropic 称测试已关闭](#item-tech-news-2) ⭐️ 8.0/10
3. [Ansible Galaxy 官方仓库遭入侵，需核验 Collection](#item-tech-news-3) ⭐️ 8.0/10
4. [Linux man-pages 据报因资金不足停止维护](#item-tech-news-4) ⭐️ 8.0/10

**财经新闻**
1. [中国股市遭遇科技股抛售，沪深 300 势将创疫情以来最大年度跌幅](#item-finance-news-1) ⭐️ 7.0/10
2. [特朗普称不会签署 AI 芯片出口限制法案](#item-finance-news-2) ⭐️ 7.0/10

**全球热点**
1. [美国为何袭击古巴？目前已知的情况](#item-world-news-1) ⭐️ 9.0/10
2. [普京：俄导弹因技术故障侵入芬兰领空](#item-world-news-2) ⭐️ 8.0/10
3. [哈西娜归国计划受挫，考验印度对孟加拉国的政治押注](#item-world-news-3) ⭐️ 7.0/10
4. [澳大利亚维州与南澳面临灾难性丛林火灾危险，墨尔本预计达 41 摄氏度](#item-world-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 发布：大量安全修复与后量子密码初步回应](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已发布，包含项目称为“空前数量”的缺陷修复，其中部分具有安全影响；发布说明称，10.6 到 10.7 约 2.5 个月内提交的变更比 2025 年全年还多。该版本同时是 OpenSSH 对经典密码学不确定性（尤其是有限域密码和 256 位素数域椭圆曲线密码）的初步回应，目标是尽快推动向后量子密码迁移。新版还开始移除传输层压缩，评论者认为这既是架构清理，也涉及后来显现的密码学风险。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** 后量子密码指目前被认为、但尚未被证明能够抵御量子计算机密码分析攻击的密码算法；OpenSSH 此番回应的正是对经典有限域和椭圆曲线密码长期安全性的不确定性。

**「影响」** OpenSSH 自 9.0（2022 年发布）起已默认支持后量子密钥协商，以防范“先存储、后解密”攻击；因此 10.7 引入新的后量子签名默认项并收紧兼容性规则后，仍混用旧版客户端和服务器的部署需要在升级前验证算法协商是否成功。

**「社区讨论」** 有评论者欢迎在传输层移除压缩，认为这符合关注点分离原则，并指出压缩后来被发现带有严重的密码学影响。另有评论者询问转向 ECDSA 后的随机数重用与熵源运维问题（例如虚拟机是否应使用 virtio-rng），以及是否存在只保留现代密码和认证能力、适合小规模部署的最小化 OpenSSH 方案。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Post-quantum_cryptography">Post - quantum cryptography - Wikipedia</a></li>
<li><a href="https://www.openssh.org/pq.html">OpenSSH: Post-Quantum Cryptography</a></li>
<li><a href="https://news.lavx.hu/article/openssh-10-7-ships-unprecedented-bug-fixes-and-post-quantum-defaults">OpenSSH 10.7 ships unprecedented bug fixes and post-quantum ...</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#cryptography`, `#post-quantum cryptography`, `#security`, `#open source`

---

<a id="item-tech-news-2"></a>
### [Claude Desktop 加密设备检查模块曝光，Anthropic 称测试已关闭](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 8.0/10

Anthropic 承认曾在部分 Claude Desktop 账号上测试名为 Umber Finch 的设备检查模块，目的是识别账号农场和转售 Claude 访问权限者，并称该测试已经关闭、未读取聊天内容。按线程中的逆向分析，该模块以约 255 KB 的加密文件 resources/umber-finch.bin 随应用分发，本地没有解密密钥；只有服务端启用后，才通过 /device\_check\_token 下发密钥，采集结果也加密回传。Windows 离线测试中，该模块执行 153 次系统查询并生成 136 个字段的报告，涉及设备唯一标识、硬件、代理与监听端口、键鼠操作、安全启动、TPM 和虚拟机特征等。尽管标题使用“木马”说法，现有来源确认的是这一可远程启用的检查机制，并未独立证明其具有恶意目的。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 此前，第三方项目 LiteLoaderCC 的报告称，Claude Desktop 将 Umber Finch 作为加密文件打包，只有在用户登录后由 Anthropic 服务器下发密钥和检查清单，因此无法仅从安装包审查内部逻辑。相关报道指出，解密密钥只在检查启动时到达，核心程序因此不能从应用本身读取。

**「影响」** 对需要审计 Claude Desktop 的 Windows 用户和组织来说，关键问题不是单个文件是否存在，而是检查是否被服务端开启：密钥和指令由服务端下发，本地查看安装包不足以判断模块行为，需要结合网络流量和厂商说明。既然 Anthropic 表示当前已关闭测试，受影响的直接范围是部分账号上的检查停止；若未来重新启用，用户应关注厂商是否明确披露采集范围。

**「社区讨论」** 评论区最集中的技术质疑是可审查性：tekacs 指出加密二进制、服务端下发密钥以及加密回传报告意味着即使抓包也无法看到内容，并批评这种发布方式；AlexErrant 和 nperez 则把问题上升为对厂商动机和信任的担忧。另有评论认为 Claude Code 等接入第三方推理服务的代理工具因拥有完整 shell 而具有远程控制风险，faangguyindia 则称 Bun 的 AOT 编译让逆向检查略有困难。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://shiftdelete.net/en/claude-desktop-umber-finch-device-check-removed">Claude Desktop update removes hidden &#x27; umber - finch &#x27; device check</a></li>
<li><a href="https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic">Anthropic removes a hidden Claude check that scanned some...</a></li>
<li><a href="https://www.indiatoday.in/technology/news/story/anthropic-caught-secretly-checking-130-pc-details-on-claude-desktop-and-now-turns-it-off-3069816-2026-12-28">Anthropic caught secretly checking 130 PC details on Claude Desktop ...</a></li>
<li><a href="https://www.androidauthority.com/claude-desktop-hidden-device-scanner-removed-3750308/">Anthropic removes hidden device scanner from Claude</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse">Anthropic disables hidden Claude Desktop ... | Tom&#x27;s Hardware</a></li>

</ul>
</details>

**标签**: `#AI security`, `#privacy`, `#Claude Desktop`, `#encrypted binaries`, `#trust and safety`

---

<a id="item-tech-news-3"></a>
### [Ansible Galaxy 官方仓库遭入侵，需核验 Collection](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

据 Lava 的报告，Ansible 官方 Galaxy 仓库遭入侵，12 月 7 日以来直接获取、经由镜像或缓存获取的 collection 存在供应链安全风险。报告称攻击者可能通过受信任 collection 的恶意更新实施攻击，受影响组织应核验所安装内容的完整性；目前这是 Lava 的调查结论，完整影响范围尚待确认。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Lava 表示，攻击者利用 Ansible 官方仓库的一个零日漏洞，于 12 月 7 日实施入侵，并在 12 月 26 日被发现；该漏洞可让攻击者通过受信任 collection 的恶意更新发起供应链攻击。StepSecurity 称其恢复了攻击者的上传内容，发现这些上传针对 Galaxy 凭据和用户的 GitHub OAuth token，并核验了该时间窗口内发布的 1,026 个 collection 版本。

**「影响」** 对已从 Galaxy 或其镜像获取 collection 的组织，具体后果是 Galaxy 凭据和 GitHub OAuth token 可能已暴露，应据此检查并轮换相关凭据。Ansible 的 collection 校验功能可比对已安装内容与服务器内容，但前提是该 collection 位于已配置的 collection 路径，且对应的 galaxy server 可访问。

**「社区讨论」** 有评论者分享了在 Ansible 论坛发布的排查方法，用于列出已安装的 collection 和 role、版本、路径、来源与日期；另一名评论者表示，计划在新年周末把自托管服务改由 VPN 访问，以将暴露面降到最低。还有评论者认为包管理仓库当前风险最高，但这些讨论主要是个人经验和建议，并未形成统一处置结论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible’s Official Registry | LAVA</a></li>
<li><a href="https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure">Ansible Galaxy Compromise: What We Verified Across 1,026 ...</a></li>
<li><a href="https://hol.org/blog/ansible-galaxy-compromise">Ansible Galaxy compromise on 7 December 2026, collections to ...</a></li>
<li><a href="https://docs.ansible.com/projects/ansible/latest/collections_guide/collections_verifying.html">Verifying collections — Ansible Community Documentation</a></li>

</ul>
</details>

**标签**: `#supply-chain-security`, `#ansible-galaxy`, `#open-source-security`, `#package-registry`, `#security-incident`

---

<a id="item-tech-news-4"></a>
### [Linux man-pages 据报因资金不足停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 8.0/10

Linux man-pages 项目据报因资金不足已停止维护，现有手册页不会再有专人跟进更新。该项目为系统调用、C 库函数及文件格式等提供手册页，开发者、发行版和文档维护者将直接受到影响。若无人接手，新增或变更接口的说明会逐渐与内核和用户空间实现脱节，读者只能转向源码或上游项目文档核对。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** 这不是该项目第一次因资金问题中断：维护者 Alejandro Colomar 曾因缺乏支持宣布暂停维护，LWN 随后报道称已获得至少覆盖一年的资金，另有报道提到项目赞助进入第二年。如今项目据报再次停止维护，表明此前的赞助安排未能解决长期可持续性问题。

**「影响」** 若停摆属实，开发者在核对系统调用和 C 库行为时不应再假设 man-pages 会随内核与用户空间实现同步更新，而需要交叉查阅内核源码和上游项目文档。有能力的组织若要保留这套文档，需为其提供维护人力或资金。

**「社区讨论」** 评论区对 AI 能否填补文档维护缺口意见不一：有评论称文档工程岗位已因 AI 大量裁减，也有实践者报告用 Claude 生成文档后仍需大量人工指导，内容混杂且不贴合读者需求。另有评论怀念 Michael Kerrisk 在 2004 至 2021 年间的维护，认为继任者交接是“巨大损失”。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lwn.net/Articles/997193/">Funding restored for man - page maintenance [LWN.net]</a></li>
<li><a href="https://www.ioupdate.com/2026/02/02/celebrating-the-second-year-of-linux-man-pages-maintenance-sponsorship/">Revitalizing Linux Documentation: Man - Pages Project Update</a></li>

</ul>
</details>

**标签**: `#open-source`, `#Linux`, `#documentation`, `#maintenance`, `#funding`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [中国股市遭遇科技股抛售，沪深 300 势将创疫情以来最大年度跌幅](https://www.ft.com/content/170875c3-557b-4b06-a8a9-0150c325d6c0?syn-25a6b1a6=1) ⭐️ 7.0/10

中国股市正经历由科技股主导的抛售，沪深 300 指数势将创下自新冠疫情以来最大的年度跌幅。

rss · Financial Times · 12月29日 01:00

**「背景」** 2026 年 9 月，科技股抛售一度将中国内地股市推至 13 个月低点，当时市场担忧全球资本成本高企和油价飙升会抑制风险偏好。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.scmp.com/business/china-business/article/3369040/mainland-chinese-stocks-hit-13-month-low-tech-sell-hong-kong-market-holds">Mainland Chinese stocks hit 13-month low on tech sell - off as Hong...</a></li>

</ul>
</details>

**标签**: `#China equities`, `#tech sell-off`, `#CSI 300`, `#market disruption`, `#2026`

---

<a id="item-finance-news-2"></a>
### [特朗普称不会签署 AI 芯片出口限制法案](https://www.bbc.co.uk/news/articles/cr4ggw79p2qvo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

美国总统特朗普表示，他不会签署对人工智能芯片出口施加严格限制的法案，理由是该法案会损害美中关系，但他会允许这项法案在不经他签署的情况下继续推进。

rss · BBC Business · 12月28日 08:29

**「背景」** 按照美国立法程序，总统收到法案后 10 天内既不签署也不否决，法案会自动成为法律；特朗普曾在 12 月 24 日表示会签署这项收紧半导体出口管制的立法。

**「影响」** 中国外交部发言人毛宁表示，中方敦促美方停止将贸易和科技问题政治化、武器化，并停止立法进程，否则中方将采取坚决反制措施，因此美国 AI 芯片企业对华出口可能受到限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html">Trump to let export-control bill become law without his signature</a></li>
<li><a href="https://www.nytimes.com/2026/12/24/us/politics/trump-ai-chips-exports-bill.html">Trump Says He Will Sign AI Chip Exports Control Bill Despite His...</a></li>
<li><a href="https://www.globaltimes.cn/page/202612/1377042.shtml">US president reverses stance on chip export control ... - Global Times</a></li>

</ul>
</details>

**标签**: `#AI chips`, `#export controls`, `#US-China relations`, `#semiconductor policy`, `#Trump administration`

---

## 全球热点

<a id="item-world-news-1"></a>
### [美国为何袭击古巴？目前已知的情况](https://www.bbc.co.uk/news/articles/ckz66p2x3lzeo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 9.0/10

美国总统特朗普表示，美国已于周一凌晨对古巴哈瓦那的一处海军设施实施“精准打击”，他称目标是古巴“重要的”进攻性无人机与导弹项目，并警告“可能走到底”，拒绝排除进一步行动。 BBC 报道称，两名目击者描述了在哈瓦那听到无人机声和爆炸；报道提到特朗普在行动前曾连续数日放出军事行动的风声。欧盟 12 月 28 日呼吁迅速缓和局势、避免军事升级；法国总统马克龙对此表示谴责，特朗普则回应称法国应专注自身事务，而不是古巴。伤亡人数、打击规模以及官方对设施损毁情况的具体确认，目前所给材料均未提供，相关细节仍不确定。

rss · BBC World · 12月28日 20:28

**「可能影响」** 这一行动的直接外交后果已经显现：欧盟在打击后即呼吁防止军事升级，法国总统马克龙公开谴责，而特朗普以“不应插手美国事务”回击，显示美方此次单边军事行动可能在盟友之间引发摩擦。在美国国内，迈阿密的“小哈瓦那”有数百名古巴裔民众上街庆祝此次打击，反映出部分流亡群体长期主张对古巴共产党政府采取更强硬手段。此外，特朗普拒绝排除后续行动并称“可能走到底”，使外界关注局势是否会进一步升级；但其中涉及政权更迭的意图属于对特朗普表态的解读，并非已被证实的政策决定。

**标签**: `#US-Cuba relations`, `#military strike`, `#Havana`, `#Trump administration`, `#international security`

---

<a id="item-world-news-2"></a>
### [普京：俄导弹因技术故障侵入芬兰领空](https://www.chinanews.com.cn/gj/2026/12-29/10756341.shtml) ⭐️ 8.0/10

俄罗斯总统普京 12 月 28 日对俄媒表示，他当日与芬兰总统斯图布通电话，讨论本月 23 日一枚俄罗斯导弹侵入芬兰领空并落入芬境内一事。普京将事件归因于技术故障；上述说法出自俄方单方表态，报道未提供芬方确认、导弹型号、坠落地点及损失等信息，事件细节仍待核实。

rss · 中新网国际 · 12月28日 22:33

**「影响」** 由于事发地为北约成员国芬兰领空，并涉及俄方元首表态，该事件可能成为俄芬及俄罗斯与北约之间安全沟通的议题；但报道内容简短，缺乏芬方回应与事件细节，其后续是否影响双边关系或北约表态尚不确定。

**标签**: `#俄芬关系`, `#领空侵犯`, `#导弹事件`, `#元首通话`, `#地区安全`

---

<a id="item-world-news-3"></a>
### [哈西娜归国计划受挫，考验印度对孟加拉国的政治押注](https://www.bbc.co.uk/news/articles/c68jj8vmkvpko?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

BBC 报道称，哈西娜未实现的归国计划凸显印度押注人民联盟所承担的政治风险，并使印度与达卡的关系承压。报道将此事置于印孟双边关系和孟加拉国政治变局之中，但所给材料未提供归国计划受挫的具体经过或各方表态。

rss · BBC World · 12月29日 00:02

**「潜在影响」** 印度对孟加拉国政局的政治押注可能因此面临更大不确定性，并波及印孟双边关系。该判断来自报道分析，材料未提供具体政策或事件层面的后果。

**标签**: `#孟加拉国`, `#印度`, `#双边关系`, `#哈西娜`, `#政治风险`

---

<a id="item-world-news-4"></a>
### [澳大利亚维州与南澳面临灾难性丛林火灾危险，墨尔本预计达 41 摄氏度](https://www.theguardian.com/environment/2026/dec/29/fire-victoria-south-australia-catastrophic-danger-hot-windy-conditions) ⭐️ 7.0/10

澳大利亚维多利亚州与南澳大利亚州正为周二的灾难性丛林火灾危险做准备。气象部门表示，高温、大风、干燥空气和高燃料载量共同推高了火险等级；灾难性等级预计出现在两州交界地带，包括南澳的 Riverland、Murraylands 及东南部，以及维州的 Mallee、Wimmera 和西南部；墨尔本预计最高气温达 41 摄氏度。两州已实施全面禁火，并部署消防飞机、关闭国家公园和取消相关交通服务。

rss · The Guardian · 12月29日 00:40

**「公共安全与出行影响」** 在上述火险预警地区，国家公园关闭和交通服务取消将直接限制公众出行与户外活动，消防飞机提前部署则显示应急力量正为极端火险条件做准备。

**标签**: `#澳大利亚丛林火灾`, `#灾难性火险预警`, `#极端高温天气`, `#公共安全与应急响应`, `#维多利亚州与南澳大利亚州`

---

## GitHub 全球趋势

### [周榜 TOP 10](https://github.com/trending?since=weekly)

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 6,163 星
2. [google/GNM](https://github.com/google/GNM) · 新增 5,340 星
3. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) · 新增 7,825 星
4. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · 新增 6,968 星
5. [deepseek-ai/3FS](https://github.com/deepseek-ai/3FS) · 新增 1,672 星
6. [openhackai/OpenHack](https://github.com/openhackai/OpenHack) · 新增 2,828 星
7. [fastrepl/anarlog](https://github.com/fastrepl/anarlog) · 新增 2,923 星
8. [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) · 新增 3,228 星
9. [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) · 新增 2,978 星
10. [mlflow/mlflow](https://github.com/mlflow/mlflow) · 新增 1,426 星

### [月榜 TOP 10](https://github.com/trending?since=monthly)

1. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 新增 20,027 星
2. [jesdga95/basalt](https://github.com/jesdga95/basalt) · 新增 8,430 星
3. [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · 新增 32,080 星
4. [langbot-app/LangBot](https://github.com/langbot-app/LangBot) · 新增 8,515 星
5. [stablyai/orca](https://github.com/stablyai/orca) · 新增 76,969 星
6. [openai/plugins](https://github.com/openai/plugins) · 新增 5,116 星
7. [p-e-w/heretic](https://github.com/p-e-w/heretic) · 新增 6,892 星
8. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) · 新增 18,612 星
9. [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) · 新增 3,743 星
10. [mksglu/context-mode](https://github.com/mksglu/context-mode) · 新增 10,685 星

### 项目与应用场景

- **Thysrael/Horizon**：用AI构建个人新闻雷达，过滤噪音、聚焦有效信息，适合日常资讯筛选与跟踪。
- **google/GNM**：开源参数化人体模型与感知栈，从GNM头部起步，用于人体建模与感知研究。
- **kalil0321/reverse-api-engineer**：将任意网站逆向为带类型的API客户端，支持多种编码代理，用于接口复用与集成。
- **Leonxlnx/cinetic**：由编码代理指导，用代码生成电影级发布影片与动态设计，适合产品宣传片制作。
- **deepseek-ai/3FS**：面向AI训练与推理的高性能分布式文件系统，用于大规模数据存储与高吞吐访问。
- **openhackai/OpenHack**：开源渗透测试框架，用于安全测试与漏洞评估。
- **fastrepl/anarlog**：本地优先的AI会议笔记工具，无需机器人，数据存本地SQLite，适合私密会议记录。
- **HKUDS/Vibe-Trading**：个人交易代理，用于辅助交易决策与市场分析。
- **hacksider/Deep-Live-Cam**：仅需单张图片即可实时换脸和一键视频深度伪造，用于人脸特效与娱乐演示。
- **mlflow/mlflow**：开源AI工程平台，支持调试、评估、监控和优化AI应用，管理模型与数据访问。
- **BitterSecurity/Decepticon**：面向红队的自主黑客代理，用于自动化渗透测试与攻击模拟。
- **jesdga95/basalt**：针对NVIDIA Blackwell优化的本地推理引擎，用于本地模型推理加速。
- **BaaRai/ARTEX**：可自托管、模型无关的AI自主渗透测试系统，提供有证据支撑的发现，用于安全评估。
- **langbot-app/LangBot**：让AI在聊天中干活的代理平台，支持多聊天平台与多种模型，用于构建对话机器人与工作流。
- **stablyai/orca**：用自有订阅运行多机器人集群，支持多种编码代理，覆盖桌面、移动和远程运行时。
- **openai/plugins**：暂无法确认应用场景，请查看项目说明。
- **p-e-w/heretic**：免训练的语言模型修改工具，可去除审查、抑制低质内容与谄媚，用于模型行为调整。
- **VoltAgent/awesome-design-md**：汇集知名品牌设计系统的DESIGN.md分析，供编码代理生成匹配UI，用于统一界面设计。
- **google-gemini/gemini-skills**：面向Gemini API、SDK及模型与代理交互的技能集合，用于辅助开发与集成。
- **mksglu/context-mode**：本地插件将工具输出移出编码代理上下文窗口，用沙箱与SQLite全文搜索，支持多种代理。
{% endraw %}
