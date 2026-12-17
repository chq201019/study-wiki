---
title: "深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：官方文档交叉核对流程（电池充电）」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r04", "幻觉与事实核验", "深化", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d14-hallucination-verification/r04-004-doc-cross-check.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录

用「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D14-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：R04 专题：官方文档交叉核对…（D14-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D14-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：官方文档交叉核对流程（电池充电）」补充 锂电池充电与保护 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-004 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D14-deepen-004 · 记录 D14-deepen-004 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D14-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-deepen-004 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D14-deepen-004） · 记录 D14-deepen-004 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-deepen-004 |

## 具体事实（10 项）（D14-deepen-004）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 458/4095、Vref 3300 mV 换算约 369 mV；PWM 周期 1554 tick、占空比 649‰ 对应比较值 1009（D14-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：官方文档交叉核对…（D14-deepen-004）

「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 实测数据与验证记录：围绕「R04 专题：官方文档交叉核对流程（电池充电）」补充…。若出现 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限，停止叠加补丁，回到最小复现并对照官方来源修正（doc-cross-check-measured-note）。

页面 D14-deepen-004 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 458/4095、Vref 3300 mV → 369 mV；周期 1554 tick、占空比 649‰ → 比较值 1009；4754 mA 经 14 mΩ 检流 → 665 mV；输入 2854 token、输出 254 token 按 0.30/1.20 美元每百万 token 估算 $0.001161。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。

## 关键要点（8 条）（D14-deepen-004）

1. **范围与完成定义。** 「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」的第一项约束是写清目标与禁止项：只围绕 实测数据与验证记录：围绕「R04 专题：官方文档交叉核对流程（电池充电）」补充… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D14-deepen-004 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D14-deepen-004）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。 本页输入标识 doc-cross-check-measured-note，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D14-deepen-004：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。 步骤记录 D14-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。 通过标准（D14-deepen-004）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 重点检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。 反例记录（D14-deepen-004）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。 边界记录（D14-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。 复查安排（D14-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）。

### 事实核验记录与验证阶梯（D14-deepen-004）

```yaml
# R04 事实核验记录（D14-deepen-004）
claim: "实测数据与验证记录：围绕「R04 专题：官方文档交叉核对流程（电池充电）」补充 锂电池充电与保护…"
sources:
  - name: "STM32G4 参考手册 RM0440"
    verified_at: "2026-12-16"
    version_section: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-deepen-004） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-deepen-004 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 核对矩阵：深化：R04 专题：官方文档交叉核对…（D14-deepen-004）

| 检查维度 | 「深化：R04 专题：官方文档交叉核对流程（电池充电…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-deepen-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-deepen-004） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D14-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-deepen-004 |

## 反模式提醒（D14-deepen-004）

1. **误区（D14-deepen-004）：** 在「深化：R04 专题：官方文档交叉核对流程（电池充电…」中把「实测数据与验证记录：围绕「R04 专题：官方文档交叉核对流程（电池充电…」当口号，没有写成可执行验收标准（D14-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D14-deepen-004）：** 处理「深化：R04 专题：官方文档交叉核对流程（电池充电…」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D14-deepen-004）；**纠正：** 为 D14-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-deepen-004）：** 撰写「深化：R04 专题：官方文档交叉核对流程（电池充电…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D14-deepen-004）；**纠正：** 回到 D14-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-deepen-004）：** 推进「深化：R04 专题：官方文档交叉核对流程（电池充电…」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-deepen-004）；**纠正：** 对 D14-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-deepen-004）：** 交付「深化：R04 专题：官方文档交叉核对流程（电池充电…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-deepen-004）；**纠正：** 为 D14-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D14-deepen-004）

- [ ] 已写明「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」的范围、禁止项与完成定义（D14-deepen-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）

## 延伸阅读（D14-deepen-004）

- R04 基础页：[r04-004-doc-cross-check.md](r04-004-doc-cross-check.md)
- 同模块关联：[r04-deepen-002-fake-register-cross-tool.md](r04-deepen-002-fake-register-cross-tool.md)（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）

## 来源与核验日期（D14-deepen-004）

以下来源用于「深化：R04 专题：官方文档交叉核对流程（电池充电…」口径核对（记录 D14-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）（补充：见「深化：R04 专题：官方文档交叉核对流程（电池充电）——实测数据与验证记录」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-004）
