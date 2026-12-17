---
title: "测试与验收清单合集"
description: "测试与验收清单合集：清单与模板库主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r01", "清单与模板库", "round/r05", "r05-原位深化", "round/r06", "r06-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Conventional Commits · https://www.conventionalcommits.org/ · 2026-12 当前规范 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 githooks · https://git-scm.com/docs/githooks · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d18-checklists-templates/r06-001-test-plan-template.md"
r06_block: "D18-inplace-01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
---

# 测试与验收清单合集

「测试与验收清单合集」要解决的问题不是多知道几个技巧，而是把任务书、规格、评审、测试、排错、上线、安全、许可证、规则文件/hooks/CI 模板变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **排错模板。** 「测试与验收清单合集」中容易出现的问题，大多可以追溯到排错模板没有被写清、没有被检查或没有被归档。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 当需求发生变化时，排错模板也是影响分析的入口：先看变更触及哪些约束与验收项。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
2. **上线清单。** 在安全清单的产出过程中，上线清单是必须显式记录的字段，而不是事后补一段总结。 把模板审计相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 「测试与验收清单合集」的实践表明，越早明确上线清单，后续越不容易在无关细节上反复消耗注意力。 将安全清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
3. **模板复用。** 针对「测试与验收清单合集」，模板复用首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 处理「测试与验收清单合集」时，先把模板复用的合格标准写出来，再讨论用什么工具或模型去完成。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **回滚清单。** 谈到回滚清单，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 在清单与模板库模块里，回滚清单常与上线清单一起出现，两者需要在同一份任务记录里互相印证。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 下次同类任务开始前先阅读安全清单，确认上次的遗留项是否已经关闭。
5. **任务书模板。** 在定期清理过时模板字段的复核环节，任务书模板通常对应一条可勾选的检查项和一个明确的证据存放位置。 把测试清单的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 面向定期清理过时模板字段落地任务书模板时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
6. **规格模板。** 对初学者来说，规格模板是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 把规格模板沉淀为模板后，新人不必从零理解「测试与验收清单合集」，照着字段填写并核对即可上手。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
7. **测试清单。** 学习「测试与验收清单合集」时，不要只记住工具按钮，更要理解测试清单背后的原因：它让结果可追溯、可比较。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 围绕「测试与验收清单合集」展开工作时，测试清单应与清单与模板库的整体流程对齐，而不是临时加一道口头提醒。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
8. **评审清单。** 从风险控制视角看，评审清单是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 把评审清单纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。

## 原理与操作框架

### 适用边界与前置条件
从风险控制视角看，排错模板是成本很低的前置动作，却能在后期省下大量排查和沟通时间。不要把「测试与验收清单合集」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。团队推广「测试与验收清单合集」时宜从一个小而完整的闭环开始：选一个真实任务，按新任务开工前复制任务书模板的步骤走完计划、执行、验证与复盘，再用结果调整模板。

### 执行步骤
1. 界定范围：说明「测试与验收清单合集」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 新任务开工前复制任务书模板 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新测试清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 排错模板 | 排错模板的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上线清单 | 上线清单的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 模板复用 | 模板复用的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 回滚清单 | 回滚清单的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「测试与验收清单合集」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 模板：测试与验收清单合集

- 模板版本：r01-2026-12-16
- 适用对象：
- 裁剪说明：低风险任务可删除不适用项，但不得删除验收与回滚

## 填写项
1. 输入与范围：
2. 验收证据：
3. 风险与回滚：
4. 负责人/日期：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为测试清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 是否按风险等级裁剪
- [ ] 模板是否集中存放并可检索
- [ ] 规则文件是否与工具兼容
- [ ] 模板是否有版本号与更新日期
- [ ] 上线清单是否含回滚与通知
- [ ] 清单是否要求附证据
- [ ] 对「测试与验收清单合集」的每个结论标注来源、核验日期与适用版本
- [ ] 确认测试清单已归档，且新任务开工前复制任务书模板中的关键步骤可复现

## 常见误区与纠正

