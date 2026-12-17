---
title: "上线与回滚检查清单：电池充电 R04 实战"
description: "构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r04", "清单与模板库", "新写", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 上线与回滚检查清单：电池充电 R04 实战

「上线与回滚检查清单：电池充电 R04 实战」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D18-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景事实卡：上线与回滚检查清单：电池充电 R04…（D18-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D18-new-006 |
| 主题焦点 | 构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据 · 记录 D18-new-006 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D18-new-006 · 记录 D18-new-006 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D18-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-006 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D18-new-006） · 记录 D18-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-new-006 |

## 10 条具体事实（D18-new-006）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 579/4095、Vref 3300 mV 换算约 466 mV；PWM 周期 1771 tick、占空比 861‰ 对应比较值 1525（D18-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）

## 场景拆解与适用边界：上线与回滚检查清单：电池充电 R04…（D18-new-006）

本页处理「上线与回滚检查清单：电池充电 R04 实战」中的具体环节——「构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护（STM32G4 ADC…」，所有建议都落到命令、表格、代码块或检查项上。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护（STM32G4 ADC…。若出现 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限，停止叠加补丁，回到最小复现并对照官方来源修正（release-rollback-tpl）。

场景补充（release-rollback-tpl）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D18-new-006） 记录（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。

## 落地步骤要点（D18-new-006）

1. **范围与完成定义。** 把「上线与回滚检查清单：电池充电 R04 实战」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D18-new-006 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D18-new-006）。
2. **输入证据与上下文。** 为「上线与回滚检查清单：电池充电 R04 实战」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 release-rollback-tpl，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。 核验口径 D18-new-006：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 落地「上线与回滚检查清单：电池充电 R04 实战」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D18-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「上线与回滚检查清单：电池充电 R04 实战」的验收把 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）。 通过标准（D18-new-006）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。
6. **失败模式与纠偏。** 重点检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。 反例记录（D18-new-006）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。 边界记录（D18-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。
8. **归档复查与迁移。** 交付后写清「上线与回滚检查清单：电池充电 R04 实战」的适用边界、构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护（STM32G4 ADC… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D18-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「上线与回滚检查清单：电池充电 R04 实战」）。

### 模板与检查清单（D18-new-006）

```markdown
# R04 清单模板（D18-new-006）
- [ ] 范围与禁止项已写清：构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3…
- [ ] 对象版本已记录：STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC…
- [ ] 引脚/寄存器/时序已对照来源：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-006） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-006） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-006 |

## 验收判定表：上线与回滚检查清单：电池充电 R04…（D18-new-006）

| 检查维度 | 「上线与回滚检查清单：电池充电 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-006） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D18-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-006 |

## 常见误区（D18-new-006）

1. **误区（D18-new-006）：** 在「上线与回滚检查清单：电池充电 R04 实战」中把「构建、备份、发布、验证、观察与回滚步骤；结合 锂电池充电与保护…」当口号，没有写成可执行验收标准（D18-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D18-new-006）：** 处理「上线与回滚检查清单：电池充电 R04 实战」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D18-new-006）；**纠正：** 为 D18-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-006）：** 撰写「上线与回滚检查清单：电池充电 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-new-006）；**纠正：** 回到 D18-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-new-006）：** 推进「上线与回滚检查清单：电池充电 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-006）；**纠正：** 对 D18-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-006）：** 交付「上线与回滚检查清单：电池充电 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-006）；**纠正：** 为 D18-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D18-new-006）

- [ ] 已写明「上线与回滚检查清单：电池充电 R04 实战」的范围、禁止项与完成定义（D18-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）

## 延伸页面（D18-new-006）

- R04 配套深化页：[r04-deepen-006-release-rollback-tpl-checklist.md](r04-deepen-006-release-rollback-tpl-checklist.md)
- 同模块关联：[r04-010-prompt-counter-tpl.md](r04-010-prompt-counter-tpl.md)
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「上线与回滚检查清单：电池充电 R04 实战」）

## 来源与核验日期（D18-new-006）

以下来源用于「上线与回滚检查清单：电池充电 R04 实战」口径核对（记录 D18-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）（补充：见「上线与回滚检查清单：电池充电 R04 实战」）
