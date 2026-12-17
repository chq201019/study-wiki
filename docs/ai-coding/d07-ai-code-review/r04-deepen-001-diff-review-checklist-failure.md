---
title: "深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「diff 审查清单与风险分级：电源保护 R04 实战」补充 过流/过温保护状态机 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r04", "AI 辅助代码审查", "深化", "power-protect"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d07-ai-code-review/r04-001-diff-review-checklist.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘

用「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D07-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 场景事实卡：深化：diff 审查清单与风险分级…（D07-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D07-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「diff 审查清单与风险分级：电源保护 R04 实战」补充 过流/过温保护状态机 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-001 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D07-deepen-001 · 记录 D07-deepen-001 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D07-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-deepen-001 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D07-deepen-001） · 记录 D07-deepen-001 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D07-deepen-001 |

## 10 条具体事实（D07-deepen-001）

- **事实 1：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 2：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 3：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 4：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 5：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 6：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 7：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 8：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3077/4095、Vref 3300 mV 换算约 2479 mV；PWM 周期 4173 tick、占空比 865‰ 对应比较值 3610（D07-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：diff 审查清单与风险分级…（D07-deepen-001）

「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」不假设读者已记住手册细节，因此把对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。

页面 D07-deepen-001 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3077/4095、Vref 3300 mV → 2479 mV；周期 4173 tick、占空比 865‰ → 比较值 3610；2573 mA 经 33 mΩ 检流 → 849 mV；输入 2873 token、输出 1073 token 按 0.30/1.20 美元每百万 token 估算 $0.002149。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。

## 落地步骤要点（D07-deepen-001）

1. **范围与完成定义。** 把「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D07-deepen-001 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为 过流/过温保护状态机 的规格、实现、测试与验收证据（D07-deepen-001）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 的版本过滤；与 失败案例与反例复盘：围绕「diff 审查清单与风险分级：电源保护 R04 实战」补充 过流… 无关的长日志先裁剪成带路径的索引。 本页输入标识 diff-review-checklist-failure，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」涉及的核心事实包括 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D07-deepen-001：参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。 步骤记录 D07-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 COMP+ADC+BKIN / ESP32-S3…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。 通过标准（D07-deepen-001）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 重点检查 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。 反例记录（D07-deepen-001）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。 边界记录（D07-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。 复查安排（D07-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）。

### 审查证据与严重度判定（D07-deepen-001）

```diff
# R04 审查关注样例（D07-deepen-001）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-deepen-001"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；审查员：@firmware-owner */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-deepen-001） |
| --- | --- | --- | --- |
| 阻断 | 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-deepen-001 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-deepen-001 |

## 验收判定表：深化：diff 审查清单与风险分级…（D07-deepen-001）

| 检查维度 | 「深化：diff 审查清单与风险分级：电源保护 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-deepen-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-deepen-001） |
| 风险样例 | 是否覆盖 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D07-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-deepen-001 |

## 易错点对照（D07-deepen-001）

1. **误区（D07-deepen-001）：** 在「深化：diff 审查清单与风险分级：电源保护 R04…」中把「失败案例与反例复盘：围绕「diff 审查清单与风险分级：电源保护 R04…」当口号，没有写成可执行验收标准（D07-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D07-deepen-001）：** 处理「深化：diff 审查清单与风险分级：电源保护 R04…」时忽略 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D07-deepen-001）；**纠正：** 为 D07-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-deepen-001）：** 撰写「深化：diff 审查清单与风险分级：电源保护 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D07-deepen-001）；**纠正：** 回到 D07-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D07-deepen-001）：** 推进「深化：diff 审查清单与风险分级：电源保护 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-deepen-001）；**纠正：** 对 D07-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-deepen-001）：** 交付「深化：diff 审查清单与风险分级：电源保护 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-deepen-001）；**纠正：** 为 D07-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D07-deepen-001）

- [ ] 已写明「深化：diff 审查清单与风险分级：电源保护 R04…」的范围、禁止项与完成定义（D07-deepen-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- [ ] 已为 仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）

## 延伸页面（D07-deepen-001）

- R04 基础页：[r04-001-diff-review-checklist.md](r04-001-diff-review-checklist.md)
- 同模块关联：[r04-deepen-009-pr-evidence-checklist-version.md](r04-deepen-009-pr-evidence-checklist-version.md)
- 跨模块阅读 D10：[r04-001-chunking-code-fence.md](../d10-knowledge-rag/r04-001-chunking-code-fence.md)（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D07-deepen-001）

以下来源用于「深化：diff 审查清单与风险分级：电源保护 R04…」口径核对（记录 D07-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-001）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-001）（补充：见「深化：diff 审查清单与风险分级：电源保护 R04 实战——失败案例与反例复盘」）