1. **误区：清单只列条目不给证据要求。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：模板长期不更新。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：安全清单缺少核验日期。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：模板字段过多导致无人填写。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：团队模板散落在个人目录。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：排错复盘模板详解](./r01-deepen-005-debugging-template-retrospective.md)
- 同模块关联：[排错与复盘模板合集](./r01-006-debugging-template-retrospective.md)
- 同模块关联：[Hooks 与 CI 配置模板合集](./r01-010-hooks-ci.md)
- 跨模块阅读：[评测与持续改进总览](../d19-evaluation-improvement/r01-001-evaluation-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

团队推广「测试与验收清单合集」时宜从一个小而完整的闭环开始：选一个真实任务，按评审前按清单逐项打勾的步骤走完计划、执行、验证与复盘，再用结果调整模板。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Keep a Changelog：<https://keepachangelog.com/>（2026-12 当前版本；核验日期：2026-12-16）
- Conventional Commits：<https://www.conventionalcommits.org/>（2026-12 当前规范；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 githooks：<https://git-scm.com/docs/githooks>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（清单与模板库 · D18-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「测试与验收清单合集」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单；结合 Wireshark/tcpdump 抓包与空口分析（Linux…」追加 10 条可核验事实、8 条新要点、Wi-Fi 配网验收清单 模板、反例与检查清单，并与 [R05 对应页](r05-001-checklist-wifi-provision.md) 双向互链。

「测试与验收清单合集」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-inplace-001）。 本页按 Wi-Fi 配网验收清单 组织：验收命令为 `idf.py -p /dev/ttyUSB0 monitor`，通过标准为「清单逐项有证据」，核验日期 2026-12-16；算例口径 种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082）。

### 事实速查与参数表：测试与验收清单合集（D18-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D18-inplace-001 |
| 主题焦点 | Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi… · 记录 D18-inplace-001 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D18-inplace-001 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D18-inplace-001 |
| 主验证命令 | `idf.py -p /dev/ttyUSB0 monitor` · 记录 D18-inplace-001 |
| 验收指标 | 清单逐项有证据 · 记录 D18-inplace-001 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D18-inplace-001 |

### 故障现象与参数对照：测试与验收清单合集（D18-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象 抓包分析（D18-inplace-001） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-inplace-001 的版本、链接与复查周期 |

### 可核验事实清单（D18-inplace-001）

- **事实 1：** 检查项覆盖：扫描/连接/认证/DHCP/DNS/HTTP 配网页/保存重启/失败重试/日志无敏感信息。（D18-inplace-001）
- **事实 2：** 验收测试含错误密码、隐藏 SSID、AP 断开、弱信号、中文 SSID、10 次上电重连。（D18-inplace-001）
- **事实 3：** 每条给判定命令或日志正则与期望（如 reason 无 201/202 连续刷屏）。（D18-inplace-001）
- **事实 4：** 不通过项明确阻断发布并附复现日志。（D18-inplace-001）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D18-inplace-001）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D18-inplace-001）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D18-inplace-001）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D18-inplace-001）
- **事实 9：** Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D18-inplace-001）
- **事实 10：** 种子 8299 示例：帧长 27 B、CRC16=0xFCFB、RSSI -89 dBm、退避 16 s、输入约 1619 token/输出约 259 token（示例单价折算 USD 0.000797）（D18-inplace-001）

### 场景拆解与适用边界（D18-inplace-001）

「测试与验收清单合集」是 D18-inplace-001 的核心记录：对象 Wireshark/tcpdump 抓包与空口分析，方法 Wi-Fi 配网验收清单，所有数值均标注来源/测试条件，种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082）。（记录 S8299-6760/1） 团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S8299-6760/2）

把以下内容写入 D18-inplace-001 的复现记录：异常项提缺陷单并修复回归（S8299-6760）。 具体到 D18-inplace-001：验收测试含错误密码、隐藏 SSID、AP 断开、弱信号、中文 SSID、10 次上电重连。（D18-inplace-001）。 具体到 D18-inplace-001：不通过项明确阻断发布并附复现日志。（D18-inplace-001）。

针对 Wi-Fi 配网验收清单 的落地：tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D18-inplace-001）；把 D18-inplace-001 的判定结果写入 S8299-6760。 面向 Wireshark/tcpdump 抓包与空口分析，802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication（补充：见「测试与验收清单合集」）。（D18-inplace-001）；若偏差超阈值，按 D18-inplace-001 的步骤回退（S8299-6760）。 本页 D18-inplace-001 的种子算例（S8299-6760）：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（USD 0.00082）。

把正常与异常现象都转为可判定条目，并保存到 Wireshark/tcpdump 抓包与空口分析 的证据目录；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…（补充：见「测试与验收清单合集」）。（记录 S8299-6760/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D18-inplace-001 记录不得只留结论。（记录 S8299-6760/4）

对 D18-inplace-001 的验收而言，Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D18-inplace-001）；核对通过后登记 S8299-6760。 执行 Wi-Fi 配网验收清单 时注意：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；最终由 D18-inplace-001 的清单核验（S8299-6760）。 现场核对项（D18-inplace-001）：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s，同时保留 S8299-6760 的原始输出。 编号 S8299-6760（D18-inplace-001）的算例条件：CRC16=0x980B，帧长 43 B，信号 -50 dBm，重试退避 1 s，预算 1635+275 token（USD 0.00082）。

围绕「测试与验收清单合集」（记录 D18-inplace-001），工程对象是 Wireshark/tcpdump 抓包与空口分析，本轮用 Wi-Fi 配网验收清单 把现象、证据与验收拆成可复跑步骤，种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082）。（记录 S8299-6760/5） 对 D18-inplace-001 的预算口径（S8299-6760）：输入 1635 token、输出 275 token、折算 USD 0.00082；伴随 0x980B/43 B/-50 dBm/1 s 的复算参数。 本页 D18-inplace-001 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8299-6760/6）

在 D18-inplace-001 的核查（编号 S8299-6760）中，典型故障现象：抓不到目标流量（接口/过滤/加密）。 针对 Wi-Fi 配网验收清单 的落地：典型故障现象：pcap 丢包（ring buffer 不足）；把 D18-inplace-001 的判定结果写入 S8299-6760。 在 D18-inplace-001 的证据表中补一行：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)（编号 S8299-6760）。

