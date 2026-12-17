---
title: "R04 专题：混合检索与重排（上电时序）"
description: "结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r04", "知识库与 RAG", "新写", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：混合检索与重排（上电时序）

本页从工程落地角度拆解「R04 专题：混合检索与重排（上电时序）」，把「结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC /…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…。 本页记录 D10-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 本页信息卡：R04 专题：混合检索与重排…（D10-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D10-new-004 |
| 主题焦点 | 结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板… · 记录 D10-new-004 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D10-new-004 · 记录 D10-new-004 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D10-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-004 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D10-new-004） · 记录 D10-new-004 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-new-004 |

## 可核验事实清单（10 项）（D10-new-004）

- **事实 1：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 2：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 3：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 4：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 6：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 7：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 505/4095、Vref 3300 mV 换算约 406 mV；PWM 周期 1505 tick、占空比 605‰ 对应比较值 911（D10-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）

## 场景拆解与适用边界：R04 专题：混合检索与重排…（D10-new-004）

本页处理「R04 专题：混合检索与重排（上电时序）」中的具体环节——「结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR…」，所有建议都落到命令、表格、代码块或检查项上。

本页 hybrid-rerank 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D10-new-004）。

页面 D10-new-004 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 505/4095、Vref 3300 mV → 406 mV；周期 1505 tick、占空比 605‰ → 比较值 911；705 mA 经 15 mΩ 检流 → 105 mV；输入 1405 token、输出 705 token 按 0.30/1.20 美元每百万 token 估算 $0.001267。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「R04 专题：混合检索与重排（上电时序）」）。

## 关键结论与口径（D10-new-004）

1. **范围与完成定义。** 面向「R04 专题：混合检索与重排（上电时序）」，先签任务卡再动手：完成条件为 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…，禁止修改与 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D10-new-004） 无关的文件、配置与依赖。 记录 D10-new-004 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D10-new-004）。
2. **输入证据与上下文。** 为「R04 专题：混合检索与重排（上电时序）」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 hybrid-rerank，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 核对复位值与写后读回（补充：见「R04 专题：混合检索与重排（上电时序）」）。 核验口径 D10-new-004：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D10-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 专题：混合检索与重排（上电时序）」的通过标准不是“能跑”，而是 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D10-new-004）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「R04 专题：混合检索与重排（上电时序）」）。
6. **失败模式与纠偏。** 「R04 专题：混合检索与重排（上电时序）」的风险清单至少包含 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D10-new-004）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：混合检索与重排（上电时序）」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「R04 专题：混合检索与重排（上电时序）」）。 边界记录（D10-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）。
8. **归档复查与迁移。** 交付后写清「R04 专题：混合检索与重排（上电时序）」的适用边界、结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒（STM32G4 PWR… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D10-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「R04 专题：混合检索与重排（上电时序）」）。

### RAG 索引与引用策略（D10-new-004）

```yaml
# R04 RAG 配置（D10-new-004）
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

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-004） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-004） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 检查维度对照：R04 专题：混合检索与重排…（D10-new-004）

| 检查维度 | 「R04 专题：混合检索与重排（上电时序）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-004） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D10-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-004 |

## 常见误区（D10-new-004）

1. **误区（D10-new-004）：** 在「R04 专题：混合检索与重排（上电时序）」中把「结合关键词与向量召回并使用重排提升命中率；结合 上电时序与低功耗唤醒…」当口号，没有写成可执行验收标准（D10-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D10-new-004）：** 处理「R04 专题：混合检索与重排（上电时序）」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D10-new-004）；**纠正：** 为 D10-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-004）：** 撰写「R04 专题：混合检索与重排（上电时序）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-new-004）；**纠正：** 回到 D10-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-new-004）：** 推进「R04 专题：混合检索与重排（上电时序）」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-004）；**纠正：** 对 D10-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-004）：** 交付「R04 专题：混合检索与重排（上电时序）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-004）；**纠正：** 为 D10-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D10-new-004）

- [ ] 已写明「R04 专题：混合检索与重排（上电时序）」的范围、禁止项与完成定义（D10-new-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）

## 深化与延伸（D10-new-004）

- R04 配套深化页：[r04-deepen-004-hybrid-rerank-measured-note.md](r04-deepen-004-hybrid-rerank-measured-note.md)
- 同模块关联：[r04-008-abstain-no-evidence.md](r04-008-abstain-no-evidence.md)
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「R04 专题：混合检索与重排（上电时序）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：混合检索与重排（上电时序）」）

## 来源与核验日期（D10-new-004）

以下来源用于「R04 专题：混合检索与重排（上电时序）」口径核对（记录 D10-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-004）（补充：见「R04 专题：混合检索与重排（上电时序）」）
