---
title: "深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理"
description: "上下文污染清理：围绕「few-shot 与反例对照——面向锂电池充电与保护的可验收写法」给出锂电池充电与保护场景的对比表、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r04-019-few-shot-battery-charge.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理

本页处理「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」中的具体环节——「上下文污染清理：围绕「few-shot 与反例对照——面向锂电池充电与保护的可验收写法」给出…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D02-deepen-019：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 事实速查表：深化：few-shot 与反例对照—…（D02-deepen-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D02-deepen-019 |
| 主题焦点 | 上下文污染清理：围绕「few-shot 与反例对照——面向锂电池充电与保护的可验收写法」给出锂电池充电与保护场景的对比表、模板、反例与验收证据 · 记录 D02-deepen-019 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D02-deepen-019 · 记录 D02-deepen-019 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D02-deepen-019 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-019 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D02-deepen-019） · 记录 D02-deepen-019 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-019 |

## 本页事实清单（D02-deepen-019）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3874/4095、Vref 3300 mV 换算约 3121 mV；PWM 周期 4874 tick、占空比 770‰ 对应比较值 3753（D02-deepen-019）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）

## 场景拆解与适用边界：深化：few-shot 与反例对照—…（D02-deepen-019）

「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

本页 few-shot-battery-charge-context-pollution 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及上下文污染清理：围绕「few-shot 与反例对照——面向锂电池充电与保护的可验收写法」给出… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D02-deepen-019）。

对 few-shot-battery-charge-context-pollution 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D02-deepen-019）。

## 实践要点速览（D02-deepen-019）

1. **范围与完成定义。** 处理「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」时先把完成定义落成可执行条件：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；改动范围限定在锂电池充电与保护的规格、实现、测试与验收证据（D02-deepen-019），不顺手重构无关模块。记录 D02-deepen-019 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D02-deepen-019）。
2. **输入证据与上下文。** 整理「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…，按需层只给与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 few-shot-battery-charge-context-pollution，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D02-deepen-019：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。步骤记录 D02-deepen-019：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。通过标准（D02-deepen-019）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。
6. **失败模式与纠偏。** 重点检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。反例记录（D02-deepen-019）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。边界记录（D02-deepen-019）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。复查安排（D02-deepen-019）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）。

### 任务书五件套与预算测算：电池充电（D02-deepen-019）

```markdown
#  任务书模板（D02-deepen-019）：深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染…
## 1. 目标（单句可验收）
- 场景：上下文污染清理：围绕「few-shot 与反例对照——面向锂电池充电与保护的可验收写法」给出 锂电池充电与保护 场景的对比表、模板…
- 对象：STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC / 锂电池充电与保护；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器
- 寄存器/外设：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置
- 手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-deepen-019）

| 预算项 | 估算方式 | D02-deepen-019 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 294 token |
| 任务书 | 五件套 + 验收命令 | 304 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 938 token |
| 输出预算 | diff + 测试摘要 | 530 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把深化：few-shot 与反例对照——面向锂电池… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-deepen-019 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：ADC 采样与阈值比较、I2C/SMBus 充电 IC… | D02-deepen-019 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路… | 失败日志原样保留 |

## 证据与判定表：深化：few-shot 与反例对照—…（D02-deepen-019）

| 检查维度 | 「深化：few-shot 与反例对照——面向锂电池充电与保…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-019） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-019） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-019） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D02-deepen-019 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-019 |

## 反模式提醒（D02-deepen-019）

1. **误区（D02-deepen-019）：** 在「深化：few-shot 与反例对照——面向锂电池充电与保护的可验…」中把「上下文污染清理：围绕「few-shot 与反例对照——面向锂电池充电与保护的…」当口号，没有写成可执行验收标准（D02-deepen-019）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D02-deepen-019）：** 处理「深化：few-shot 与反例对照——面向锂电池充电与保护的可验…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D02-deepen-019）；**纠正：** 为 D02-deepen-019 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-019）：** 撰写「深化：few-shot 与反例对照——面向锂电池充电与保护的可验…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-deepen-019）；**纠正：** 回到 D02-deepen-019 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-deepen-019）：** 推进「深化：few-shot 与反例对照——面向锂电池充电与保护的可验…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-019）；**纠正：** 对 D02-deepen-019 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-019）：** 交付「深化：few-shot 与反例对照——面向锂电池充电与保护的可验…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-019）；**纠正：** 为 D02-deepen-019 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D02-deepen-019）

- [ ] 已写明「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上…」的范围、禁止项与完成定义（D02-deepen-019）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）

## 相关页面（D02-deepen-019）

- 基础页：[r04-019-few-shot-battery-charge.md](r04-019-few-shot-battery-charge.md)
- 同模块关联：[r04-deepen-017-few-shot-pwm-deadtime-diff-format.md](r04-deepen-017-few-shot-pwm-deadtime-diff-format.md)（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）

## 来源与核验日期（D02-deepen-019）

以下来源用于「深化：few-shot 与反例对照——面向锂电池充电与保护的…」口径核对（记录 D02-deepen-019），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-019）（补充：见「深化：few-shot 与反例对照——面向锂电池充电与保护的可验收写法——上下文污染清理」）

---

**上一篇**：[Buck/LDO 电源树与纹波项目如何做few-shot 与反例对照——验收命令前置](./r04-deepen-018-few-shot-buck-power-accept-first.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电机编码器与速度环场景的few-shot 与反例对照核对表——长日志裁剪策略](./r04-deepen-020-few-shot-motor-encoder-log-trim.md)