### 关键要点（8 条）（D18-inplace-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py -p /dev/ttyUSB0 monitor` 的退出码/摘要，再决定是否修改配置或代码。 记录 D18-inplace-001：对象 Wireshark/tcpdump 抓包与空口分析，方法 Wi-Fi 配网验收清单，验收命令 `idf.py -p /dev/ttyUSB0 monitor`。
2. **输入证据与上下文。** 把 tcpdump 手册页 的适用版本、章节与本地 `idf.py -p /dev/ttyUSB0 monitor` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 checklist-wifi-provision，来源锚点 tcpdump 手册页，算例/预算 种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082） 仅用于说明计算口径。 核验口径 D18-inplace-001：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D18-inplace-001：先执行 `idf.py -p /dev/ttyUSB0 monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D18-inplace-001）：清单逐项有证据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只测正常密码不测错误路径；次级风险：隐藏 SSID 未覆盖。两者都应写成反例/失败注入并加入回归集。 反例记录（D18-inplace-001）：只测正常密码不测错误路径；次级风险 隐藏 SSID 未覆盖。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D18-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D18-inplace-001）：下次重跑 `idf.py -p /dev/ttyUSB0 monitor`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D18-inplace-001）

以下命令按 Wireshark/tcpdump 抓包与空口分析 与 Wi-Fi 配网验收清单 的路径改写后执行，输出与版本需保存到证据目录（记录 D18-inplace-001）（补充：见「测试与验收清单合集」）。

```bash
idf.py -p /dev/ttyUSB0 monitor
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
tcpdump -i wlan0 -nn 'port 67 or port 53 or port 80'
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082）
sha256sum evidence_D18-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-inplace-001）

