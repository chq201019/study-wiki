---
title: "深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用"
description: "模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-018-battery-charge-adr.md"
manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用

本页处理「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」中的具体环节——「模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D03-deepen-018：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页信息卡：深化：锂电池充电与保护 ADR…（D03-deepen-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-deepen-018 |
| 主题焦点 | 模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-018 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-deepen-018 · 记录 D03-deepen-018 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-deepen-018 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-018 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-deepen-018） · 记录 D03-deepen-018 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-018 |

## 可核验事实清单（10 项）（D03-deepen-018）

- **事实 1：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 2：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 3：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 5：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 6：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 7：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 8：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 690/4095、Vref 3300 mV 换算约 556 mV；PWM 周期 1786 tick、占空比 881‰ 对应比较值 1573（D03-deepen-018）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）

## 场景拆解与适用边界：深化：锂电池充电与保护 ADR…（D03-deepen-018）

「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

本页 battery-charge-adr-template-trim 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格变更、证据链… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D03-deepen-018）。

页面 D03-deepen-018 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 690/4095、Vref 3300 mV → 556 mV；周期 1786 tick、占空比 881‰ → 比较值 1573；4986 mA 经 46 mΩ 检流 → 2293 mV；输入 3086 token、输出 486 token 按 0.30/1.20 美元每百万 token 估算 \$0.001509。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。

## 关键结论与口径（D03-deepen-018）

1. **范围与完成定义。** 把「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-deepen-018 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D03-deepen-018）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格变更、证据链… 直接相关的行号窗口。本页输入标识 battery-charge-adr-template-trim，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 核对复位值与写后读回（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。核验口径 D03-deepen-018：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」时先把模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格变更、证据链… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D03-deepen-018：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。通过标准（D03-deepen-018）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。
6. **失败模式与纠偏。** 「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」的风险清单至少包含充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D03-deepen-018）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-018） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。边界记录（D03-deepen-018）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。复查安排（D03-deepen-018）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）。

### 规格模板：ADR 架构决策记录（D03-deepen-018）

```markdown
# ADR-018：深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用（D03-deepen-018）
- 状态：模板裁剪与复用
- 背景：锂电池充电与保护 需要在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840…；时序 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流…
- 后果与风险：需补上板证据；若 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-018）

| 阶段 | 「深化：锂电池充电与保护 ADR 架构决策记录撰写指南…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-deepen-018 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-018 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-018 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-018 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-deepen-018 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-deepen-018） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-deepen-018） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-deepen-018） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-deepen-018） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-018） |

## 检查维度对照：深化：锂电池充电与保护 ADR…（D03-deepen-018）

| 检查维度 | 「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-018） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-018） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-018） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-deepen-018 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-018 |

## 失败样例（D03-deepen-018）

1. **误区（D03-deepen-018）：** 在「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪…」中把「模板裁剪与复用：围绕「锂电池充电与保护 ADR 架构决策记录撰写指南」补规格…」当口号，没有写成可执行验收标准（D03-deepen-018）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-deepen-018）：** 处理「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-deepen-018）；**纠正：** 为 D03-deepen-018 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-018）：** 撰写「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-018）；**纠正：** 回到 D03-deepen-018 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-018）：** 推进「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-018）；**纠正：** 对 D03-deepen-018 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-018）：** 交付「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-018）；**纠正：** 为 D03-deepen-018 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D03-deepen-018）

- [ ] 已写明「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」的范围、禁止项与完成定义（D03-deepen-018）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）

## 深化与延伸（D03-deepen-018）

- 基础页：[r04-018-battery-charge-adr.md](r04-018-battery-charge-adr.md)
- 同模块关联：[r04-deepen-002-adc-sample-prd-evidence-audit.md](r04-deepen-002-adc-sample-prd-evidence-audit.md)（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）

## 来源与核验日期（D03-deepen-018）

以下来源用于「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板…」口径核对（记录 D03-deepen-018），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-018）（补充：见「深化：锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用」）

---

**上一篇**：[PRD 规格包模板：电池充电驱动规格包——版本化变更日志](./r04-deepen-017-battery-charge-prd-version-log.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档](./r04-deepen-019-battery-charge-acceptance-compliance-evidence.md)
