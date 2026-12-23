---
title: "锂电池充电与保护场景下的原理图网络名与 BOM 检索"
description: "为原理图页、网络名和 BOM 建立可引用索引；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护场景下的原理图网络名与 BOM 检索

这是一页可以照着执行的「锂电池充电与保护场景下的原理图网络名与 BOM 检索」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D10-new-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 事实速查表：锂电池充电与保护场景下的原理图网络名…（D10-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D10-new-012 |
| 主题焦点 | 为原理图页、网络名和 BOM 建立可引用索引；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据 · 记录 D10-new-012 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D10-new-012 · 记录 D10-new-012 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D10-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-012 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D10-new-012） · 记录 D10-new-012 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-new-012 |

## 本页事实清单（D10-new-012）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1281/4095、Vref 3300 mV 换算约 1032 mV；PWM 周期 2281 tick、占空比 580‰ 对应比较值 1323（D10-new-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）

## 场景拆解与适用边界：锂电池充电与保护场景下的原理图网络名…（D10-new-012）

用「锂电池充电与保护场景下的原理图网络名与 BOM 检索」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理为原理图页、网络名和 BOM 建立可引用索引；结合锂电池充电与保护（STM32G4 ADC…。若出现充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限，停止叠加补丁，回到最小复现并对照官方来源修正（schematic-net-rag）。

对 schematic-net-rag 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D10-new-012）。

## 实践要点速览（D10-new-012）

1. **范围与完成定义。** 在「锂电池充电与保护场景下的原理图网络名与 BOM 检索」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。记录 D10-new-012 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D10-new-012）。
2. **输入证据与上下文。** 整理「锂电池充电与保护场景下的原理图网络名与 BOM 检索」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…，按需层只给与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 schematic-net-rag，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「锂电池充电与保护场景下的原理图网络名与 BOM 检索」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D10-new-012：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与为原理图页、网络名和 BOM 建立可引用索引；结合锂电池充电与保护（STM32G4 ADC… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D10-new-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「锂电池充电与保护场景下的原理图网络名与 BOM 检索」的通过标准不是“能跑”，而是完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D10-new-012）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。
6. **失败模式与纠偏。** 重点检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。反例记录（D10-new-012）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。边界记录（D10-new-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。复查安排（D10-new-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）。

### RAG 索引与引用策略（D10-new-012）

```yaml
#  RAG 配置（D10-new-012）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'battery-charge' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-012） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-012） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 证据与判定表：锂电池充电与保护场景下的原理图网络名…（D10-new-012）

| 检查维度 | 「锂电池充电与保护场景下的原理图网络名与 BOM 检索」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-012） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D10-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-012 |

## 易错点对照（D10-new-012）

1. **误区（D10-new-012）：** 在「锂电池充电与保护场景下的原理图网络名与 BOM 检索」中把「为原理图页、网络名和 BOM 建立可引用索引；结合锂电池充电与保护…」当口号，没有写成可执行验收标准（D10-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D10-new-012）：** 处理「锂电池充电与保护场景下的原理图网络名与 BOM 检索」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D10-new-012）；**纠正：** 为 D10-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-012）：** 撰写「锂电池充电与保护场景下的原理图网络名与 BOM 检索」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-new-012）；**纠正：** 回到 D10-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-new-012）：** 推进「锂电池充电与保护场景下的原理图网络名与 BOM 检索」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-012）；**纠正：** 对 D10-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-012）：** 交付「锂电池充电与保护场景下的原理图网络名与 BOM 检索」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-012）；**纠正：** 为 D10-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D10-new-012）

- [ ] 已写明「锂电池充电与保护场景下的原理图网络名与 BOM 检索」的范围、禁止项与完成定义（D10-new-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）

## 相关页面（D10-new-012）

- 配套深化页：[r04-deepen-012-schematic-net-rag-evidence.md](r04-deepen-012-schematic-net-rag-evidence.md)
- 同模块关联：[r04-009-rag-eval-set.md](r04-009-rag-eval-set.md)（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）

## 来源与核验日期（D10-new-012）

以下来源用于「锂电池充电与保护场景下的原理图网络名与 BOM 检索」口径核对（记录 D10-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-012）（补充：见「锂电池充电与保护场景下的原理图网络名与 BOM 检索」）

---

**上一篇**：[勘误表与版本元数据管理：ADC 采样校准实战](./r04-011-errata-version-meta.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[切分策略与代码围栏保护：ADC 采样校准实战——失败案例与反例复盘](./r04-deepen-001-chunking-code-fence-failure.md)