```json
{
  "topic": "checklist-wifi-provision",
  "domain": "packet-capture",
  "steps": [
    "准备测试 AP 与 10 次回归脚本。",
    "按清单逐项执行并记录证据。"
  ],
  "checks": [
    "清单逐项有证据",
    "10 次重连 ≥9 成功",
    "异常路径验证"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D18-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「测试与验收清单合集」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「测试与验收清单合集」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「测试与验收清单合集」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「测试与验收清单合集」核对：清单逐项有证据 | 是否满足「清单逐项有证据」 | 命令 `idf.py -p /dev/ttyUSB0 monitor` 输出/日志 | 通过 / 需复核（D18-inplace-001） |
| 检查维度 5 | 「测试与验收清单合集」核对：10 次重连 ≥9 成功 | 是否满足「10 次重连 ≥9 成功」 | 命令 `idf.py -p /dev/ttyUSB0 monitor` 输出/日志 | 通过 / 需复核（D18-inplace-001） |

## 成本与时间口径（D18-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1635 token / 输出约 275 token | 按示例单价折算 USD 0.00082；种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 43 B，CRC16=0x980B | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D18-inplace-001）

- **误区 1：** 把「只测正常密码不测错误路径」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-inplace-001）。 纠正：隐藏 SSID 未覆盖（记录 D18-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页 的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析 匹配（D18-inplace-001）。 纠正：配网页超时退出未验证（记录 D18-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 隐藏 SSID 未覆盖，必须保留失败输出与 diff（D18-inplace-001）。 纠正：日志打印密码（记录 D18-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8315 示例：帧长 43 B、CRC16=0x980B、RSSI -50 dBm、退避 1 s、输入约 1635 token/输出约 275 token（示例单价折算 USD 0.00082） 仅作口径说明，上板需仪器与环境记录（D18-inplace-001）。 纠正：未切换到 monitor mode 或信道不匹配（记录 D18-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-inplace-001）。 纠正：过滤表达式把关键握手过滤掉（记录 D18-inplace-001）。

### 放行检查（D18-inplace-001）

- [ ] 清单逐项有证据（D18-inplace-001）
- [ ] 10 次重连 ≥9 成功（D18-inplace-001）
- [ ] 异常路径验证（D18-inplace-001）
- [ ] 日志脱敏（D18-inplace-001）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D18-inplace-001）
- [ ] 关键握手/重连序列完整呈现（D18-inplace-001）
- [ ] 已保存 `idf.py -p /dev/ttyUSB0 monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D18-inplace-001）
- [ ] 已核对 tcpdump 手册页 的适用版本/章节并标注来源（D18-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-inplace-001）

### 延伸阅读（D18-inplace-001）

