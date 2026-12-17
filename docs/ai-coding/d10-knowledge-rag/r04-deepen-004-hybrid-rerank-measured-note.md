---
title: "深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：混合检索与重排（上电时序）」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r04", "知识库与 RAG", "深化", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d10-knowledge-rag/r04-004-hybrid-rerank.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录

「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」的讨论对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D10-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 场景事实卡：深化：R04 专题：混合检索与重排…（D10-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D10-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：混合检索与重排（上电时序）」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-004 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D10-deepen-004 · 记录 D10-deepen-004 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D10-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-deepen-004 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D10-deepen-004） · 记录 D10-deepen-004 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-deepen-004 |

## 10 条具体事实（D10-deepen-004）

- **事实 1：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 3：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 4：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 6：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 7：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 8：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 518/4095、Vref 3300 mV 换算约 417 mV；PWM 周期 1518 tick、占空比 618‰ 对应比较值 938（D10-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：混合检索与重排…（D10-deepen-004）

本页从工程落地角度拆解「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」，把「实测数据与验证记录：围绕「R04 专题：混合检索与重排（上电时序）」补充…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。对 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /… 而言，特别要检查 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。

对 hybrid-rerank-measured-note 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D10-deepen-004）。

## 落地步骤要点（D10-deepen-004）

1. **范围与完成定义。** 在「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」开始前固定范围：对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收以「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」为唯一完成定义，超出部分记录到后续清单。 记录 D10-deepen-004 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D10-deepen-004）。
2. **输入证据与上下文。** 整理「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…，按需层只给与 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 hybrid-rerank-measured-note，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」涉及的核心事实包括 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 与 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D10-deepen-004：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 实测数据与验证记录：围绕「R04 专题：混合检索与重排（上电时序）」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D10-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」的通过标准不是“能跑”，而是 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D10-deepen-004）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 重点检查 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。 反例记录（D10-deepen-004）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D10-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU… 未退化后再切换并保留回滚路径（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。 复查安排（D10-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）。

### RAG 索引与引用策略（D10-deepen-004）

```yaml
# R04 RAG 配置（D10-deepen-004）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'power-bringup' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-deepen-004） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-deepen-004） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 验收判定表：深化：R04 专题：混合检索与重排…（D10-deepen-004）

| 检查维度 | 「深化：R04 专题：混合检索与重排（上电时序…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-deepen-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-deepen-004） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D10-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-deepen-004 |

## 误区与纠正（D10-deepen-004）

1. **误区（D10-deepen-004）：** 在「深化：R04 专题：混合检索与重排（上电时序…」中把「实测数据与验证记录：围绕「R04 专题：混合检索与重排（上电时序）」补充…」当口号，没有写成可执行验收标准（D10-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D10-deepen-004）：** 处理「深化：R04 专题：混合检索与重排（上电时序…」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D10-deepen-004）；**纠正：** 为 D10-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-deepen-004）：** 撰写「深化：R04 专题：混合检索与重排（上电时序…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-deepen-004）；**纠正：** 回到 D10-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-deepen-004）：** 推进「深化：R04 专题：混合检索与重排（上电时序…」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-deepen-004）；**纠正：** 对 D10-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-deepen-004）：** 交付「深化：R04 专题：混合检索与重排（上电时序…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-deepen-004）；**纠正：** 为 D10-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D10-deepen-004）

- [ ] 已写明「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」的范围、禁止项与完成定义（D10-deepen-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）

## 延伸页面（D10-deepen-004）

- R04 基础页：[r04-004-hybrid-rerank.md](r04-004-hybrid-rerank.md)
- 同模块关联：[r04-deepen-011-errata-version-meta-boundary.md](r04-deepen-011-errata-version-meta-boundary.md)
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）

## 来源与核验日期（D10-deepen-004）

以下来源用于「深化：R04 专题：混合检索与重排（上电时序…」口径核对（记录 D10-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-004）（补充：见「深化：R04 专题：混合检索与重排（上电时序）——实测数据与验证记录」）
