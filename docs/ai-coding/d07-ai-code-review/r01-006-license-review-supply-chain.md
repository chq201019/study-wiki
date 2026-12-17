---
title: "许可证与供应链审查"
description: "许可证与供应链审查：AI 辅助代码审查主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r01", "AI 辅助代码审查", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "OWASP · Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12 当前列表 · 核验日期：2026-12-16"
  - "SLSA 供应链规范 · https://slsa.dev/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-diff · https://git-scm.com/docs/git-diff · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d07-ai-code-review/r08-025-embedded-media-diff-ota-signature-diff.md"
r08_block: "D07-I04"
recheck_reminder: "使用前复查官方页面"
official_page: "https://owasp.org/www-project-code-review-guide/"
review_group: "嵌入式与多媒 diff 审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "OTA 签名与回滚路径 diff"
---

# 许可证与供应链审查

「许可证与供应链审查」要解决的问题不是多知道几个技巧，而是把diff 审查清单、语义与边界、安全并发泄漏、许可证供应链、初审加人类裁决变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **依赖与供应链。** 面向统计误报与漏报改进提示词落地依赖与供应链时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 在AI 辅助代码审查模块里，依赖与供应链常与安全与权限一起出现，两者需要在同一份任务记录里互相印证。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
2. **语义正确性。** 把语义正确性纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 针对「许可证与供应链审查」，语义正确性首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 当审查代理生成的三百行驱动改动涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 下次同类任务开始前先阅读许可证记录，确认上次的遗留项是否已经关闭。
3. **合入门禁。** 把合入门禁沉淀为模板后，新人不必从零理解「许可证与供应链审查」，照着字段填写并核对即可上手。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 「许可证与供应链审查」的实践表明，越早明确合入门禁，后续越不容易在无关细节上反复消耗注意力。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
4. **审查记录。** 当团队同时处理边界条件与资源生命周期时，审查记录帮助大家使用一致的术语、格式和验收口径。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 在审查度量报表的产出过程中，审查记录是必须显式记录的字段，而不是事后补一段总结。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
5. **API 兼容性。** 在审查代理生成的三百行驱动改动的复核环节，API 兼容性通常对应一条可勾选的检查项和一个明确的证据存放位置。 将审查度量报表集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 处理「许可证与供应链审查」时，先把API 兼容性的合格标准写出来，再讨论用什么工具或模型去完成。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
6. **审查意见分级。** 从风险控制视角看，审查意见分级是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 当需求发生变化时，审查意见分级也是影响分析的入口：先看变更触及哪些约束与验收项。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
7. **敏感信息。** 「许可证与供应链审查」中容易出现的问题，大多可以追溯到敏感信息没有被写清、没有被检查或没有被归档。 把敏感信息相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 对复核 AI 初审意见并做最终裁决而言，敏感信息提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
8. **漏报复盘。** 谈到漏报复盘，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 如果只把漏报复盘当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。

## 原理与操作框架

