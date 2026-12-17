---
title: "git bisect 与提交范围二分"
description: "git bisect 与提交范围二分：AI 辅助调试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r01", "AI 辅助调试", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "GDB 官方文档 · https://sourceware.org/gdb/documentation/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-bisect · https://git-scm.com/docs/git-bisect · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 Exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Python 标准库 traceback · https://docs.python.org/3/library/traceback.html · Python 3.12/3.13 文档 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# git bisect 与提交范围二分

处理「git bisect 与提交范围二分」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **现象复现。** 对初学者来说，现象复现是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 围绕「git bisect 与提交范围二分」展开工作时，现象复现应与AI 辅助调试的整体流程对齐，而不是临时加一道口头提醒。 当驱动在冷启动时偶发超时涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
2. **证据链。** 「git bisect 与提交范围二分」中容易出现的问题，大多可以追溯到证据链没有被写清、没有被检查或没有被归档。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 在升级工具链后出现 HardFault的复核环节，证据链通常对应一条可勾选的检查项和一个明确的证据存放位置。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
3. **上下文打包。** 面向升级工具链后出现 HardFault落地上下文打包时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 处理「git bisect 与提交范围二分」时，先把上下文打包的合格标准写出来，再讨论用什么工具或模型去完成。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
4. **回溯信息。** 对驱动在冷启动时偶发超时而言，回溯信息提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 下次同类任务开始前先阅读修复验证记录，确认上次的遗留项是否已经关闭。 把回溯信息纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
5. **脱敏。** 如果只把脱敏当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 当团队同时处理上下文打包与复盘升级时，脱敏帮助大家使用一致的术语、格式和验收口径。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
6. **修复验证。** 针对「git bisect 与提交范围二分」，修复验证首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 学习「git bisect 与提交范围二分」时，不要只记住工具按钮，更要理解修复验证背后的原因：它让结果可追溯、可比较。 将复盘报告集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
7. **git bisect。** 在AI 辅助调试模块里，git bisect常与现象复现一起出现，两者需要在同一份任务记录里互相印证。 把内存破坏的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 当需求发生变化时，git bisect也是影响分析的入口：先看变更触及哪些约束与验收项。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
8. **栈溢出。** 谈到栈溢出，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 在复盘报告的产出过程中，栈溢出是必须显式记录的字段，而不是事后补一段总结。 把日志裁剪相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。

## 原理与操作框架

### 适用边界与前置条件
如果只把现象复现当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。在复盘报告中，core dump与复盘升级的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。将「git bisect 与提交范围二分」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

### 执行步骤
1. 界定范围：说明「git bisect 与提交范围二分」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 协议解析在长包时崩溃 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新复盘报告，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 现象复现 | 现象复现的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 证据链 | 证据链的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文打包 | 上下文打包的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 回溯信息 | 回溯信息的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「git bisect 与提交范围二分」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```text
调试证据包：git bisect 与提交范围二分
1. 现象：可观察到的错误、频率与影响面
2. 环境：芯片/板卡 revision、工具链版本、烧录方式
3. 复现：最短命令或步骤、期望结果、实际结果
4. 证据：关键日志 20 行、回溯、寄存器/波形摘录
5. 已排除：已做过的假设与验证结果
6. 请求：需要模型协助的具体问题
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为复盘报告的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 修复是否通过回归测试
- [ ] 根因与防复发措施是否记录
- [ ] 能否稳定复现或量化复现概率
- [ ] bisect 区间是否可验证
- [ ] 最小复现是否只保留必要文件
- [ ] 假设是否一次只验证一个
- [ ] 对「git bisect 与提交范围二分」的每个结论标注来源、核验日期与适用版本
- [ ] 确认复盘报告已归档，且协议解析在长包时崩溃中的关键步骤可复现

## 常见误区与纠正

1. **误区：忽略版本与硬件差异。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：删除异常现场而不保存证据。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：没有复现就开始改代码。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：一次提出多个未经区分的假设。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：修复后不做回归测试。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：竞态条件调试对照表](./r01-deepen-005-debugging.md)
- 同模块关联：[假设驱动调试：一次只验证一个假设](./r01-006-debugging-driver.md)
- 同模块关联：[内存破坏与栈溢出的 AI 辅助定位](./r01-010-topic.md)
- 跨模块阅读：[AI 辅助测试总览：生成、执行与评估](../d06-ai-testing/r01-001-testing-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- GDB 官方文档：<https://sourceware.org/gdb/documentation/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-bisect：<https://git-scm.com/docs/git-bisect>（2026-12 当前版本；核验日期：2026-12-16）
- pytest 文档 Exit codes：<https://docs.pytest.org/en/stable/reference/exit-codes.html>（2026-12 当前版本；核验日期：2026-12-16）
- Python 标准库 traceback：<https://docs.python.org/3/library/traceback.html>（Python 3.12/3.13 文档；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（AI 辅助调试 · D05-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「git bisect 与提交范围二分」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「Wi-Fi STA/AP 配网与断连 场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表…」追加 10 条可核验事实、8 条新要点、Git Bisect 二分定位 模板、反例与检查清单，并与 [R05 对应页](r05-004-git-bisect-wifi-provision.md) 双向互链。

「git bisect 与提交范围二分」不假设读者已记住手册细节，因此把对象「Wi-Fi STA/AP 配网与断连」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-inplace-001）。 本页按 Git Bisect 二分定位 组织：验收命令为 `idf.py set-target esp32s3 && idf.py menuconfig`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「git bisect 与提交范围二分」）。」，核验日期 2026-12-16；算例口径 种子 5171 示例：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（示例单价折算 USD 0.000976）。

### 本页信息卡：git bisect 与提交范围二分（D05-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wi-Fi STA/AP 配网与断连 · 记录 D05-inplace-001 |
| 主题焦点 | Wi-Fi STA/AP 配网与断连 场景下的Git Bisect 二分定位：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）；在既有页「git bisect… · 记录 D05-inplace-001 |
| 关键参数/锚点 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… · 记录 D05-inplace-001 |
| 寄存器/环境/约束 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… · 记录 D05-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py menuconfig` · 记录 D05-inplace-001 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。 · 记录 D05-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux…；核验日期：2026-12-16 · 记录 D05-inplace-001 |

