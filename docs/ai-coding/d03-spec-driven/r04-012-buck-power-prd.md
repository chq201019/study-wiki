---
title: "PRD 规格包模板：Buck 电源树驱动规格包"
description: "为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 PRD 规格包：背景目标、非目标、范围、约束与风险；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PRD 规格包模板：Buck 电源树驱动规格包

本页从工程落地角度拆解「PRD 规格包模板：Buck 电源树驱动规格包」，把「为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU /…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。本页记录 D03-new-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 本页信息卡：PRD 规格包模板：Buck…（D03-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-new-012 |
| 主题焦点 | 为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 PRD 规格包：背景目标、非目标、范围、约束与风险；寄存器/引脚… · 记录 D03-new-012 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-new-012 · 记录 D03-new-012 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-012 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-new-012） · 记录 D03-new-012 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-012 |

## 可核验事实清单（10 项）（D03-new-012）

- **事实 1：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 2：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 3：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 4：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 5：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 6：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 7：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 8：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 95/4095、Vref 3300 mV 换算约 76 mV；PWM 周期 1191 tick、占空比 286‰ 对应比较值 341（D03-new-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）

## 场景拆解与适用边界：PRD 规格包模板：Buck…（D03-new-012）

这是一页可以照着执行的「PRD 规格包模板：Buck 电源树驱动规格包」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

从风险控制看，反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。

对 buck-power-prd 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-new-012）。

## 关键结论与口径（D03-new-012）

1. **范围与完成定义。** 在「PRD 规格包模板：Buck 电源树驱动规格包」开始前固定范围：对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收以「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…」为唯一完成定义，超出部分记录到后续清单。记录 D03-new-012 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D03-new-012）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的版本过滤；与为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3… 无关的长日志先裁剪成带路径的索引（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。本页输入标识 buck-power-prd，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…），再引用 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 与 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。核验口径 D03-new-012：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 落地「PRD 规格包模板：Buck 电源树驱动规格包」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D03-new-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「PRD 规格包模板：Buck 电源树驱动规格包」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D03-new-012）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。
6. **失败模式与纠偏。** 最常见失误是把反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。反例记录（D03-new-012）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-new-012） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。边界记录（D03-new-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。
8. **归档复查与迁移。** 交付后写清「PRD 规格包模板：Buck 电源树驱动规格包」的适用边界、为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D03-new-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）。

### 规格模板：PRD 规格包（D03-new-012）

```markdown
# PRD 规格包（D03-new-012）：PRD 规格包模板：Buck 电源树驱动规格包
## 背景与目标
- 目标：Buck/LDO 电源树与纹波 在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压 上可重复验证
- 非目标：不修改与「为 Buck/LDO 电源树与纹波（STM32G4 PWR…」无关的模块
## 需求与事实
- 引脚/电气：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…
- 寄存器/外设：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF…
- 手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…
- 时序：开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50…
## 约束、风险与范围
- 只改允许目录；风险清单：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹
- 数据与权限：不外发固件与密钥，不可逆操作人工确认
## 验收与交付
- 主验证命令 `idf.py set-target esp32s3 && idf.py build`；证据：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-012）

| 阶段 | 「PRD 规格包模板：Buck 电源树驱动规格包」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-new-012 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-012 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-012 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-012 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-new-012 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-new-012） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-new-012） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-new-012） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-new-012） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-012） |

## 检查维度对照：PRD 规格包模板：Buck…（D03-new-012）

| 检查维度 | 「PRD 规格包模板：Buck 电源树驱动规格包」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-012） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-012 |

## 易错点对照（D03-new-012）

1. **误区（D03-new-012）：** 在「PRD 规格包模板：Buck 电源树驱动规格包」中把「为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…」当口号，没有写成可执行验收标准（D03-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-new-012）：** 处理「PRD 规格包模板：Buck 电源树驱动规格包」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-new-012）；**纠正：** 为 D03-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-012）：** 撰写「PRD 规格包模板：Buck 电源树驱动规格包」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-012）；**纠正：** 回到 D03-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-012）：** 推进「PRD 规格包模板：Buck 电源树驱动规格包」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-012）；**纠正：** 对 D03-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-012）：** 交付「PRD 规格包模板：Buck 电源树驱动规格包」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-012）；**纠正：** 为 D03-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-new-012）

- [ ] 已写明「PRD 规格包模板：Buck 电源树驱动规格包」的范围、禁止项与完成定义（D03-new-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）

## 深化与延伸（D03-new-012）

- 配套深化页：[r04-deepen-012-buck-power-prd-reg-source.md](r04-deepen-012-buck-power-prd-reg-source.md)
- 同模块关联：[r04-011-buck-power-contract.md](r04-011-buck-power-contract.md)（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）

## 来源与核验日期（D03-new-012）

以下来源用于「PRD 规格包模板：Buck 电源树驱动规格包」口径核对（记录 D03-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）（补充：见「PRD 规格包模板：Buck 电源树驱动规格包」）

---

**上一篇**：[Buck/LDO 电源树与纹波接口契约规格：规格与验收](./r04-011-buck-power-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南](./r04-013-buck-power-adr.md)