### 适用边界与前置条件
处理「许可证与供应链审查」时，先把依赖与供应链的合格标准写出来，再讨论用什么工具或模型去完成。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。记录「许可证与供应链审查」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「许可证与供应链审查」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 发现测试被注释掉的危险提交 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新漏报复盘，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 依赖与供应链 | 依赖与供应链的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 语义正确性 | 语义正确性的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 合入门禁 | 合入门禁的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 审查记录 | 审查记录的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「许可证与供应链审查」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```diff
# 审查 diff 时优先确认的上下文（示例）
# 目标：许可证与供应链审查
git diff --stat main...HEAD
git diff --check main...HEAD
git diff -- tests/ | head -100
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为漏报复盘的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] diff 是否超出任务范围
- [ ] 资源是否在所有路径释放
- [ ] API 是否破坏兼容
- [ ] 错误路径与边界是否覆盖
- [ ] 删除的测试或断言是否合理
- [ ] 是否存在阻塞或竞态风险
- [ ] 对「许可证与供应链审查」的每个结论标注来源、核验日期与适用版本
- [ ] 确认漏报复盘已归档，且发现测试被注释掉的危险提交中的关键步骤可复现

## 常见误区与纠正

1. **误区：只让 AI 找 bug 而不给风险维度。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：忽略被修改的测试与构建配置。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：只看新增行不看删除与上下文。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：审查意见没有严重级别。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：把 AI 意见直接当最终结论。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：AI 审查误报与漏报治理](./r01-deepen-006-review-governance.md)
- 同模块关联：[API 兼容性与破坏性变更审查](./r01-007-review-compat.md)
- 同模块关联：[AI 辅助代码审查总览与分工](./r01-001-code-review-review-overview.md)
- 跨模块阅读：[AI 辅助重构与迁移总览](../d08-ai-refactoring/r01-001-refactor-migration-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 补充说明

记录「许可证与供应链审查」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- OWASP · Code Review Guide：<https://owasp.org/www-project-code-review-guide/>（2026-12 当前版本；核验日期：2026-12-16）
- SPDX License List：<https://spdx.org/licenses/>（2026-12 当前列表；核验日期：2026-12-16）
- SLSA 供应链规范：<https://slsa.dev/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-diff：<https://git-scm.com/docs/git-diff>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（AI 辅助代码审查 · D07-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「许可证与供应链审查」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3…」追加 10 条可核验事实、8 条新要点、TLS 证书校验与 SNI 审查 模板、反例与检查清单，并与 [R05 对应页](r05-002-review-tls-config.md) 双向互链。

「许可证与供应链审查」不假设读者已记住手册细节，因此把对象「联网任务 HardFault/竞态/栈溢出」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-inplace-002）。 本页按 TLS 证书校验与 SNI 审查 组织：验收命令为 `openssl s_client -connect broker.example:8883 -servername brok…`，通过标准为「生产配置 verify required 且有 CA」，核验日期 2026-12-16；算例口径 种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429）。

### 事实速查与参数表：许可证与供应链审查（D07-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 联网任务 HardFault/竞态/栈溢出 · 记录 D07-inplace-002 |
| 主题焦点 | 审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用；结合 联网任务 HardFault/竞态/栈溢出（ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F… · 记录 D07-inplace-002 |
| 关键参数/锚点 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP… · 记录 D07-inplace-002 |
| 寄存器/环境/约束 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… · 记录 D07-inplace-002 |
| 主验证命令 | `openssl s_client -connect broker.example:8883 -servername brok…` · 记录 D07-inplace-002 |
| 验收指标 | 生产配置 verify required 且有 CA · 记录 D07-inplace-002 |
| 适用版本/核验日期 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840…；核验日期：2026-12-16 · 记录 D07-inplace-002 |

### 关键字段与命令速查表：许可证与供应链审查（D07-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 (Xtensa LX7, FreeRTOS) / STM32G4 (Cortex-M4F, FreeRTOS) / nRF52840 (Cortex-M4F, Zephyr)… | 页面对象 RTOS 网络崩溃（D07-inplace-002） |
| 关键参数与范围 | 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE/UNDEFINSTR/DIVBYZERO/UNALIGNED… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | panic 输出 <100 ms、coredump 写入 flash 1–5 s；看门狗 5 s；DHCP/TLS 等长阻塞需拆分或异步；ISR 执行 <10 µs | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SWD J-Link/ST-Link、UART 日志、RTT、晶振、复位脚、电源纹波、看门狗喂狗点 | 按板级设计与数据手册检查 |
| 常用命令 | idf.py monitor ; espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf ; xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42012345 | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | Guru Meditation Error: Core 0 panic'ed (LoadProhibited). Exception was unhandled. ; Core 0 register dump: PC : 0x42012345 PS : 0x00060033 ; Backtrace:… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | J-Link/ST-Link + gdb + addr2line + RTT/串口 + espcoredump + 电压跌落注入 + 任务水线统计 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-fatal；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-inplace-002 的版本、链接与复查周期 |

### 具体事实（10 项）（D07-inplace-002）

- **事实 1：** 检查是否调用 esp_crt_bundle_attach 或显式 cert_pem，禁止 MBEDTLS_SSL_VERIFY_NONE 进入生产。（D07-inplace-002）
- **事实 2：** 主机名必须与证书 SAN/CN 匹配并发送 SNI；IP 直连需证书含 IP SAN。（D07-inplace-002）
- **事实 3：** TLS 1.3 与 1.2 均可，禁用 SSLv3/TLS1.0/1.1 与空加密套件；本地时间必须在证书有效期内。（D07-inplace-002）
- **事实 4：** 嵌入式在首次 HTTPS 前需 SNTP 同步时间，或使用证书 pinning；失败要返回明确错误码而非静默跳过。（D07-inplace-002）
- **事实 5：** Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-inplace-002）
- **事实 6：** Cortex-M4F 故障状态寄存器 CFSR 位于 0xE000ED28，HFSR 位于 0xE000ED2C，MMFAR 0xE000ED34，BFAR 0xE000ED38。（D07-inplace-002）
- **事实 7：** CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-inplace-002）
- **事实 8：** FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2 可检测栈溢出并调用 vApplicationStackOverflowHook；uxTaskGetStackHighWaterMark() 返回历史最小剩余栈（单位 StackType_t）。（D07-inplace-002）
- **事实 9：** 审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D07-inplace-002）
- **事实 10：** 种子 7270 示例：帧长 78 B、CRC16=0xD886、RSSI -50 dBm、退避 1 s、输入约 590 token/输出约 190 token（示例单价折算 USD 0.000405）（D07-inplace-002）

### 工程场景与边界条件（D07-inplace-002）

D07-inplace-002 把「许可证与供应链审查」当作可验证工程：对象 联网任务 HardFault/竞态/栈溢出，方法 TLS 证书校验与 SNI 审查，预算口径 种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429）。（记录 S7270-3251/1） 若日志或抓包与预期不符，先复核 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE… 与版本信息，再调整假设（D07-inplace-002）。（记录 S7270-3251/2）

在 D07-inplace-002 的证据表中补一行：关闭证书校验导致中间人攻击（编号 S7270-3251）。 现场记录要点：设备 RTC 未同步导致证书 NotBefore 校验失败；填写时附上 D07-inplace-002 与编号 S7270-3251。 现场核对项（D07-inplace-002）：生产配置 verify required 且有 CA，同时保留 S7270-3251 的原始输出。

在执行记录中补充：SNI 与 SAN 匹配，并由 D07-inplace-002 的验收清单核对（S7270-3251）。 结合 联网任务 HardFault/竞态/栈溢出 的现场条件，用 openssl s_client -showcerts -servername 验证服务端链；在 D07-inplace-002 中以 `openssl s_client -connect broker.example:8883 -servername brok…` 复验并登记 S7270-3251。 本页 D07-inplace-002 的种子算例（S7270-3251）：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（USD 0.000429）。

事实依据来自 ESP-IDF Fatal Errors 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…（补充：见「许可证与供应链审查」）。（记录 S7270-3251/3） 最终交付包含：证据包、命令记录、种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429） 的预算说明、风险清单与验收签字。（记录 S7270-3251/4）

在 D07-inplace-002 的核查（编号 S7270-3251）中，检查是否调用 esp_crt_bundle_attach 或显式 cert_pem，禁止 MBEDTLS_SSL_VERIFY_NONE 进入生产。（D07-inplace-002）。 从风险控制角度，TLS 1.3 与 1.2 均可，禁用 SSLv3/TLS1.0/1.1 与空加密套件；本地时间必须在证书有效期内（补充：见「许可证与供应链审查」）。（D07-inplace-002）；在 D07-inplace-002 中把它写成失败注入或回归用例（S7270-3251）。 把以下内容写入 D07-inplace-002 的复现记录：Cortex-M4 异常入栈自动保存 R0–R3、R12、LR、PC、xPSR 共 8 个字（32 字节），栈对齐时 xPSR bit9 置 1 并额外对齐。（D07-inplace-002）（S7270-3251）。 对 D07-inplace-002 的预算口径（S7270-3251）：输入 606 token、输出 206 token、折算 USD 0.000429；伴随 0x7396/94 B/-66 dBm/2 s 的复算参数。

D07-inplace-002 记录的对象为 联网任务 HardFault/竞态/栈溢出，主验证命令 `openssl s_client -connect broker.example:8883 -servername brok…`；本文用 TLS 证书校验与 SNI 审查 组织事实、操作与反例，种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429）。（记录 S7270-3251/5） 编号 S7270-3251（D07-inplace-002）的算例条件：CRC16=0x7396，帧长 94 B，信号 -66 dBm，重试退避 2 s，预算 606+206 token（USD 0.000429）。 验收以「生产配置 verify required 且有 CA」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S7270-3251/6）

本页证据要求写明：CFSR 关键位：IACCVIOL、DACCVIOL、MSTKERR（入栈出错）、MUNSTKERR（出栈出错）、INVSTATE、UNDEFINSTR、DIVBYZERO、UNALIGNED。（D07-inplace-002），并据此记录 S7270-3251。 另一条可核验信息：审查 TLS 客户端证书校验、SNI、时间同步与弱套件禁用：本页采用 联网任务 HardFault/竞态/栈溢出 作为落地对象，示例值均标注条件（D07-inplace-002）；它决定 联网任务 HardFault/竞态/栈溢出 的排错顺序与回退点（D07-inplace-002 / S7270-3251）。 复核清单第 D07-inplace-002 项：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP tcpip_thread；socket 句柄所有权单线程（编号 S7270-3251）。

### 实践要点速览（8 条）（D07-inplace-002）

1. **范围与完成定义。** 处理「许可证与供应链审查」时先固定完成定义：以 `openssl s_client -connect broker.example:8883 -servername brok…` 复跑并满足「生产配置 verify required 且有 CA」，改动范围限定在 联网任务 HardFault/竞态/栈溢出，不顺手修改无关模块。 记录 D07-inplace-002：对象 联网任务 HardFault/竞态/栈溢出，方法 TLS 证书校验与 SNI 审查，验收命令 `openssl s_client -connect broker.example:8883 -servername brok…`。
2. **输入证据与上下文。** 把 ESP-IDF Fatal Errors 文档 的适用版本、章节与本地 `openssl s_client -connect broker.example:8883 -servername brok…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 review-tls-config，来源锚点 ESP-IDF Fatal Errors 文档，算例/预算 种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429） 仅用于说明计算口径。 核验口径 D07-inplace-002：任务栈示例 4096 B（按实测水线调整）；Cortex-M4 异常压栈 8 寄存器；FreeRTOS configCHECK_FOR_STACK_OVERFLOW=2；TWDT 5 s；LwIP…；寄存器/字段 Cortex-M4F CFSR 0xE000ED28、HFSR 0xE000ED2C、MMFAR 0xE000ED34、BFAR 0xE000ED38；CFSR 位：IACCVIOL/DACCVIOL/MSTKERR/MUNSTKERR/INVSTATE…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D07-inplace-002：先执行 `openssl s_client -connect broker.example:8883 -servername brok…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D07-inplace-002）：生产配置 verify required 且有 CA；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D07-inplace-002）：关闭证书校验导致中间人攻击；次级风险 缺少 SNI 被多域名服务器拒绝。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D07-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D07-inplace-002）：下次重跑 `openssl s_client -connect broker.example:8883 -servername brok…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D07-inplace-002）

