---
title: "R04 专题：合规材料与 DPA 清单（电源保护）"
description: "整理隐私政策、DPA、安全白皮书与评估记录；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d13", "round/r04", "安全、隐私与合规许可", "新写", "power-protect"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：合规材料与 DPA 清单（电源保护）

这是一页可以照着执行的「R04 专题：合规材料与 DPA 清单（电源保护）」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D13-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 输入与约束锚点：R04 专题：合规材料与 DPA…（D13-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D13-new-009 |
| 主题焦点 | 整理隐私政策、DPA、安全白皮书与评估记录；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤… · 记录 D13-new-009 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D13-new-009 · 记录 D13-new-009 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D13-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D13-new-009 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D13-new-009） · 记录 D13-new-009 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D13-new-009…；核验日期：2026-12-16 · 记录 D13-new-009 |

## 事实与参数记录（D13-new-009）

- **事实 1：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 2：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 4：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 5：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 6：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 7：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 8：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 4017/4095、Vref 3300 mV 换算约 3237 mV；PWM 周期 1017 tick、占空比 112‰ 对应比较值 114（D13-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）

## 场景拆解与适用边界：R04 专题：合规材料与 DPA…（D13-new-009）

「R04 专题：合规材料与 DPA 清单（电源保护）」面向需要交付结果的读者：读完应能说清对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…、关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与如何证明结果正确。

记录 D13-new-009 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D13-new-009）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D13-new-009 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 整理隐私政策、DPA、安全白皮书与评估记录；结合 过流/过温保护状态机（STM32G4… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 compliance-dpa。

## 操作要点（8 条）（D13-new-009）

1. **范围与完成定义。** 把「R04 专题：合规材料与 DPA 清单（电源保护）」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D13-new-009 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为 过流/过温保护状态机 的规格、实现、测试与验收证据（D13-new-009）。
2. **输入证据与上下文。** 为「R04 专题：合规材料与 DPA 清单（电源保护）」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 compliance-dpa，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…），再引用 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据… 与 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。 核验口径 D13-new-009：参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。 步骤记录 D13-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 专题：合规材料与 DPA 清单（电源保护）」的通过标准不是“能跑”，而是 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D13-new-009）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。 反例记录（D13-new-009）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。 边界记录（D13-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。 复查安排（D13-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）。

### 安全检查与数据分级（D13-new-009）

```bash
# R04 安全与许可核对（D13-new-009）
# 1) 扫描密钥与敏感文件，输出只保留命中位置不打印真值
git grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' || true
git status --short && git diff --check
# 2) 依赖许可证与 SBOM 线索（按项目选择）
# cargo audit / pip-audit / npm audit --omit=dev
# 3) 最小授权与脱敏复核：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认
# 4) 验收：idf.py set-target esp32s3 && idf.py build
```

| 数据级别 | 可进入上下文的形态 | 可用模型/工具 | 留痕要求（D13-new-009） |
| --- | --- | --- | --- |
| 公开 | 原始文档/公开代码 | 本地或云端 | 记录来源与日期 |
| 内部 | 脱敏后片段/摘要 | 经批准工具 | 记录 D13-new-009 |
| 机密 | 不进入云端上下文 | 仅本地受控环境 | 审批与审计日志 |
| 个人数据 | 去标识化或禁止 | 按合规评估 | DPA 与访问记录 |

## 记录与判定表：R04 专题：合规材料与 DPA…（D13-new-009）

| 检查维度 | 「R04 专题：合规材料与 DPA 清单（电源保护）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D13-new-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D13-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D13-new-009） |
| 风险样例 | 是否覆盖 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D13-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D13-new-009 |

## 反模式提醒（D13-new-009）

1. **误区（D13-new-009）：** 在「R04 专题：合规材料与 DPA 清单（电源保护）」中把「整理隐私政策、DPA、安全白皮书与评估记录；结合 过流/过温保护状态机…」当口号，没有写成可执行验收标准（D13-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D13-new-009）：** 处理「R04 专题：合规材料与 DPA 清单（电源保护）」时忽略 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D13-new-009）；**纠正：** 为 D13-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D13-new-009）：** 撰写「R04 专题：合规材料与 DPA 清单（电源保护）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D13-new-009）；**纠正：** 回到 D13-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D13-new-009）：** 推进「R04 专题：合规材料与 DPA 清单（电源保护）」时放任范围扩张、密钥进入上下文或无关文件被改写（D13-new-009）；**纠正：** 对 D13-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D13-new-009）：** 交付「R04 专题：合规材料与 DPA 清单（电源保护）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D13-new-009）；**纠正：** 为 D13-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D13-new-009）

- [ ] 已写明「R04 专题：合规材料与 DPA 清单（电源保护）」的范围、禁止项与完成定义（D13-new-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- [ ] 已确认关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- [ ] 已为 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）

## 相关条目（D13-new-009）

- R04 配套深化页：[r04-deepen-009-compliance-dpa-version.md](r04-deepen-009-compliance-dpa-version.md)
- 同模块关联：[r04-005-sbom-deps.md](r04-005-sbom-deps.md)（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- 跨模块阅读 D16：[r04-001-agents-md-rules.md](../d16-team-governance/r04-001-agents-md-rules.md)（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）

## 来源与核验日期（D13-new-009）

以下来源用于「R04 专题：合规材料与 DPA 清单（电源保护）」口径核对（记录 D13-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-009）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-009）（补充：见「R04 专题：合规材料与 DPA 清单（电源保护）」）