### 协议字段与现象速查：git bisect 与提交范围二分（D05-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 Wi-Fi 4 / ESP32-C6 Wi-Fi 6 / RP2040+CYW43439 (Pico W) / Linux wpa_supplicant | 页面对象 Wi-Fi 配网（D05-inplace-001） |
| 关键参数与范围 | SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM / WIFI_PS_NONE | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT、15… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 认证 100–2,000 ms、DHCP 租约 T1=50%/T2=87.5%、重连退避 1/2/4/8/16/30 s、扫描窗口 30–120 ms、beacon 间隔 100 ms（默认） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 模组天线净空 ≥15 mm、50 Ω 射频走线包地、3.3 V 供电 10 µF+100 nF 去耦、EN 上拉 10 kΩ+1 µF、GPIO0 下拉、UART0 TX/RX 115200 8N1 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py set-target esp32s3 && idf.py menuconfig ; idf.py -p /dev/ttyUSB0 monitor ; iw dev wlan0 link && iw dev wlan0 info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1 ; I (1567) wifi:state: assoc -> run (0x0) ; W (3200) wifi:reason 204 handshake timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5171 示例：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（示例单价折算 USD 0.000976） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-wifi；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-inplace-001 的版本、链接与复查周期 |

### 数据与来源事实（D05-inplace-001）

- **事实 1：** ESP-IDF STA 初始化顺序：esp_netif_init → esp_event_loop_create_default → esp_netif_create_default_wifi_sta → esp_wifi_init → esp_wifi_set_mode(WIFI_MODE_STA) → esp_wifi_set_config → esp_wifi_start → esp_wifi_connect。（D05-inplace-001）
- **事实 2：** ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-inplace-001）
- **事实 3：** 2.4 GHz 信道 n 的中心频率为 2412+5×(n−1) MHz：信道 1=2412 MHz、信道 6=2437 MHz、信道 13=2472 MHz。（D05-inplace-001）
- **事实 4：** WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-inplace-001）
- **事实 5：** wifi_err_reason_t 定义 201 WIFI_REASON_NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204 HANDSHAKE_TIMEOUT 与 15 4WAY_HANDSHAKE_TIMEOUT。（D05-inplace-001）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-inplace-001）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-inplace-001）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-inplace-001）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-inplace-001）
- **事实 10：** 种子 5446 示例：帧长 54 B、CRC16=0xCB66、RSSI -41 dBm、退避 2 s、输入约 1566 token/输出约 286 token（示例单价折算 USD 0.000813）（D05-inplace-001）

### 场景拆解与工程边界（D05-inplace-001）