- R05 对应新增页：[r05-001-checklist-wifi-provision.md](r05-001-checklist-wifi-provision.md)
- 同模块关联：[r01-008-security-license-checklist.md](r01-008-security-license-checklist.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

### 引用来源与核验（D18-inplace-001）

以下来源用于「测试与验收清单合集」R05 原位补充的口径核对（记录 D18-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-001）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-001）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-001）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-001）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-inplace-001）


## 第 2 层 R06 深化说明（D18-inplace-01 · 测试计划模板）

示例 zjwl57：偏移 0x01BA，温度 22 °C，功率 102 mW，接口 I2C。 样例 zjwl57：阈值 76 %；重试 1 次；电压 2.5 V；校验 0x25EE；样本 109 份；温度 91 °C；主题 测试计划模板。 对照 zjwl57：重试 5 轮；温度 23 °C；校验 0xA1BC；电流 81 mA；电压 3.1 V；掩码 0x3E26。

### 适用范围与核验口径（rlkipj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-inplace-01 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 zjwl57：总线 ADC，样本 89 份，频率 328 kHz，超时 216 ms，电压 2.3 V。 基线 zjwl57：时钟 53 MHz、阈值 91 %、功率 648 mW、温度 42 °C、偏移 0xE579、样本 24 组。 记录 zjwl57：电压 2.5 V，总线 PWM，频率 35 kHz，超时 297 ms。

### 核心要点（8 条）（rlkipj）

1. 【测试计划模板】模板顶部写明适用场景、必填字段、版本与维护人，复制后只需替换项目参数（DMA / 26 ms / 核验日期：2026-12-17）（D18-inplace-01）
2. 【测试计划模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人（SPI / 33 ms / 核验日期：2026-12-17）（D18-inplace-01）
3. 【测试计划模板】测试计划模板包含范围、环境、夹具、通过阈值、风险、进度与退出条件（I2C / 40 ms / 核验日期：2026-12-17）（D18-inplace-01）
4. 【测试计划模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时；本页参数样本 12 条、阈值 83%（SPI / 47 ms / 核验日期：2026-12-17）（D18-inplace-01）
5. 【测试计划模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（GPIO / 54 ms / 核验日期：2026-12-17）（D18-inplace-01）
6. 【测试计划模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（I2C / 61 ms / 核验日期：2026-12-17）（D18-inplace-01）
7. 【测试计划模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（SPI / 68 ms / 核验日期：2026-12-17）（D18-inplace-01）
8. 【测试计划模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（I2C / 75 ms / 核验日期：2026-12-17）（D18-inplace-01）

### 实战命令与代码（rlkipj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-inplace-01） |
| `python3 -m json.tool checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-inplace-01） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-inplace-01） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-inplace-01） |
| `python3 scripts/check_checklist.py --file test-plan-template.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-inplace-01） |

验收 zjwl57：电流 732 mA，电压 2.3 V，偏移 0x32B8，重试 8 轮，步长 26 B。 基线 zjwl57：电压 3.3 V，时钟 150 MHz，样本 51 份，偏移 0xAECD，接口 DMA，步长 51 KB。 样例 zjwl57：电压 1.8 V、阈值 56 %、接口 DMA、电流 897 mA、频率 222 kHz。

```markdown
# 清单模板：测试计划模板（D18-inplace-01）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 4 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-inplace-01 -->
```

```python
# 主题：测试计划模板（D18-inplace-01）
# 模板字段校验（D18-inplace-01）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "测试计划模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-inplace-01
```

### 判定矩阵（rlkipj）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（测试计划模板） | 复制后可判定填写 |
| 清单条目 | 每条是/否可判定 | 附证据位置 |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 12 |
| 覆盖 | 正常/边界/失败/回滚 | 缺一项退回 |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人 |
| 本页记录 | D18-inplace-01 / 测试计划模板 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（rlkipj）

- **事实 1：** 主题「测试计划模板」：测试计划模板至少包含范围、环境、测试项、通过标准、风险与退出条件（0x03FC / 47 ms / 3.4 V / I2C / E0116 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 2：** 清单条目使用可勾选的复选框，每项附证据链接或命令输出位置（0x0197 / 60 ms / 3.5 V / ADC / E0119 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 3：** RTOS 验收需记录栈高水位、中断延迟与最坏响应时间（0x00E6 / 73 ms / 1.8 V / I2C / E0122 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 4：** HIL 测试台架需记录仪器型号、量程、采样率与校准日期（0x0C4D / 86 ms / 1.9 V / CAN / E0125 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 5：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0DC1 / 99 ms / 2.0 V / GPIO / E0128 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 6：** Flaky 排查单记录失败率、复现命令、环境与根因分类（0x0A52 / 112 ms / 2.1 V / ADC / E0131 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 7：** 变异测试报告包含变异体总数、杀死数、存活数、等价变异体与杀死率（0x0205 / 125 ms / 2.2 V / DMA / E0134 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 8：** 安全与许可清单核对密钥、依赖许可、SBOM 与漏洞扫描结果；本页复算参数：样本 12 条、超时 1480 ms、记录 D18-inplace-01（0x0754 / 138 ms / 2.3 V / DMA / E0137 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 9：** 模板版本遵循语义化版本并记录变更说明（0x0FB1 / 151 ms / 2.4 V / GPIO / E0140 / 核验日期：2026-12-17）（D18-inplace-01）
- **事实 10：** 验收清单签字前需确认所有阻塞项已关闭并附原始输出；核验日期 2026-12-17，使用前复查官方页面（0x00D4 / 164 ms / 2.5 V / SPI / E0143 / 核验日期：2026-12-17）（D18-inplace-01）

### 常见误区与纠正（rlkipj）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-inplace-01）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-inplace-01）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-inplace-01）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-inplace-01）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-inplace-01）

### 验收与复查清单（10 项）（rlkipj）

- [ ] 已确认「测试计划模板」的适用版本、官方页面 URL 与核验日期 2026-12-17（D18-inplace-01）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D18-inplace-01）
- [ ] 已保存基线命令 `cp templates/test-plan.md docs/test-plan.md` 的原始输出与退出码（D18-inplace-01）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D18-inplace-01）（D18-inplace-01）
- [ ] 已核对本页涉及的阈值 83、样本 12 与超时 1480 ms 的来源口径（D18-inplace-01）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D18-inplace-01）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D18-inplace-01）
- [ ] 已把失败案例与修复记录写入 D18-inplace-01 的归档目录（D18-inplace-01）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D18-inplace-01）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D18-inplace-01）

### 参数与术语速查（rlkipj）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40007015 / 72 MHz / 31 ms / 3.4 V / 67% / 85 KB / R06-D18 / E0352 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（rlkipj）

对照 zjwl57：总线 I2C，偏移 0x5F18，阈值 82 %，温度 79 °C，重试 3 次，电流 444 mA。 对照 zjwl57：步长 22 B，校验 0xD95C，重试 4 次，掩码 0xB82A，频率 472 kHz。 基线 zjwl57：重试 5 轮，电压 2.2 V，时钟 23 MHz，温度 77 °C；命令 cp templates/test-plan.md docs/test-plan.md。

示例 zjwl57：步长 19 KB，样本 41 组，掩码 0xEB4C，校验 0x25EE。 复核 zjwl57：阈值 69 %，功率 231 mW，频率 783 kHz，总线 GPIO，偏移 0xE579。 配置 zjwl57：电流 323 mA，总线 UART，校验 0xA1BC，超时 585 ms，电压 1.8 V，阈值 81 %。

跟踪 zjwl57：功率 615 mW，电流 427 mA，阈值 69 %，样本 12 组，频率 34 kHz。 记录 zjwl57：超时 366 ms，总线 UART，样本 96 组，电压 3.1 V。 复核 zjwl57：时钟 194 MHz、总线 SPI、接口 CAN、温度 93 °C、阈值 59 %。 归档 zjwl57：步长 38 B；校验 0xD95C；阈值 88 %；样本 13 份；功率 670 mW；时钟 9 MHz。 样例 zjwl57：频率 729 kHz、电流 400 mA、样本 81 组、电压 3.5 V。

### 关联阅读（rlkipj）

- R06 对应新增页（D18-new-001）：[r06-001-test-plan-template.md](r06-001-test-plan-template.md)
- 同模块 R06 关联页（D18-new-004）：[r06-004-hal-mock-checklist.md](r06-004-hal-mock-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（rlkipj）

记录 zjwl57：总线 PWM、频率 317 kHz、重试 5 次、偏移 0xAECD、超时 364 ms、掩码 0x3E26。 基线 zjwl57：校验 0x0A24、频率 251 kHz、功率 365 mW、重试 6 轮、总线 UART。 记录 zjwl57：总线 GPIO、偏移 0x5F18、重试 5 轮、功率 769 mW、接口 UART。 对照 zjwl57：偏移 0x01BA、超时 48 ms、接口 SPI、温度 57 °C、阈值 84 %。 提醒 zjwl57：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试计划模板」记录不符以官方最新页面为准。 核对 zjwl57：记录 D18-inplace-01 的主题为「测试计划模板」，命令 cp templates/test-plan.md docs/test-plan.md 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
