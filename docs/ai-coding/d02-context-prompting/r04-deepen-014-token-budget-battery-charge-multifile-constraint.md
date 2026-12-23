---
title: "深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束"
description: "多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出锂电池充电与保护场景的对比表、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r04-014-token-budget-battery-charge.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束

本页处理「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」中的具体环节——「多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出锂电池充电与保护…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D02-deepen-014：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景事实卡：深化：从token 预算测算到电池充…（D02-deepen-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D02-deepen-014 |
| 主题焦点 | 多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出锂电池充电与保护场景的对比表、模板、反例与验收证据 · 记录 D02-deepen-014 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D02-deepen-014 · 记录 D02-deepen-014 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D02-deepen-014 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-014 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D02-deepen-014） · 记录 D02-deepen-014 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-014 |

## 10 条具体事实（D02-deepen-014）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 2：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 3：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 4：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 5：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 6：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 7：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 8：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3389/4095、Vref 3300 mV 换算约 2731 mV；PWM 周期 4389 tick、占空比 285‰ 对应比较值 1251（D02-deepen-014）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）

## 场景拆解与适用边界：深化：从token 预算测算到电池充…（D02-deepen-014）

本页从工程落地角度拆解「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」，把「多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC /…。

本页 token-budget-battery-charge-multifile-constraint 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D02-deepen-014）。

若本页 token-budget-battery-charge-multifile-constraint 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D02-deepen-014 中写明旧结论、新结论与复查日期。

## 落地步骤要点（D02-deepen-014）

1. **范围与完成定义。** 处理「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」时先把完成定义落成可执行条件：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；改动范围限定在锂电池充电与保护的规格、实现、测试与验收证据（D02-deepen-014），不顺手重构无关模块。记录 D02-deepen-014 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D02-deepen-014）。
2. **输入证据与上下文。** 为「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 token-budget-battery-charge-multifile-constraint，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D02-deepen-014：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D02-deepen-014：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。通过标准（D02-deepen-014）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。
6. **失败模式与纠偏。** 「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」的风险清单至少包含充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D02-deepen-014）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。边界记录（D02-deepen-014）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。复查安排（D02-deepen-014）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）。

### 任务书五件套与预算测算：电池充电（D02-deepen-014）

```markdown
#  任务书模板（D02-deepen-014）：深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束
## 1. 目标（单句可验收）
- 场景：多文件变更约束：围绕「从token 预算测算到电池充电验收：锂电池充电与保护示例」给出 锂电池充电与保护 场景的对比表、模板…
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

### 上下文预算与反例对照（D02-deepen-014）

| 预算项 | 估算方式 | D02-deepen-014 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 289 token |
| 任务书 | 五件套 + 验收命令 | 359 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 903 token |
| 输出预算 | diff + 测试摘要 | 505 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把深化：从token 预算测算到电池充电验收… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-deepen-014 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：ADC 采样与阈值比较、I2C/SMBus 充电 IC… | D02-deepen-014 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路… | 失败日志原样保留 |

## 验收判定表：深化：从token 预算测算到电池充…（D02-deepen-014）

| 检查维度 | 「深化：从token 预算测算到电池充电验收…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-014） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-014） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-014） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D02-deepen-014 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-014 |

## 误区与纠正（D02-deepen-014）

1. **误区（D02-deepen-014）：** 在「深化：从token 预算测算到电池充电验收…」中把「多文件变更约束：围绕「从token 预算测算到电池充电验收…」当口号，没有写成可执行验收标准（D02-deepen-014）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D02-deepen-014）：** 处理「深化：从token 预算测算到电池充电验收…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D02-deepen-014）；**纠正：** 为 D02-deepen-014 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-014）：** 撰写「深化：从token 预算测算到电池充电验收…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-deepen-014）；**纠正：** 回到 D02-deepen-014 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-deepen-014）：** 推进「深化：从token 预算测算到电池充电验收…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-014）；**纠正：** 对 D02-deepen-014 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-014）：** 交付「深化：从token 预算测算到电池充电验收…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-014）；**纠正：** 为 D02-deepen-014 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D02-deepen-014）

- [ ] 已写明「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变…」的范围、禁止项与完成定义（D02-deepen-014）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）

## 延伸页面（D02-deepen-014）

- 基础页：[r04-014-token-budget-battery-charge.md](r04-014-token-budget-battery-charge.md)
- 同模块关联：[r04-deepen-002-task-brief-pwm-deadtime-ab-test.md](r04-deepen-002-task-brief-pwm-deadtime-ab-test.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）

## 来源与核验日期（D02-deepen-014）

以下来源用于「深化：从token 预算测算到电池充电验收…」口径核对（记录 D02-deepen-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）（补充：见「深化：从token 预算测算到电池充电验收：锂电池充电与保护示例——多文件变更约束」）

---

**上一篇**：[Buck/LDO 电源树与纹波场景的token 预算测算核对表——跨工具提示差异](./r04-deepen-013-token-budget-buck-power-tool-prompt-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[token 预算测算：电机编码器与速度环场景实战——冷启动澄清问题](./r04-deepen-015-token-budget-motor-encoder-clarify-coldstart.md)
