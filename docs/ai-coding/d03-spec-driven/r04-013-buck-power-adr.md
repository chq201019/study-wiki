---
title: "Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南"
description: "为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 ADR 架构决策记录：方案决策、替代方案、后果与回滚；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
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

# Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南

「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D03-new-013：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景事实卡：Buck/LDO 电源树与纹波…（D03-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-new-013 |
| 主题焦点 | 为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）编写 ADR 架构决策记录：方案决策、替代方案、后果与回滚；寄存器/引脚… · 记录 D03-new-013 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-new-013 · 记录 D03-new-013 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-new-013 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-013 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-new-013） · 记录 D03-new-013 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-013 |

## 10 条具体事实（D03-new-013）

- **事实 1：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 3：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 4：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 6：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 7：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 8：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 192/4095、Vref 3300 mV 换算约 154 mV；PWM 周期 1288 tick、占空比 383‰ 对应比较值 493（D03-new-013）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）

## 场景拆解与适用边界：Buck/LDO 电源树与纹波…（D03-new-013）

「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」面向需要交付结果的读者：读完应能说清对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…、关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与如何证明结果正确。

本页 buck-power-adr 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D03-new-013）。

页面 D03-new-013 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 192/4095、Vref 3300 mV → 154 mV；周期 1288 tick、占空比 383‰ → 比较值 493；4488 mA 经 48 mΩ 检流 → 2154 mV；输入 2588 token、输出 888 token 按 0.30/1.20 美元每百万 token 估算 \$0.001842。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。

## 落地步骤要点（D03-new-013）

1. **范围与完成定义。** 在「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」开始前固定范围：对象是 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，验收以「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…」为唯一完成定义，超出部分记录到后续清单。记录 D03-new-013 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D03-new-013）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。本页输入标识 buck-power-adr，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…），再引用 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 与 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。核验口径 D03-new-013：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 落地「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D03-new-013：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D03-new-013）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。
6. **失败模式与纠偏。** 最常见失误是把反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹当成小问题跳过，结果在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。反例记录（D03-new-013）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-new-013） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。边界记录（D03-new-013）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。复查安排（D03-new-013）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）。

### 规格模板：ADR 架构决策记录（D03-new-013）

```markdown
# ADR-013：Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南（D03-new-013）
- 状态：提议 / 待评审
- 背景：Buck/LDO 电源树与纹波 需要在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040…；时序 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp…
- 后果与风险：需补上板证据；若 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-013）

| 阶段 | 「Buck/LDO 电源树与纹波 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-new-013 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-013 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-013 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-013 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-new-013 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-new-013） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-new-013） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-new-013） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-new-013） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-013） |

## 验收判定表：Buck/LDO 电源树与纹波…（D03-new-013）

| 检查维度 | 「Buck/LDO 电源树与纹波 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-013） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-013） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-013） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-new-013 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-013 |

## 失败样例（D03-new-013）

1. **误区（D03-new-013）：** 在「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」中把「为 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…」当口号，没有写成可执行验收标准（D03-new-013）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-new-013）：** 处理「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-new-013）；**纠正：** 为 D03-new-013 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-013）：** 撰写「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-013）；**纠正：** 回到 D03-new-013 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-013）：** 推进「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-013）；**纠正：** 对 D03-new-013 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-013）：** 交付「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-013）；**纠正：** 为 D03-new-013 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D03-new-013）

- [ ] 已写明「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」的范围、禁止项与完成定义（D03-new-013）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）

## 延伸页面（D03-new-013）

- 配套深化页：[r04-deepen-013-buck-power-adr-cmd-repeat.md](r04-deepen-013-buck-power-adr-cmd-repeat.md)
- 同模块关联：[r04-015-buck-power-testplan.md](r04-015-buck-power-testplan.md)（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）

## 来源与核验日期（D03-new-013）

以下来源用于「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」口径核对（记录 D03-new-013），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-013）（补充：见「Buck/LDO 电源树与纹波 ADR 架构决策记录撰写指南」）

---

**上一篇**：[PRD 规格包模板：Buck 电源树驱动规格包](./r04-012-buck-power-prd.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：Buck 电源树验收标准与追踪矩阵](./r04-014-buck-power-acceptance.md)