阅读「git bisect 与提交范围二分」（D05-inplace-001）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 Git Bisect 二分定位 收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`（补充：见「git bisect 与提交范围二分」）。（记录 S5446-0486/1） 执行顺序采用单变量：先记录基线 `idf.py set-target esp32s3 && idf.py menuconfig`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S5446-0486/2）

现场核对项（D05-inplace-001）：典型故障现象：sta 反复 disconnect reason=201/202，同时保留 S5446-0486 的原始输出。 对 D05-inplace-001 的验收而言，典型故障现象：隐藏 SSID/中文 SSID 配网失败；核对通过后登记 S5446-0486。 把以下内容写入 D05-inplace-001 的复现记录：日志样例：I (1567) wifi:state: assoc -> run (0x0)（S5446-0486）。

另一条可核验信息：日志样例：W (3200) wifi:reason 204 handshake timeout；它决定 Wi-Fi STA/AP 配网与断连 的排错顺序与回退点（D05-inplace-001 / S5446-0486）（补充：见「git bisect 与提交范围二分」）。 面向 Wi-Fi STA/AP 配网与断连，密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）；若偏差超阈值，按 D05-inplace-001 的步骤回退（S5446-0486）。 示例值核对行（D05-inplace-001 / S5446-0486）：19 B、CRC16=0x1243、-41 dBm、退避 2 s、token 1291/491、费用 USD 0.000976。

每条结论都对应 ESP-IDF ESP32-S3 Wi-Fi 文档 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-inplace-001）（补充：见「git bisect 与提交范围二分」）。（记录 S5446-0486/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D05-inplace-001 记录不得只留结论。（记录 S5446-0486/4）

复核 D05-inplace-001 时逐字确认：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（S5446-0486）。 把上述事实落到 Wi-Fi STA/AP 配网与断连 场景：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码，最终以 `idf.py set-target esp32s3 && idf.py menuconfig` 输出复核（D05-inplace-001 / S5446-0486）。 检查 D05-inplace-001 时不要漏掉：查看该提交 diff 与测试，修复并在同用例上回归；把它对应到编号 S5446-0486 的命令输出。 记录 D05-inplace-001/S5446-0486 的示例参数：19 B 帧、0x1243 校验、-41 dBm、2 s 退避、1291/491 token（USD 0.000976）。

阅读「git bisect 与提交范围二分」（D05-inplace-001）前先确认 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…，再按 Git Bisect 二分定位 收集证据并运行 `idf.py set-target esp32s3 && idf.py menuconfig`（补充：见「git bisect 与提交范围二分」）。（记录 S5446-0486/5） 本页 D05-inplace-001 的种子算例（S5446-0486）：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（USD 0.000976）。 完成后把本页 D05-inplace-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S5446-0486/6）

具体到 D05-inplace-001：ESP32-S3 支持 2.4 GHz 802.11 b/g/n（Wi-Fi 4），不支持 5 GHz；ESP32-C6 支持 2.4 GHz Wi-Fi 6（802.11ax）；双频 2.4/5 GHz 需选择 ESP32-C5 等型号。（D05-inplace-001）。 结合 Git Bisect 二分定位，WPA2-PSK 密码为 8–63 个 ASCII 字符或 64 位十六进制 PSK；WPA3-SAE 需要 ESP-IDF v5.x 的 sae_pwe 配置。（D05-inplace-001）；若与预期不符，按 S5446-0486 回到原始证据定位（D05-inplace-001）。 将 git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-inplace-001） 列为 D05-inplace-001 的必填证据（编号 S5446-0486）。

### 关键要点（8 条）（D05-inplace-001）

1. **范围与完成定义。** 处理「git bisect 与提交范围二分」时先固定完成定义：以 `idf.py set-target esp32s3 && idf.py menuconfig` 复跑并满足「找到最近可用的 good 标签/提交与当前 bad 提交。」，改动范围限定在 Wi-Fi STA/AP 配网与断连，不顺手修改无关模块。 记录 D05-inplace-001：对象 Wi-Fi STA/AP 配网与断连，方法 Git Bisect 二分定位，验收命令 `idf.py set-target esp32s3 && idf.py menuconfig`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 git-bisect-wifi-provision，来源锚点 ESP-IDF ESP32-S3 Wi-Fi 文档，算例/预算 种子 5171 示例：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（示例单价折算 USD 0.000976）。
3. **事实参数与口径。** 参数与寄存器以 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204… 为准，写清单位、位宽与条件（如 SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…）；涉及写 1 清除/只读位需回读确认。 核验口径 D05-inplace-001：SSID ≤32 字节；WPA2-PSK 密码 8–63 字符；2.4 GHz 信道 1–13，中心频率 2412+5×(ch−1) MHz；DTIM 1–10；WIFI_PS_MIN_MODEM /…；寄存器/字段 ESP-IDF 事件 WIFI_EVENT_STA_START / STA_DISCONNECTED / IP_EVENT_STA_GOT_IP；断开原因 201 NO_AP_FOUND、202 AUTH_FAIL、203 ASSOC_FAIL、204…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D05-inplace-001：先执行 `idf.py set-target esp32s3 && idf.py menuconfig` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D05-inplace-001）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D05-inplace-001）：目标 AP 仅 5 GHz 或信道不在 1–13 范围；次级风险 密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D05-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D05-inplace-001）：下次重跑 `idf.py set-target esp32s3 && idf.py menuconfig`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-inplace-001）

以下命令按 Wi-Fi STA/AP 配网与断连 与 Git Bisect 二分定位 的路径改写后执行，输出与版本需保存到证据目录（记录 D05-inplace-001）（补充：见「git bisect 与提交范围二分」）。

```bash
idf.py set-target esp32s3 && idf.py menuconfig
idf.py -p /dev/ttyUSB0 monitor
iw dev wlan0 link && iw dev wlan0 info
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
wpa_supplicant -Dnl80211 -iwlan0 -c /etc/wpa_supplicant.conf -d
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 5171 示例：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（示例单价折算 USD 0.000976）
sha256sum evidence_D05-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-inplace-001）

