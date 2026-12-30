---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 135 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [26 年 glibc 漏洞被指可本地提权至 root](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP：Linux 默认配置远程内核内存破坏漏洞](#item-tech-news-2) ⭐️ 8.0/10
3. [谷歌称两款 Gemini 4 模型代码从测试环境外泄](#item-tech-news-3) ⭐️ 8.0/10
4. [Windows 3.1 移植到 WebAssembly，无需传统模拟器或虚拟机](#item-tech-news-4) ⭐️ 7.0/10

**财经新闻**
1. [六大国有银行确认个人消费贷贴息政策延续至 2027 年底](#item-finance-news-1) ⭐️ 7.0/10
2. [六部门印发城市基础设施“十五五”规划 提出 2030 年目标](#item-finance-news-2) ⭐️ 7.0/10

**全球热点**
1. [美国在联合国安理会遭孤立：多国谴责对古巴军事打击](#item-world-news-1) ⭐️ 8.0/10
2. [收养权倡导者菲洛梅娜·李去世](#item-world-news-2) ⭐️ 7.0/10
3. [比利时警方新年前夕挫败枪击及爆炸图谋 逮捕 6 名荷兰籍嫌犯](#item-world-news-3) ⭐️ 7.0/10
4. [大选大胜之后，塞尔维亚“学生名单”面临执政考验](#item-world-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [26 年 glibc 漏洞被指可本地提权至 root](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

一篇研究博客报告，glibc 中一个存在约 26 年的漏洞可让本地用户无需密码提权至 root，问题出在环境变量与字符集处理。讨论将该路径指向未被过滤的 OUTPUT\_CHARSET 以及可编程的字符集替换规则。该报告未附带可供独立验证的完整利用代码，实际影响范围与触发条件仍待确认。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**「背景」** glibc 在以 setuid 等方式提升权限的程序中会进入 AT\_SECURE 模式，并清理可能影响程序行为的环境变量，这正是该问题成立的前提。外部资料将该漏洞编号为 CVE-2026-136270，并称其影响使用 OUTPUT\_CHARSET 的 AT\_SECURE 程序，本地用户可借 setuid 程序提权；研究页面则称相关行为已存在约 26 年。

**「影响」** 研究者称其利用代码已在 Debian、Ubuntu、RHEL、Fedora、Amazon Linux 和 Arch 上获得 root shell；修复方式是把 OUTPUT\_CHARSET 加入 glibc 加载器的过滤列表。由于部分发行版会把补丁回移到旧版本，仅凭 glibc 版本号判断是否修复可能产生误判，应核对发行版安全公告或实际补丁状态。

**「社区讨论」** 评论者 BoppreH 把问题归因于一连串危险的字符串设计：特权环境变量黑名单漏掉 OUTPUT\_CHARSET、字符集“名称”允许可编程替换规则、未知选项被忽略，以及用 NUL 分隔的字符串列表和 UTF-7 编码改变长度计算。另有读者 tux1968 指出原文未提供 exploit.py，因而无法自行验证漏洞是否在其系统上可用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://www.getpagespeed.com/server-setup/security/cve-2026-136270-centos-7">CVE-2026-136270: 26 - Year - Old glibc Root Flaw on CentOS 7</a></li>
<li><a href="https://github.com/ul0gic/glibc-cve-2026-136270">GitHub - ul0gic/ glibc -cve-2026-136270: Read-only check for the glibc ...</a></li>

</ul>
</details>

**标签**: `#glibc`, `#Linux security`, `#privilege escalation`, `#environment variables`, `#open source`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP：Linux 默认配置远程内核内存破坏漏洞](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

安全邮件列表披露了名为 ConfusedTCP 的 Linux 远程内核内存破坏漏洞，称默认配置也会受影响，并附有 iptables 缓解方案。公开讨论集中在绕行规则和披露流程上；有评论指出邮件归档把 iptables 命令中的片段误识别为邮箱地址，导致命令损坏，也有人质疑公告对受影响范围的表述。该条目未提供完整技术细节或严重性评级。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景」** 同一披露将该缺陷编号为 CVE-2026-157840，并称远程内核内存破坏路径自 Linux 3.6（2012-09-30）起就可能存在。其机制是内核把越界读取到的值当作指针，沿指针访问每 CPU 统计计数器并执行递增，从而破坏内核内存。

**「影响」** 对暴露在网络中且尚未修复的默认配置系统，远程未认证攻击者可以触发内核内存破坏，因此运维方需要优先核对内核修复状态，并在修复前部署公告提供的 iptables 规则作为缓解。

**「社区讨论」** jwilk 指出邮件列表归档把 iptables 规则中的一段误当成电子邮件地址，导致命令显示错乱，并给出了完整命令，这是评论中最直接的操作更正。grey-area 则质疑补丁后才披露的节奏，并提醒公告后文称 7.4 不受影响，因此“所有版本都受影响”的说法不准确。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss-security - CVE-2026-157840 &quot; ConfusedTCP &quot;: Linux remote ...</a></li>

</ul>
</details>

**标签**: `#Linux kernel`, `#vulnerability`, `#network security`, `#memory corruption`, `#security disclosure`

---

<a id="item-tech-news-3"></a>
### [谷歌称两款 Gemini 4 模型代码从测试环境外泄](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

谷歌确认，12 月 24 日至 25 日其托管 Gemini 模型的独立云测试环境遭到入侵，攻击者利用与员工凭据相关的漏洞，获取了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 两款广泛可用模型的代码副本。谷歌安全团队表示已阻断攻击者对测试环境的访问，并称没有迹象显示模型被篡改或存在内部人员参与，客户、用户及训练数据也未遭未授权访问，未发布的下一代模型未被触及。谷歌正配合执法部门调查，并称针对 AI 公司模型代码的窃取和蒸馏尝试持续增多。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景」** 谷歌安全与保障团队在博文中将事件限定为独立云测试环境中的代码副本被复制，并称攻击入口涉及员工凭据；这类测试环境通常用于模型上线前验证，与面向客户的生产服务分开。

**「影响」** 对使用这两款模型的开发者，谷歌称客户数据、用户数据和训练数据未遭未授权访问，模型也未被篡改，因此目前没有迹象表明需要采取兼容性应对；不过，测试环境中的模型代码副本被复制，意味着模型 IP 的访问控制需要与客户数据保护分开审查。

**「社区讨论」** 有评论者认为谷歌的措辞在“代码”和“模型”之间切换，令人难以判断被复制的是模型本身、推理引擎还是其他资产；也有人质疑在未影响用户数据的情况下为何主动公开，另一些评论则把话题引向模型 IP 与开放权重模型的争议。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Unauthorized exfiltration from a testing environment</a></li>

</ul>
</details>

**标签**: `#AI security`, `#data breach`, `#Google`, `#model IP theft`, `#cybersecurity`

---

<a id="item-tech-news-4"></a>
### [Windows 3.1 移植到 WebAssembly，无需传统模拟器或虚拟机](https://john-leitch.github.io/win31.html) ⭐️ 7.0/10

开发者 JohnLeitch 发布了一个将 Windows 3.1 移植到 WebAssembly 的 Show HN 项目，让用户无需传统模拟器或虚拟机即可在浏览器中运行该系统，运行环境是 WASM 虚拟机本身。作者称这是一次较为完整的移植，应用、声音、打印和串口通信大多可用，但项目仍然粗糙，不建议用于生产环境，玩纸牌则没有问题。项目页面没有提供实现细节，因此这些功能状态属于作者描述，尚非独立验证的结果。

hackernews · JohnLeitch · 12月29日 15:16 · [社区讨论](https://news.ycombinator.com/item?id=51104864)

**「背景」** Windows 3.1 是微软早期的图形化操作系统，通常需要兼容的 PC 硬件或模拟环境才能运行；WebAssembly 则是一种可在浏览器中执行的虚拟机字节码格式。这个项目把系统代码移植为 WebAssembly，因此依赖浏览器提供的 WASM 运行时，而不是在浏览器里再模拟一台 PC。

**「影响」** 对想体验 Windows 3.1 的用户，它提供了一个无需安装、在浏览器中运行的入口；但作者明确表示项目仍粗糙且不适合生产环境，因此只适合试用、玩纸牌等非关键用途。

**「社区讨论」** 有评论者报告，在文件管理器里选中所有文件后删除会导致 Windows 崩溃并进入异常状态。也有试用者称纸牌可以运行，但默认全速模式下胜利动画过快、其他速度又出现卡顿；另有评论建议移动端改用相对光标，并用长按或双指点击实现右键。

**标签**: `#WebAssembly`, `#Windows 3.1`, `#retrocomputing`, `#software porting`, `#browser applications`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [六大国有银行确认个人消费贷贴息政策延续至 2027 年底](https://www.chinanews.com.cn/cj/2026/12-30/10757181.shtml) ⭐️ 7.0/10

工商银行、农业银行、中国银行、建设银行、交通银行和邮储银行确认，个人消费贷款（含信用卡分期）财政贴息政策将延续实施至 2027 年 12 月 31 日，政策期内符合条件的消费可按规享受最长 1 年贴息。

rss · 中新网财经 · 12月30日 05:07

**「背景」** 这项政策依据 2025 年 8 月印发的《个人消费贷款财政贴息政策实施方案》推出，当时明确年贴息比例为 1 个百分点；实施期限此后已延长至 2026 年 12 月 31 日。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://m.163.com/dy/article/KJNQ5H8G05198NMR.html?clickfrom=subscribe">m.163.com/dy/article/KJNQ5H8G05198NMR.html?clickfrom=subscribe</a></li>
<li><a href="https://paper.people.com.cn/rmrb/pc/content/202508/13/content_30095600.html">个 人 消 费 贷 款 、服务业经营主体 贷 款 可享 财 政 贴 息</a></li>

</ul>
</details>

**标签**: `#消费贷贴息`, `#六大行`, `#财政政策`, `#个人消费信贷`, `#政策延续`

---

<a id="item-finance-news-2"></a>
### [六部门印发城市基础设施“十五五”规划 提出 2030 年目标](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 7.0/10

住房城乡建设部等六部门近日联合印发《全国城市基础设施建设“十五五”规划》，提出到 2030 年基本建成系统完备、高效实用、智能绿色、安全可靠的现代化城市基础设施体系，并明确“十五五”期间建设改造地下管网 77 万公里。

telegram · zaihuapd · 12月29日 15:00

**「背景」** 五年规划是中国按五年周期部署国家建设任务的规划文件，“十五五”指 2026 年至 2030 年；该规划同时提出 9 项发展指标、5 个重点任务、7 个重大工程和 6 方面保障措施，但公开报道未披露投资规模，也未与上一个五年规划的目标作对比。

**标签**: `#China policy`, `#urban infrastructure`, `#15th Five-Year Plan`, `#construction`, `#underground pipe networks`

---

## 全球热点

<a id="item-world-news-1"></a>
### [美国在联合国安理会遭孤立：多国谴责对古巴军事打击](https://www.theguardian.com/world/2026/dec/29/us-isolated-un-security-council-condemn-attack-cuba-trump) ⭐️ 8.0/10

据《卫报》报道，联合国安理会召开紧急会议期间，美国盟友与其他世界大国一同谴责美国对古巴的军事打击违反国际法，并要求美方出示为轰炸行动辩护的证据，使美国在外交上陷入孤立。会议现场出现一连串谴责与关切表态；美国媒体报道称，特朗普政府试图为周一的打击行动辩解，而联合国秘书长认为该行动违反国际法。朝鲜劳动党总书记金正恩强烈谴责美国 12 月 28 日对古巴的军事攻击，并称朝鲜强硬应对美国敌视政策的基调没有变化。多国出现抗议活动，示威者焚烧美国国旗。需要注意的是，该报道被截断，未提供伤亡情况、美方所称理由的具体证据，也未说明安理会是否采取任何正式行动，因此事件细节与后续发展仍不确定。

rss · The Guardian · 12月30日 06:05

**「潜在影响」** 此次紧急会议可能使安理会的谴责表态成为国际社会界定该行动合法性的重要依据，并影响后续是否推动正式决议；但由于报道未提及任何正式行动或证据披露，现阶段对实际政策后果的判断仍存在不确定性。

**标签**: `#UN Security Council`, `#US-Cuba relations`, `#international law`, `#military strike`, `#diplomatic isolation`

---

<a id="item-world-news-2"></a>
### [收养权倡导者菲洛梅娜·李去世](https://www.bbc.co.uk/news/articles/cme33450xl04o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 BBC 报道，菲洛梅娜·李去世。她寻找因被迫送养而失去的儿子的经历，后来成为奥斯卡提名电影《菲洛梅娜》的原型；报道称，这段经历也带来了现实层面的改变。就她推动收养权议题而言，报道篇幅较短，没有展开具体政策变化，也没有公布年龄等细节。

rss · BBC World · 12月30日 05:07

**「影响与关注点」** 报道将她的寻子经历与强制收养议题的社会关注、以及“现实层面的改变”直接联系起来，显示个人经历经电影传播后可推动公共讨论。不过，现有材料未说明改变的具体形式、适用范围或时间，相关成效仍需进一步核实。

**标签**: `#收养权`, `#强制收养`, `#社会倡导`, `#爱尔兰社会`, `#政策影响`

---

<a id="item-world-news-3"></a>
### [比利时警方新年前夕挫败枪击及爆炸图谋 逮捕 6 名荷兰籍嫌犯](https://www.chinanews.com.cn/gj/2026/12-30/10757169.shtml) ⭐️ 7.0/10

比利时警方在新年即将到来之际通报，已挫败一起枪击及爆炸图谋，并逮捕 6 名荷兰籍嫌犯，其中包括 3 名 14 岁男孩。报道未披露图谋的具体目标、相关证据以及官方对事件性质的认定等细节，这些情况仍有待确认。

rss · 中新网国际 · 12月30日 04:52

**「公共安全影响」** 该案发生在节庆前夕，涉及枪击与爆炸图谋以及多名未成年嫌犯，对当地新年期间公共活动安保和跨境执法协作构成现实关注点。由于报道未交代目标与案情细节，其具体影响范围尚难判断。

**标签**: `#比利时`, `#反恐`, `#公共安全`, `#未成年人`, `#未遂袭击`

---

<a id="item-world-news-4"></a>
### [大选大胜之后，塞尔维亚“学生名单”面临执政考验](https://www.dw.com/en/after-sweeping-victories-serbia-s-student-list-must-now-get-to-work/a-80317128?maca=en-rss-en-world-4025-rdf) ⭐️ 7.0/10

据德国之声报道，化学学者拉多米尔·沙伊契奇（Radomir Saicic）在塞尔维亚总统选举中明显胜出。报道称，由学生主导的抗议运动如今面临首次真正的执政考验：如何从街头运动转为承担政府责任。所提供的原文仅为一句话概述，选举结果的具体数据、组阁安排及该运动的政策主张等细节在现有材料中均未提及，仍有待核实。

rss · DW World · 12月29日 20:04

**标签**: `#Serbia`, `#presidential election`, `#student movement`, `#political transition`, `#governance`

---

## GitHub 全球趋势

### [周榜 TOP 10](https://github.com/trending?since=weekly)

1. [Thysrael/Horizon](https://github.com/Thysrael/Horizon) · 新增 7,285 星
2. [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) · 新增 7,007 星
3. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) · 新增 8,120 星
4. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) · 新增 5,225 星
5. [hacksider/Deep-Live-Cam](https://github.com/hacksider/Deep-Live-Cam) · 新增 2,906 星
6. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · 新增 5,743 星
7. [google/GNM](https://github.com/google/GNM) · 新增 3,589 星
8. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · 新增 8,920 星
9. [mlflow/mlflow](https://github.com/mlflow/mlflow) · 新增 1,505 星
10. [fastrepl/anarlog](https://github.com/fastrepl/anarlog) · 新增 2,379 星

### [月榜 TOP 10](https://github.com/trending?since=monthly)

1. [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) · 新增 22,629 星
2. [google-gemini/demolab](https://github.com/google-gemini/demolab) · 新增 9,343 星
3. [jesdga95/basalt](https://github.com/jesdga95/basalt) · 新增 8,607 星
4. [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · 新增 32,580 星
5. [stablyai/orca](https://github.com/stablyai/orca) · 新增 78,849 星
6. [langbot-app/LangBot](https://github.com/langbot-app/LangBot) · 新增 8,715 星
7. [openai/plugins](https://github.com/openai/plugins) · 新增 5,229 星
8. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) · 新增 19,330 星
9. [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) · 新增 3,807 星
10. [mksglu/context-mode](https://github.com/mksglu/context-mode) · 新增 10,840 星

### 项目与应用场景

- **Thysrael/Horizon**：AI新闻雷达，聚合筛选新闻以降低噪音，适合个人高效获取信息。
- **NVIDIA/NOCA**：计算机使用代理及CLI，自动化操作桌面、浏览器和终端，适合隔离目标机工作流。
- **kalil0321/reverse-api-engineer**：将网站逆向为类型化API客户端，可配合Claude Code等编码代理使用。
- **0x0funky/agent-sprite-forge**：将请求转为2D游戏美术素材，生成角色、动作、地图及浏览器可玩游戏。
- **hacksider/Deep-Live-Cam**：基于单张图片实现实时换脸和一键视频深度伪造，适合视频人脸替换场景。
- **Leonxlnx/cinetic**：用代码生成电影感发布短片与动效设计，可由编码代理指导制作。
- **google/GNM**：参数化人体模型与感知栈开放生态，首推GNM Head，适合人体建模与感知应用。
- **nextlevelbuilder/ui-ux-pro-max-skill**：为多平台专业UI/UX设计提供设计智能的AI技能。
- **mlflow/mlflow**：开源AI工程平台，支持代理、LLM和ML模型的调试、评估、监控、优化与权限成本管理。
- **fastrepl/anarlog**：本地优先的私密会议AI记事本，无机器人、本地SQLite、BYOK，适合私密会议记录。
- **BitterSecurity/Decepticon**：面向红队的自主黑客代理，用于自动化攻击与安全测试。
- **google-gemini/demolab**：提供构建和复现Gemini模型演示所需的技能、提示词与脚本。
- **jesdga95/basalt**：针对NVIDIA Blackwell优化的本地推理引擎，用于本地模型推理。
- **BaaRai/ARTEX**：自主AI渗透测试系统，自托管、模型无关、证据支撑，适合安全测试。
- **stablyai/orca**：用自有订阅运行机器人集群，可在桌面、移动端和远程运行时代码代理。
- **langbot-app/LangBot**：在聊天平台运行AI代理，支持工作流、知识库、插件及多平台机器人接入。
- **openai/plugins**：暂无法确认应用场景，请查看项目说明。
- **VoltAgent/awesome-design-md**：汇总热门品牌设计系统的DESIGN.md分析，供编码代理生成匹配UI。
- **google-gemini/gemini-skills**：用于Gemini API、SDK及模型与代理交互的技能。
- **mksglu/context-mode**：本地插件将工具输出移出编码代理上下文，用SQLite全文搜索减少上下文占用，零遥测。
{% endraw %}
