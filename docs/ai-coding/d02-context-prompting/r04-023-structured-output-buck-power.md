---
title: "围绕Buck/LDO 电源树与纹波的结构化输出 schema写法"
description: "用 JSON Schema/YAML 约束字段、枚举与必填项；以 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕Buck/LDO 电源树与纹波的结构化输出 schema写法

本页处理「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」中的具体环节——「用 JSON Schema/YAML 约束字段、枚举与必填项；以 Buck/LDO 电源树与纹波…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D02-new-023：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 本页事实锚点：围绕Buck/LDO 电源树与纹波的…（D02-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D02-new-023 |
| 主题焦点 | 用 JSON Schema/YAML 约束字段、枚举与必填项；以 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）为场景… · 记录 D02-new-023 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D02-new-023 · 记录 D02-new-023 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D02-new-023 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-023 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D02-new-023） · 记录 D02-new-023 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-023 |

## 可核验事实清单（D02-new-023）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 2：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 3：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 4：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 5：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 6：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 7：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 8：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 153/4095、Vref 3300 mV 换算约 123 mV；PWM 周期 1249 tick、占空比 344‰ 对应比较值 430（D02-new-023）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）

## 场景拆解与适用边界：围绕Buck/LDO 电源树与纹波的…（D02-new-023）

「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」面向需要交付结果的读者：读完应能说清对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…、关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与如何证明结果正确。

记录 D02-new-023 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D02-new-023）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 structured-output-buck-power 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D02-new-023）。

## 核心操作要点（D02-new-023）

1. **范围与完成定义。** 在「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」开始前固定范围：对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收以「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…」为唯一完成定义，超出部分记录到后续清单。记录 D02-new-023 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D02-new-023）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。本页输入标识 structured-output-buck-power，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 核对复位值与写后读回（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。核验口径 D02-new-023：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。步骤记录 D02-new-023：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RCC / ESP32-S3 PMU /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。通过标准（D02-new-023）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹做一次故障注入，确认失败可复现且修复真实生效（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。反例记录（D02-new-023）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。边界记录（D02-new-023）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。
8. **归档复查与迁移。** 交付后写清「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」的适用边界、用 JSON Schema/YAML 约束字段、枚举与必填项；以 Buck/LDO… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D02-new-023）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）。

### 任务书五件套与预算测算：Buck 电源树（D02-new-023）

```markdown
#  任务书模板（D02-new-023）：围绕Buck/LDO 电源树与纹波的结构化输出 schema写法
## 1. 目标（单句可验收）
- 场景：用 JSON Schema/YAML 约束字段、枚举与必填项；以 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…
- 对象：STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压 / Buck/LDO 电源树与纹波；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环
- 寄存器/外设：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与…
- 手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-new-023）

| 预算项 | 估算方式 | D02-new-023 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 309 token |
| 任务书 | 五件套 + 验收命令 | 319 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 1163 token |
| 输出预算 | diff + 测试摘要 | 485 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把围绕Buck/LDO 电源树与纹波的结构化输出… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-023 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 PWR_CR1/PWR_SCR 与… | D02-new-023 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：空载/半载/满载测效率与输出纹波，逻辑分析仪抓… | 失败日志原样保留 |

## 判定矩阵与证据：围绕Buck/LDO 电源树与纹波的…（D02-new-023）

| 检查维度 | 「围绕Buck/LDO 电源树与纹波的结构化输出…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-023） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-023） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-023） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D02-new-023 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-023 |

## 失败样例（D02-new-023）

1. **误区（D02-new-023）：** 在「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」中把「用 JSON Schema/YAML 约束字段、枚举与必填项；以 Buck…」当口号，没有写成可执行验收标准（D02-new-023）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D02-new-023）：** 处理「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D02-new-023）；**纠正：** 为 D02-new-023 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-023）：** 撰写「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-new-023）；**纠正：** 回到 D02-new-023 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-023）：** 推进「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-023）；**纠正：** 对 D02-new-023 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-023）：** 交付「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-023）；**纠正：** 为 D02-new-023 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D02-new-023）

- [ ] 已写明「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」的范围、禁止项与完成定义（D02-new-023）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）

## 关联页面（D02-new-023）

- 配套深化页：[r04-deepen-023-structured-output-buck-power-template-archive.md](r04-deepen-023-structured-output-buck-power-template-archive.md)
- 同模块关联：[r04-016-few-shot-adc-sample.md](r04-016-few-shot-adc-sample.md)
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）

## 来源与核验日期（D02-new-023）

以下来源用于「围绕Buck/LDO 电源树与纹波的结构化输出…」口径核对（记录 D02-new-023），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）（补充：见「围绕Buck/LDO 电源树与纹波的结构化输出 schema写法」）

---

**上一篇**：[结构化输出 schema：PWM 死区与互补输出场景实战](./r04-022-structured-output-pwm-deadtime.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[结构化输出 schema模板：锂电池充电与保护任务单](./r04-024-structured-output-battery-charge.md)
