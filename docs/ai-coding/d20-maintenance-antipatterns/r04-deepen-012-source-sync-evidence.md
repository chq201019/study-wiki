---
title: "深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性"
description: "证据链与可追溯性：围绕「锂电池充电与保护场景下的文档来源同步与去重」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d20", "维护与误区", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d20-maintenance-antipatterns/r04-012-source-sync.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性

本页从工程落地角度拆解「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」，把「证据链与可追溯性：围绕「锂电池充电与保护场景下的文档来源同步与去重」补充锂电池充电与保护…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…。本页记录 D20-deepen-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 事实速查表：深化：锂电池充电与保护场景下的文档来…（D20-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D20-deepen-012 |
| 主题焦点 | 证据链与可追溯性：围绕「锂电池充电与保护场景下的文档来源同步与去重」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D20-deepen-012 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D20-deepen-012 · 记录 D20-deepen-012 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D20-deepen-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D20-deepen-012 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D20-deepen-012） · 记录 D20-deepen-012 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D20-deepen-012 |

## 本页事实清单（D20-deepen-012）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1411/4095、Vref 3300 mV 换算约 1137 mV；PWM 周期 2411 tick、占空比 710‰ 对应比较值 1712（D20-deepen-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）

## 场景拆解与适用边界：深化：锂电池充电与保护场景下的文档来…（D20-deepen-012）

本页处理「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」中的具体环节——「证据链与可追溯性：围绕「锂电池充电与保护场景下的文档来源同步与去重」补充锂电池充电与保护…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理证据链与可追溯性：围绕「锂电池充电与保护场景下的文档来源同步与去重」补充锂电池充电与保护…。若出现充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限，停止叠加补丁，回到最小复现并对照官方来源修正（source-sync-evidence）。

对 source-sync-evidence 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D20-deepen-012）。

## 实践要点速览（D20-deepen-012）

1. **范围与完成定义。** 面向「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」，先签任务卡再动手：完成条件为完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…，禁止修改与锂电池充电与保护的规格、实现、测试与验收证据（D20-deepen-012） 无关的文件、配置与依赖。记录 D20-deepen-012 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D20-deepen-012）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。本页输入标识 source-sync-evidence，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D20-deepen-012：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 落地「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D20-deepen-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。通过标准（D20-deepen-012）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。反例记录（D20-deepen-012）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。边界记录（D20-deepen-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。复查安排（D20-deepen-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）。

### 维护巡检与反模式记录（D20-deepen-012）

```python
#  维护/巡检脚本骨架（D20-deepen-012）
import json
RECORD = {
    "page": "d20-maintenance-antipatterns/r04-deepen-012-source-sync-evidence.md",
    "verified_at": "2026-12-16",
    "applicable_version": "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF…",
    "source": "https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf",
    "recheck_items": ["定价/许可", "API/命令", "链接状态", "示例可运行"],
    "owner": "docs-maintainer",
    "next_review": "2027-01-16"
}
print(json.dumps(RECORD, ensure_ascii=False))
```

| 易变项 | 常见过时表现 | 巡检动作 | 记录（D20-deepen-012） |
| --- | --- | --- | --- |
| 工具价格/额度 | 旧套餐或旧单价 | 回到官方定价页核对 | 记录 D20-deepen-012 |
| 模型/API | 弃用模型或旧参数 | 查官方 changelog 并跑样例 | 更新核验日期 |
| 链接/来源 | 404 或重定向 | 自动巡检+替换官方新地址 | 保留修订记录 |
| 整页套路 | 跨页复用同一段空话 | 补独有示例与反例 | 记录 D20-deepen-012 |

## 证据与判定表：深化：锂电池充电与保护场景下的文档来…（D20-deepen-012）

| 检查维度 | 「深化：锂电池充电与保护场景下的文档来源同步与去重——证据…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D20-deepen-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D20-deepen-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D20-deepen-012） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D20-deepen-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D20-deepen-012 |

## 失败样例（D20-deepen-012）

1. **误区（D20-deepen-012）：** 在「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追…」中把「证据链与可追溯性：围绕「锂电池充电与保护场景下的文档来源同步与去重」补充…」当口号，没有写成可执行验收标准（D20-deepen-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D20-deepen-012）：** 处理「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D20-deepen-012）；**纠正：** 为 D20-deepen-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D20-deepen-012）：** 撰写「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D20-deepen-012）；**纠正：** 回到 D20-deepen-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D20-deepen-012）：** 推进「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追…」时放任范围扩张、密钥进入上下文或无关文件被改写（D20-deepen-012）；**纠正：** 对 D20-deepen-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D20-deepen-012）：** 交付「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D20-deepen-012）；**纠正：** 为 D20-deepen-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D20-deepen-012）

- [ ] 已写明「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」的范围、禁止项与完成定义（D20-deepen-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）

## 相关页面（D20-deepen-012）

- 基础页：[r04-012-source-sync.md](r04-012-source-sync.md)
- 同模块关联：[r04-deepen-004-changelog-page-measured-note.md](r04-deepen-004-changelog-page-measured-note.md)
- 跨模块阅读 D03：[r04-001-adc-sample-contract.md](../d03-spec-driven/r04-001-adc-sample-contract.md)（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）

## 来源与核验日期（D20-deepen-012）

以下来源用于「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与…」口径核对（记录 D20-deepen-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D20-deepen-012）（补充：见「深化：锂电池充电与保护场景下的文档来源同步与去重——证据链与可追溯性」）

---

**上一篇**：[版本矩阵与兼容表维护：ADC 采样校准实战——边界条件与故障注入](./r04-deepen-011-version-matrix-doc-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[易变信息巡查：OTA 升级实战](./r05-001-volatile-info-patrol.md)