```text
# 观测点：串口 115200 8N1 日志 + 手机热点/Wi-Fi 路由器 + 空口抓包网卡（monitor mode）+ 可调衰减器
# 假设 1：目标 AP 仅 5 GHz 或信道不在 1–13 范围
# 假设 2：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）
# 预期日志样例：I (1234) wifi:new:<6,0>, old:<1,0>, ap:0, sta:1
# 注入/回退：关闭 AP 电源 → 采集证据 → 恢复环境
# 判定：10 次上电自动重连 ≥9 次成功且 <15 s
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 检查维度对照（D05-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「git bisect 与提交范围二分」核对：STA 反复断连 reason=201 | 扫描列表为空或目标 BSSID 不在信道内 | esp_wifi_scan_start + 空口抓包 beacon | 确认 AP 2.4 GHz 开启、信道一致、RSSI≥−80 dBm |
| 检查维度 2 | 「git bisect 与提交范围二分」核对：认证失败 reason=202 | 密码/安全模式错误或 AP 开了 MAC 过滤 | 串口日志 + AP 侧关联日志 | 同 SSID 用手机连接成功并核对安全模式 WPA2/WPA3 |
| 检查维度 3 | 「git bisect 与提交范围二分」核对：握手超时 reason=15/204 | PMF/加密套件兼容性或信号过弱 | 空口抓 EAPOL 四步握手 | 四步握手完整且重试 <3 次 |
| 检查维度 4 | 「git bisect 与提交范围二分」核对：找到最近可用的 good 标签/提交与当前 bad 提交。 | 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-inplace-001） |
| 检查维度 5 | 「git bisect 与提交范围二分」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `idf.py set-target esp32s3 && idf.py… | 通过 / 需复核（D05-inplace-001） |

## 成本与时间口径（D05-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1291 token / 输出约 491 token | 按示例单价折算 USD 0.000976；种子 5171 示例：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（示例单价折算 USD 0.000976） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 19 B，CRC16=0x1243 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 误区与纠正（D05-inplace-001）

- **误区 1：** 把「目标 AP 仅 5 GHz 或信道不在 1–13 范围」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-inplace-001）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节需与 Wi-Fi STA/AP 配网与断连 匹配（D05-inplace-001）。 纠正：握手兼容性或信号弱导致 reason 15/204（记录 D05-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性），必须保留失败输出与 diff（D05-inplace-001）。 纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5171 示例：帧长 19 B、CRC16=0x1243、RSSI -41 dBm、退避 2 s、输入约 1291 token/输出约 491 token（示例单价折算 USD 0.000976） 仅作口径说明，上板需仪器与环境记录（D05-inplace-001）。 纠正：目标 AP 仅 5 GHz 或信道不在 1–13 范围（记录 D05-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-inplace-001）。 纠正：密码/安全模式与 AP 不匹配（WPA3 过渡模式兼容性）（记录 D05-inplace-001）。

### 验收核对表（D05-inplace-001）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-inplace-001）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-inplace-001）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-inplace-001）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-inplace-001）
- [ ] 10 次上电自动重连 ≥9 次成功且 <15 s（D05-inplace-001）
- [ ] 日志无 reason 201/202 连续刷屏（D05-inplace-001）
- [ ] 已保存 `idf.py set-target esp32s3 && idf.py menuconfig` 的原始输出、退出码与版本/日期（2026-12-16）（D05-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 Wi-Fi 文档 的适用版本/章节并标注来源（D05-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-inplace-001）

### 相关页面（D05-inplace-001）

- R05 对应新增页：[r05-004-git-bisect-wifi-provision.md](r05-004-git-bisect-wifi-provision.md)
- 同模块关联：[r02-001-min-repro.md](r02-001-min-repro.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

### 来源与访问日期（D05-inplace-001）

以下来源用于「git bisect 与提交范围二分」R05 原位补充的口径核对（记录 D05-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- wpa_supplicant.conf 参考：[https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf](https://w1.fi/cgit/hostap/plain/wpa_supplicant/wpa_supplicant.conf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
- RFC 2131 DHCP：[https://www.rfc-editor.org/rfc/rfc2131.html](https://www.rfc-editor.org/rfc/rfc2131.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-inplace-001）
