---
title: "深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复"
description: "schema 解析修复：围绕「围绕锂电池充电与保护的上下文分层与压缩写法」给出锂电池充电与保护场景的对比表、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r04-009-context-budget-battery-charge.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复

「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D02-deepen-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 事实速查表：深化：围绕锂电池充电与保护的上下文分…（D02-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D02-deepen-009 |
| 主题焦点 | schema 解析修复：围绕「围绕锂电池充电与保护的上下文分层与压缩写法」给出锂电池充电与保护场景的对比表、模板、反例与验收证据 · 记录 D02-deepen-009 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D02-deepen-009 · 记录 D02-deepen-009 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D02-deepen-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-009 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D02-deepen-009） · 记录 D02-deepen-009 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-009 |

## 本页事实清单（D02-deepen-009）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2904/4095、Vref 3300 mV 换算约 2340 mV；PWM 周期 3904 tick、占空比 601‰ 对应比较值 2346（D02-deepen-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）

## 场景拆解与适用边界：深化：围绕锂电池充电与保护的上下文分…（D02-deepen-009）

把「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

从风险控制看，充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。

对 context-budget-battery-charge-schema-repair 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D02-deepen-009）。

## 实践要点速览（D02-deepen-009）

1. **范围与完成定义。** 把「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D02-deepen-009 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D02-deepen-009）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。本页输入标识 context-budget-battery-charge-schema-repair，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。核验口径 D02-deepen-009：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。步骤记录 D02-deepen-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。通过标准（D02-deepen-009）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。
6. **失败模式与纠偏。** 最常见失误是把充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限当成小问题跳过，结果在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。反例记录（D02-deepen-009）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D02-deepen-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。复查安排（D02-deepen-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）。

### 任务书五件套与预算测算：电池充电（D02-deepen-009）

```markdown
#  任务书模板（D02-deepen-009）：深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复
## 1. 目标（单句可验收）
- 场景：schema 解析修复：围绕「围绕锂电池充电与保护的上下文分层与压缩写法」给出 锂电池充电与保护 场景的对比表、模板、反例与验收证据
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

### 上下文预算与反例对照（D02-deepen-009）

| 预算项 | 估算方式 | D02-deepen-009 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 284 token |
| 任务书 | 五件套 + 验收命令 | 324 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 868 token |
| 输出预算 | diff + 测试摘要 | 480 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把深化：围绕锂电池充电与保护的上下文分层与压缩写法… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-deepen-009 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：ADC 采样与阈值比较、I2C/SMBus 充电 IC… | D02-deepen-009 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路… | 失败日志原样保留 |

## 证据与判定表：深化：围绕锂电池充电与保护的上下文分…（D02-deepen-009）

| 检查维度 | 「深化：围绕锂电池充电与保护的上下文分层与压缩写法——sc…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-009） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D02-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-009 |

## 易错点对照（D02-deepen-009）

1. **误区（D02-deepen-009）：** 在「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema…」中把「schema 解析修复：围绕「围绕锂电池充电与保护的上下文分层与压缩写法」给…」当口号，没有写成可执行验收标准（D02-deepen-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D02-deepen-009）：** 处理「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D02-deepen-009）；**纠正：** 为 D02-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-009）：** 撰写「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-deepen-009）；**纠正：** 回到 D02-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-deepen-009）：** 推进「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-009）；**纠正：** 对 D02-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-009）：** 交付「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-009）；**纠正：** 为 D02-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D02-deepen-009）

- [ ] 已写明「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」的范围、禁止项与完成定义（D02-deepen-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）

## 相关页面（D02-deepen-009）

- 基础页：[r04-009-context-budget-battery-charge.md](r04-009-context-budget-battery-charge.md)
- 同模块关联：[r04-deepen-010-context-budget-motor-encoder-resume-drill.md](r04-deepen-010-context-budget-motor-encoder-resume-drill.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）

## 来源与核验日期（D02-deepen-009）

以下来源用于「深化：围绕锂电池充电与保护的上下文分层与压缩写法——sche…」口径核对（记录 D02-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-009）（补充：见「深化：围绕锂电池充电与保护的上下文分层与压缩写法——schema 解析修复」）

---

**上一篇**：[上下文分层与压缩：Buck/LDO 电源树与纹波场景实战——few-shot 取舍](./r04-deepen-008-context-budget-buck-power-fewshot-trim.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[上下文分层与压缩模板：电机编码器与速度环任务单——会话恢复演练](./r04-deepen-010-context-budget-motor-encoder-resume-drill.md)
