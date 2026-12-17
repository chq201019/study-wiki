---
title: "深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「上线与回滚检查清单：电池充电 R04 实战」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r04", "清单与模板库", "深化", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d18-checklists-templates/r04-006-release-rollback-tpl.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁

「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」面向需要交付结果的读者：读完应能说清对象 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…、关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节… 与如何证明结果正确。 本页记录 D18-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 事实速查表：深化：上线与回滚检查清单：电池充电…（D18-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D18-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「上线与回滚检查清单：电池充电 R04 实战」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-006 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D18-deepen-006 · 记录 D18-deepen-006 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D18-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-006 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D18-deepen-006） · 记录 D18-deepen-006 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-deepen-006 |

## 本页事实清单（D18-deepen-006）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 592/4095、Vref 3300 mV 换算约 477 mV；PWM 周期 1784 tick、占空比 874‰ 对应比较值 1559（D18-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：上线与回滚检查清单：电池充电…（D18-deepen-006）

「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

本页 release-rollback-tpl-checklist 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 检查清单与验收门禁：围绕「上线与回滚检查清单：电池充电 R04 实战」补充 锂电池充电与保护… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D18-deepen-006）。

对 release-rollback-tpl-checklist 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D18-deepen-006）。

## 实践要点速览（D18-deepen-006）

1. **范围与完成定义。** 在「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。 记录 D18-deepen-006 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D18-deepen-006）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与 检查清单与验收门禁：围绕「上线与回滚检查清单：电池充电 R04 实战」补充 锂电池充电与保护… 无关的长日志先裁剪成带路径的索引。 本页输入标识 release-rollback-tpl-checklist，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…），再引用 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。 核验口径 D18-deepen-006：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。 步骤记录 D18-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。 通过标准（D18-deepen-006）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 重点检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。 反例记录（D18-deepen-006）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。 边界记录（D18-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。 复查安排（D18-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）。

### 模板与检查清单（D18-deepen-006）

```markdown
# R04 清单模板（D18-deepen-006）
- [ ] 范围与禁止项已写清：检查清单与验收门禁：围绕「上线与回滚检查清单：电池充电 R04 实战」补充 锂电池充电与保护 场景的失败证据、对比维度…
- [ ] 对象版本已记录：STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC…
- [ ] 引脚/寄存器/时序已对照来源：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-006） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-006） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-006 |

## 证据与判定表：深化：上线与回滚检查清单：电池充电…（D18-deepen-006）

| 检查维度 | 「深化：上线与回滚检查清单：电池充电 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-006） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D18-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-006 |

## 易错点对照（D18-deepen-006）

1. **误区（D18-deepen-006）：** 在「深化：上线与回滚检查清单：电池充电 R04…」中把「检查清单与验收门禁：围绕「上线与回滚检查清单：电池充电 R04 实战」补充…」当口号，没有写成可执行验收标准（D18-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D18-deepen-006）：** 处理「深化：上线与回滚检查清单：电池充电 R04…」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D18-deepen-006）；**纠正：** 为 D18-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-006）：** 撰写「深化：上线与回滚检查清单：电池充电 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-deepen-006）；**纠正：** 回到 D18-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-deepen-006）：** 推进「深化：上线与回滚检查清单：电池充电 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-006）；**纠正：** 对 D18-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-006）：** 交付「深化：上线与回滚检查清单：电池充电 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-006）；**纠正：** 为 D18-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D18-deepen-006）

- [ ] 已写明「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」的范围、禁止项与完成定义（D18-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）

## 相关页面（D18-deepen-006）

- R04 基础页：[r04-006-release-rollback-tpl.md](r04-006-release-rollback-tpl.md)
- 同模块关联：[r04-deepen-005-debug-repro-tpl-template.md](r04-deepen-005-debug-repro-tpl-template.md)（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D18-deepen-006）

以下来源用于「深化：上线与回滚检查清单：电池充电 R04…」口径核对（记录 D18-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-006）（补充：见「深化：上线与回滚检查清单：电池充电 R04 实战——检查清单与验收门禁」）