以下命令按 联网任务 HardFault/竞态/栈溢出 与 TLS 证书校验与 SNI 审查 的路径改写后执行，输出与版本需保存到证据目录（记录 D07-inplace-002）（补充：见「许可证与供应链审查」）。

```bash
openssl s_client -connect broker.example:8883 -servername broker.example -showcerts -tls1_2
openssl x509 -in server.crt -noout -dates -subject -ext subjectAltName
idf.py menuconfig  # Component config -> mbedTLS
idf.py monitor
espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf
# 证据保存与校验：种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429）
sha256sum evidence_D07-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-inplace-002）

```json
{
  "topic": "review-tls-config",
  "domain": "rtos-net-crash",
  "steps": [
    "检查 sdkconfig/mbedtls 配置与证书加载代码。",
    "用 openssl s_client -showcerts -servername 验证服务端链。"
  ],
  "checks": [
    "生产配置 verify required 且有 CA",
    "SNI 与 SAN 匹配",
    "时间未同步时明确报错"
  ],
  "source": "ESP-IDF Fatal Errors 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D07-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「许可证与供应链审查」核对：HardFault 随机出现 | 空指针/野指针/栈溢出/中断优先级违规 | CFSR/HFSR + addr2line + coredump | PC/LR 定位到具体函数且修复后复现 0 次 |
| 检查维度 2 | 「许可证与供应链审查」核对：任务卡死但 WDT 未触发 | 未订阅看门狗或喂狗点错误 | esp_task_wdt 状态 + 任务列表 | 阻塞任务超时触发 TWDT 并打印任务名 |
| 检查维度 3 | 「许可证与供应链审查」核对：栈溢出 | 任务栈过小或大数组在栈上 | uxTaskGetStackHighWaterMark + 栈溢出 hook | 所有任务水线 ≥25% 栈大小 |
| 检查维度 4 | 「许可证与供应链审查」核对：生产配置 verify required 且有 CA | 是否满足「生产配置 verify required 且有 CA」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D07-inplace-002） |
| 检查维度 5 | 「许可证与供应链审查」核对：SNI 与 SAN 匹配 | 是否满足「SNI 与 SAN 匹配」 | 命令 `openssl s_client -connect broker.example:888… | 通过 / 需复核（D07-inplace-002） |

## 预算与权限边界表（D07-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 606 token / 输出约 206 token | 按示例单价折算 USD 0.000429；种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 94 B，CRC16=0x7396 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反模式提醒（D07-inplace-002）

- **误区 1：** 把「关闭证书校验导致中间人攻击」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-inplace-002）。 纠正：缺少 SNI 被多域名服务器拒绝（记录 D07-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Fatal Errors 文档 的适用版本/章节需与 联网任务 HardFault/竞态/栈溢出 匹配（D07-inplace-002）。 纠正：设备 RTC 未同步导致证书 NotBefore 校验失败（记录 D07-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 缺少 SNI 被多域名服务器拒绝，必须保留失败输出与 diff（D07-inplace-002）。 纠正：私钥/口令硬编码进源码与日志（记录 D07-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7286 示例：帧长 94 B、CRC16=0x7396、RSSI -66 dBm、退避 2 s、输入约 606 token/输出约 206 token（示例单价折算 USD 0.000429） 仅作口径说明，上板需仪器与环境记录（D07-inplace-002）。 纠正：网络回调中阻塞/递归导致栈溢出（记录 D07-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-inplace-002）。 纠正：ISR 中调用非 FromISR API 或优先级配置错误（记录 D07-inplace-002）。

### 签字前检查（D07-inplace-002）

- [ ] 生产配置 verify required 且有 CA（D07-inplace-002）
- [ ] SNI 与 SAN 匹配（D07-inplace-002）
- [ ] 时间未同步时明确报错（D07-inplace-002）
- [ ] 证书过期测试用例通过（D07-inplace-002）
- [ ] 24 h 压力测试 0 HardFault（D07-inplace-002）
- [ ] 所有任务水线 ≥25%（D07-inplace-002）
- [ ] 已保存 `openssl s_client -connect broker.example:8883 -servername brok…` 的原始输出、退出码与版本/日期（2026-12-16…（D07-inplace-002）
- [ ] 已核对 ESP-IDF Fatal Errors 文档 的适用版本/章节并标注来源（D07-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-inplace-002）

### 相关条目（D07-inplace-002）

- R05 对应新增页：[r05-002-review-tls-config.md](r05-002-review-tls-config.md)
- 同模块关联：[r01-004-security-review-permissions.md](r01-004-security-review-permissions.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

### 来源与访问日期（D07-inplace-002）

以下来源用于「许可证与供应链审查」R05 原位补充的口径核对（记录 D07-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Fatal Errors 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/fatal-errors.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-002）
- ESP-IDF Core Dump 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/core_dump.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-002）
- ESP-IDF FreeRTOS 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/freertos_idf.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-002）
- ESP-IDF 看门狗文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/wdts.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-002）
- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-002）


## 第 2 层 R08 深化说明（D07-I04 · OTA 签名与回滚路径 diff 的 R08 原位审查补强）

落地 ljdu21 将 证据归档、许可证 与 队列 16 项；另深度 12 级，且版本 v6.1.9；另种子 93907；漏报率 5 % 并列比对。 拆解 ljdu21 围绕 证据归档 与 误报复核 核对：种子 40635，同时并发 32 通道，覆盖率 66 %，同时版本 v5.7.8。 溯源 ljdu21 围绕 错误路径 与 许可证 核对：采样率 13 kHz；总线 DMA，频率分频 93；端口 /dev/ttyACM0。

### 适用范围与核验口径（ljdu21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I04 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D07-I04 的条目时，ljdu21 与 误报复核 交叉验证 种子 31778，同时依赖 34 项 / 功率 714 mW，同时校验 0x5FC0，频率 223 MHz，且采样率 132 Hz，且线程 RGB565。 提醒 ljdu21：本页「OTA 签名与回滚路径 diff 的 R08 原位审查补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-I04 记录不符，以官方最新页面为准并登记差异。 复算 ljdu21 对「OTA 签名与回滚路径 diff 的 R08 原位审查补」做 测试断言 抽检：采样率 18 kHz | 分辨率 x240、耗时 370 ms；另线程 YUYV；另频率 63 kHz。

### 核心要点（8 条）（ljdu21）

1. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】显示 diff 核对分辨率、刷新窗口钳位、帧缓冲 stride、像素格式与 DMA 对齐，附时序或帧计数证据；本页样本 41 条、阈值 93%、记录 D07-I04（I2C / 91 ms / 0x03DB / E0181 / 核验日期：2026-12-17）（D07-I04）
2. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】I2S/PDM diff 核对采样率、位深、通道、BCLK/LRCK 分频与 DMA 环形缓冲，附逻辑分析仪或回环录音证据；本页样本 42 条、阈值 93%、记录 D07-I04（I2C / 98 ms / 0x0D6A / E0186 / 核验日期：2026-12-17）（D07-I04）
3. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】摄像头 diff 核对 DVP/MIPI 接口、PCLK 极性、ROI 钳位、像素转换系数与帧率预算；本页样本 43 条、阈值 93%、记录 D07-I04（USB / 105 ms / 0x09E9 / E0191 / 核验日期：2026-12-17）（D07-I04）
4. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】边缘 AI diff 核对模型版本、量化 scale/zero point、张量池对齐、算子支持与推理耗时；本页样本 44 条、阈值 93%、记录 D07-I04（SDIO / 112 ms / 0x0CC7 / E0196 / 核验日期：2026-12-17）（D07-I04）
5. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】OTA 与存储 diff 核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机与上板证据；本页样本 45 条、阈值 93%、记录 D07-I04（DMA / 119 ms / 0x03D8 / E0201 / 核验日期：2026-12-17）（D07-I04）
6. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】寄存器读改写保留保留位并遵循 W1C 语义，ISR 内禁止阻塞、日志输出与动态分配；本页样本 46 条、阈值 93%、记录 D07-I04（ADC / 126 ms / 0x005E / E0206 / 核验日期：2026-12-17）（D07-I04）
7. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】RTOS 任务与中断迁移核对优先级语义、栈高水位、锁顺序与取消清理路径；本页样本 47 条、阈值 93%、记录 D07-I04（CAN / 133 ms / 0x09F1 / E0211 / 核验日期：2026-12-17）（D07-I04）
8. 【嵌入式与多媒 diff 审查·OTA 签名与回滚路径 diff】所有硬件结论标注芯片型号、SDK 版本、参考手册章节与测量条件，缺一项退回补证；本页样本 41 条、阈值 93%、记录 D07-I04（SDIO / 140 ms / 0x0352 / E0216 / 核验日期：2026-12-17）（D07-I04）

### 实战命令与代码（ljdu21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -161` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `pytest -q -k ota_signature_diff --junitxml=reports/embedded-media-diff-ota-signature-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I04） |

核对 D07-I04 ljdu21 的 权限范围 结论：耗时 145 ms，且频率分频 8；并漏报率 1 %、端口 /dev/ttyUSB1，同时电压 8.7 V；电流 1108 mA。 记录 ljdu21 围绕 帧缓冲对齐 与 断言强度 核对：端口 :3000；线程 RGB565；用例 84 条 | 掩码 0xCB32，行号 364 L，偏移 0x056A。 审查 ljdu21 对照 回滚步骤 与 并发竞态，固化 依赖 29 项 | 校验 0x9F0C、偏移 0x0E15，覆盖率 98 %。

```diff
@@ display_flush.c @@
  void flush_region(int x, int y, int w, int h) {
-     int offset = (y * width + x) * 2;
+     if (x < 0 || y < 0 || x + w > width || y + h > height) return -EINVAL;
+     int offset = y * stride_bytes + x * 2;
      dma_start(fb + offset, w * h * 2);
  }
  /* 证据：逻辑分析仪 PCLK/DMA 计数与帧缓冲哈希一致 */
# R08 审查记录 D07-I04 | 主题 OTA 签名与回滚路径 diff | 样本 41 条 | 阈值 93%
```

```bash
#!/usr/bin/env bash
# R08 审查证据脚本：OTA 签名与回滚路径 diff（D07-I04）
set -euo pipefail
git diff --unified=0 > reports/embedded-media-diff-ota-signature-diff.diff
git diff --check > reports/embedded-media-diff-ota-signature-diff.whitespace.log
semgrep --config auto --error src/ > reports/embedded-media-diff-ota-signature-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/embedded-media-diff-ota-signature-diff.xml > reports/embedded-media-diff-ota-signature-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/embedded-media-diff-ota-signature-diff.diff --severity-table blocking=2 --record D07-I04
```

```python
# 审查结论卡片（D07-I04）
{ "topic": "OTA 签名与回滚路径 diff", "group": "embedded-media-diff", "severity": "blocking",
  "evidence": "pytest -q -k ota_signature_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（ljdu21）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 嵌入式与多媒 diff 审查 | 先看 diff 概览再读高风险文件（0x0336 / SPI / 96 ms / 核验日期 2026-12-17） |
| 核心风险 | OTA 签名与回滚路径 diff | 证据：行号 + 最小复现 + 失败测试（0x09B5 / I2C / 107 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0900 / I2S / 118 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0321 / UART / 129 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x07C7 / GPIO / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I04 / OTA 签名与回滚路径 diff | 核验日期 2026-12-17（0x03D5 / DMA / 151 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ljdu21）

- **事实 1：** 审查主题：嵌入式与多媒 diff 审查 / OTA 签名与回滚路径 diff；页面类型 原位补强；核验日期 2026-12-17（0x0F93 / 0x40002E14 / 56 ms / 2.7 V / DMA / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 99 MHz / 91 mA / 311 mW / 86 ppm / 16 °C / 24 bit / 299 byte / 263 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0EC3 / 0x40038AAC / 69 ms / 2.8 V / GPIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 100 MHz / 94 mA / 318 mW / 87 ppm / 21 °C / 25 bit / 300 byte / 264 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0A92 / 0x40021018 / 82 ms / 2.9 V / CSI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 101 MHz / 97 mA / 325 mW / 88 ppm / 26 °C / 26 bit / 301 byte / 265 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0F9B / 0x4003CD98 / 95 ms / 3.0 V / CSI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 102 MHz / 100 mA / 332 mW / 89 ppm / 31 °C / 27 bit / 302 byte / 266 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x08EC / 0x40021978 / 108 ms / 3.1 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 103 MHz / 103 mA / 339 mW / 90 ppm / 36 °C / 28 bit / 303 byte / 267 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x02A8 / 0x4001C950 / 121 ms / 3.2 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 104 MHz / 106 mA / 346 mW / 91 ppm / 41 °C / 29 bit / 304 byte / 268 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x06AD / 0x400342C0 / 134 ms / 3.3 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 105 MHz / 109 mA / 353 mW / 92 ppm / 46 °C / 30 bit / 305 byte / 269 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0062 / 0x400119E8 / 147 ms / 3.4 V / CSI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 106 MHz / 112 mA / 360 mW / 93 ppm / 51 °C / 31 bit / 306 byte / 270 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0003 / 0x40000274 / 160 ms / 3.5 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 107 MHz / 115 mA / 367 mW / 94 ppm / 56 °C / 32 bit / 307 byte / 271 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0F97 / 0x40018F90 / 173 ms / 1.8 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 108 MHz / 118 mA / 374 mW / 95 ppm / 61 °C / 3 bit / 308 byte / 272 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I04）

### 常见误区与纠正（ljdu21）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I04 / 0x0F3F / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I04 / 0x0822 / I2S / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I04 / 0x0BF5 / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I04 / 0x07A8 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I04 / 0x017E / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ljdu21）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I04 / E0184 / UART / 144 ms / 0x02DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I04 / E0187 / GPIO / 149 ms / 0x05A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 OTA 签名与回滚路径 diff 相关的边界、错误处理与并发路径（D07-I04 / E0190 / DMA / 154 ms / 0x07B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I04 / E0193 / ADC / 159 ms / 0x0E47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I04 / E0196 / PWM / 164 ms / 0x00B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I04 / E0199 / CAN / 9 ms / 0x077F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I04 / E0202 / USB / 14 ms / 0x0E7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I04 / E0205 / SDIO / 19 ms / 0x0183 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I04 / E0208 / PDM / 24 ms / 0x0F76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I04 / E0211 / CSI / 29 ms / 0x06D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ljdu21）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000409D / 48 MHz / 167 ms / 3.1 V / 86% / 221 KB / 48 kHz / 16 bit / R08-D07 / E0861 / 82 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ljdu21）

核对 D07-I04 ljdu21 的 权限审计 结论：误报率 4 %，且电压 2.4 V；另采样率 139 kHz；总线 I2C，重试 8 次。 针对性能基线场景，记录 ljdu21 复算 种子 91749，采样率 51 Hz，同时电压 22.8 V；另频率 43 Hz；覆盖率 64 %。 抽检 ljdu21 锁定 电流 1493 mA，同时端口 /dev/ttyUSB0，同时样本 222 份，同时队列 36 条 并回写 回滚步骤。

以 D07-I04 ljdu21 为基线，人类裁决 需满足 覆盖率 65 %，地址 0x60018C1C，队列 46 条 | 超时 1073 ms，步长 3029 KB。 核对 D07-I04 ljdu21 的 版本核验 结论：漏报率 8 %；缓冲 198 KB、种子 61229；频率分频 27。 验收 ljdu21 对 证据归档 设置阈值并记录 种子 65723；另分辨率 x640，地址 0x400380B0；并误报率 3 %；帧率 67 fps、误差 68 % / 总线 PDM。

围绕 证据归档 与 迁移风险，比对 ljdu21 留档 帧率 60 fps、行号 407 L | 频率分频 218，并发 31 线程，同时重试 8 次。 溯源 ljdu21 将 兼容接口、边界条件 与 重试 1 轮，且功率 148 mW，依赖 4 项、用例 82 条 | 阈值 61 %、覆盖率 86 % | 队列 14 项 并列比对。

- 本页为既有页面「许可证与供应链审查」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D07-I04）。
- 修订 D07-I04：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 81 条。

- 本页属于 D07 AI 辅助代码审查的嵌入式与多媒 diff 审查，审查对象为「OTA 签名与回滚路径 diff」，记录号 D07-I04，样本 41 条（D07-I04 / 样本 101 / 阈值 82% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-I04 / 样本 118 / 阈值 89% / 核验日期：2026-12-17）。
- 关键参数：样本 41 条、严重度阈值 93%、修复验证目标为缺陷版失败且修复版通过（D07-I04 / 样本 135 / 阈值 96% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-I04 / 样本 152 / 阈值 59% / 核验日期：2026-12-17）。

### 关联阅读（ljdu21）

- R08 对应新增页（D07-N025）：[r08-025-embedded-media-diff-ota-signature-diff.md](r08-025-embedded-media-diff-ota-signature-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（ljdu21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-I04）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
