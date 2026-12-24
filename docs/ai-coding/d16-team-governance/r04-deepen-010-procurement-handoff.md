---
title: "深化：电池充电项目采购与供应商评估指南——交接与知识库归档"
description: "交接与知识库归档：围绕「电池充电项目采购与供应商评估指南」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d16-team-governance/r04-010-procurement.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 电池充电项目采购与供应商评估指南——交接与知识库归档

「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D16-deepen-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：电池充电项目采购与供应商评估指…（D16-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D16-deepen-010 |
| 主题焦点 | 交接与知识库归档：围绕「电池充电项目采购与供应商评估指南」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-010 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D16-deepen-010 · 记录 D16-deepen-010 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D16-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-deepen-010 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D16-deepen-010） · 记录 D16-deepen-010 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D16-deepen-010 |

## 事实与参数记录（D16-deepen-010）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3058/4095、Vref 3300 mV 换算约 2464 mV；PWM 周期 4154 tick、占空比 846‰ 对应比较值 3514（D16-deepen-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）

## 场景拆解与适用边界：深化：电池充电项目采购与供应商评估指…（D16-deepen-010）

本页处理「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」中的具体环节——「交接与知识库归档：围绕「电池充电项目采购与供应商评估指南」补充锂电池充电与保护…」，所有建议都落到命令、表格、代码块或检查项上。

记录 D16-deepen-010 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-010）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D16-deepen-010 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3058/4095、Vref 3300 mV → 2464 mV；周期 4154 tick、占空比 846‰ → 比较值 3514；2554 mA 经 14 mΩ 检流 → 357 mV；输入 2854 token、输出 1054 token 按 0.30/1.20 美元每百万 token 估算 \$0.002121。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。

## 操作要点（8 条）（D16-deepen-010）

1. **范围与完成定义。** 在「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。记录 D16-deepen-010 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D16-deepen-010）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。本页输入标识 procurement-handoff，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D16-deepen-010：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。步骤记录 D16-deepen-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。通过标准（D16-deepen-010）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。
6. **失败模式与纠偏。** 最常见失误是把充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限当成小问题跳过，结果在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。反例记录（D16-deepen-010）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-010） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。边界记录（D16-deepen-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。复查安排（D16-deepen-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）。

### 团队规则、所有权与门禁（D16-deepen-010）

```yaml
#  团队规则示例（D16-deepen-010）
project_rules:
  agents_md:
    - "先读规格与官方来源，再改代码；一次只改一个目标"
    - "禁止提交密钥、生成二进制与越界重构"
  ownership:
    hardware_drivers: ["@firmware-owner", "@reviewer-2"]
    ci_config: ["@infra-owner"]
  gates:
    - name: build_and_test
      command: "idf.py set-target esp32s3 && idf.py build"
      on_failure: block_merge
    - name: secret_scan
      fail_on_findings: true
    - name: evidence_check
      require: [command_output, diff_summary, risk_review]
  review_sla_hours: 34
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-deepen-010） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-deepen-010 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-deepen-010 |

## 记录与判定表：深化：电池充电项目采购与供应商评估指…（D16-deepen-010）

| 检查维度 | 「深化：电池充电项目采购与供应商评估指南——交接与知识库归…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-deepen-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-deepen-010） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D16-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-deepen-010 |

## 误区与纠正（D16-deepen-010）

1. **误区（D16-deepen-010）：** 在「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」中把「交接与知识库归档：围绕「电池充电项目采购与供应商评估指南」补充…」当口号，没有写成可执行验收标准（D16-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D16-deepen-010）：** 处理「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D16-deepen-010）；**纠正：** 为 D16-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-deepen-010）：** 撰写「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-deepen-010）；**纠正：** 回到 D16-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-deepen-010）：** 推进「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-deepen-010）；**纠正：** 对 D16-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-deepen-010）：** 交付「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-deepen-010）；**纠正：** 为 D16-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D16-deepen-010）

- [ ] 已写明「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」的范围、禁止项与完成定义（D16-deepen-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）

## 相关条目（D16-deepen-010）

- 基础页：[r04-010-procurement.md](r04-010-procurement.md)
- 同模块关联：[r04-deepen-002-task-handoff-cross-tool.md](r04-deepen-002-task-handoff-cross-tool.md)（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）

## 来源与核验日期（D16-deepen-010）

以下来源用于「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」口径核对（记录 D16-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-010）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-010）（补充：见「深化：电池充电项目采购与供应商评估指南——交接与知识库归档」）

---

**上一篇**：[专题：事故复盘与改进闭环（ADC 采样校准）——版本升级与兼容性](./r04-deepen-009-incident-review-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[硬件变更签字与上板门禁：模拟前端实战——边界条件与故障注入](./r04-deepen-011-hw-signoff-boundary.md)
