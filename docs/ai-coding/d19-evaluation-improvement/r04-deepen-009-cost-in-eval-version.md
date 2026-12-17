---
title: "深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性"
description: "版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "深化", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d19-evaluation-improvement/r04-009-cost-in-eval.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性

围绕「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护 场景的失败证据…」。 本页记录 D19-deepen-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景事实卡：深化：R04 专题：成本调整后评测…（D19-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D19-deepen-009 |
| 主题焦点 | 版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-009 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D19-deepen-009 · 记录 D19-deepen-009 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D19-deepen-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-009 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D19-deepen-009） · 记录 D19-deepen-009 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-deepen-009 |

## 10 条具体事实（D19-deepen-009）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 111/4095、Vref 3300 mV 换算约 89 mV；PWM 周期 1111 tick、占空比 211‰ 对应比较值 234（D19-deepen-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）

## 场景拆解与适用边界：深化：R04 专题：成本调整后评测…（D19-deepen-009）

本页处理「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」中的具体环节——「版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护…」，所有建议都落到命令、表格、代码块或检查项上。

本页 cost-in-eval-version 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D19-deepen-009）。

对 cost-in-eval-version 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D19-deepen-009）。

## 落地步骤要点（D19-deepen-009）

1. **范围与完成定义。** 在「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。 记录 D19-deepen-009 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D19-deepen-009）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与 版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护… 无关的长日志先裁剪成带路径的索引。 本页输入标识 cost-in-eval-version，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 核对复位值与写后读回（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。 核验口径 D19-deepen-009：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 落地「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D19-deepen-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」的通过标准不是“能跑”，而是 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D19-deepen-009）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。
6. **失败模式与纠偏。** 重点检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。 反例记录（D19-deepen-009）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D19-deepen-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。 复查安排（D19-deepen-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）。

### 评测样例与评分表（D19-deepen-009）

```yaml
# R04 评测任务样例（D19-deepen-009）
eval_id: R04-D19-009
task: "版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充 锂电池充电与保护 场景的失败证据、对比维度…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-009） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-009 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-009 |

## 验收判定表：深化：R04 专题：成本调整后评测…（D19-deepen-009）

| 检查维度 | 「深化：R04 专题：成本调整后评测（电池充电…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-009） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D19-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-009 |

## 失败样例（D19-deepen-009）

1. **误区（D19-deepen-009）：** 在「深化：R04 专题：成本调整后评测（电池充电…」中把「版本升级与兼容性：围绕「R04 专题：成本调整后评测（电池充电）」补充…」当口号，没有写成可执行验收标准（D19-deepen-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D19-deepen-009）：** 处理「深化：R04 专题：成本调整后评测（电池充电…」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D19-deepen-009）；**纠正：** 为 D19-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-009）：** 撰写「深化：R04 专题：成本调整后评测（电池充电…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-deepen-009）；**纠正：** 回到 D19-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-009）：** 推进「深化：R04 专题：成本调整后评测（电池充电…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-009）；**纠正：** 对 D19-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-009）：** 交付「深化：R04 专题：成本调整后评测（电池充电…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-009）；**纠正：** 为 D19-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D19-deepen-009）

- [ ] 已写明「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」的范围、禁止项与完成定义（D19-deepen-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）

## 延伸页面（D19-deepen-009）

- R04 基础页：[r04-009-cost-in-eval.md](r04-009-cost-in-eval.md)
- 同模块关联：[r04-deepen-012-tool-call-eval-evidence.md](r04-deepen-012-tool-call-eval-evidence.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）

## 来源与核验日期（D19-deepen-009）

以下来源用于「深化：R04 专题：成本调整后评测（电池充电…」口径核对（记录 D19-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-009）（补充：见「深化：R04 专题：成本调整后评测（电池充电）——版本升级与兼容性」）
