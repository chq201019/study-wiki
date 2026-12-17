---
title: "深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对"
description: "引脚复用冲突核对：围绕「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」补规格变更、证据链、追踪矩阵与反例（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r04", "规格驱动开发", "深化", "buck-power"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d03-spec-driven/r04-011-buck-power-contract.md"
manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对

「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D03-deepen-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 本页信息卡：深化：Buck/LDO 电源树与纹波…（D03-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D03-deepen-011 |
| 主题焦点 | 引脚复用冲突核对：围绕「Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-011 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D03-deepen-011 · 记录 D03-deepen-011 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D03-deepen-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-011 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D03-deepen-011） · 记录 D03-deepen-011 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-011 |

## 可核验事实清单（10 项）（D03-deepen-011）

- **事实 1：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 2：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 4：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 5：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 6：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 7：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 8：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 11/4095、Vref 3300 mV 换算约 8 mV；PWM 周期 1107 tick、占空比 202‰ 对应比较值 224（D03-deepen-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）

## 场景拆解与适用边界：深化：Buck/LDO 电源树与纹波…（D03-deepen-011）

围绕「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「引脚复用冲突核对：围绕「Buck/LDO 电源树与纹波 接口契约规格：R04…」。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。对 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 而言，特别要检查 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。

对 buck-power-contract-pin-conflict 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-deepen-011）。

## 关键结论与口径（D03-deepen-011）

1. **范围与完成定义。** 面向「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」，先签任务卡再动手：完成条件为 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…，禁止修改与 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D03-deepen-011） 无关的文件、配置与依赖。 记录 D03-deepen-011 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波 的规格、实现、测试与验收证据（D03-deepen-011）。
2. **输入证据与上下文。** 为「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 buck-power-contract-pin-conflict，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D03-deepen-011：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 引脚复用冲突核对：围绕「Buck/LDO 电源树与纹波 接口契约规格：R04… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D03-deepen-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」的通过标准不是“能跑”，而是 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D03-deepen-011）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。
6. **失败模式与纠偏。** 重点检查 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。 反例记录（D03-deepen-011）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D03-deepen-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。 复查安排（D03-deepen-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）。

### 规格模板：接口契约规格（D03-deepen-011）

```yaml
# R04 接口契约（D03-deepen-011）：深化：Buck/LDO 电源树与纹波 接口契约规格：R04…
spec_id: R04-D03-011
interface:
  chip: "STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压"
  pins: "VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET…"
  registers: "STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…"
  manual_ref: "STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…"
  timing: "开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件…"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_RANGE, E_HW_FAULT]
    retry: 3
acceptance:
  - id: AC-255
    given: "目标板与 SDK/手册版本已记录在 D03-deepen-011"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…"
  - id: AC-256
    given: "注入 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes…"]
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-011）

| 阶段 | 「深化：Buck/LDO 电源树与纹波 接口契约规格…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压），手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档… | 记录 D03-deepen-011 |
| Plan | 先核对 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-011 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-011 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-011 |
| Verify | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…；人工复核 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR… | 记录 D03-deepen-011 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步 MOSFET、SW 测试点短地环（D03-deepen-011） |
| 寄存器/地址/位域 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置（D03-deepen-011） |
| 时序约束 | 开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标 <50 mVpp（按手册与实测条件）（D03-deepen-011） |
| 手册依据与版本 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux Regulator 文档（D03-deepen-011） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-011） |

## 检查维度对照：深化：Buck/LDO 电源树与纹波…（D03-deepen-011）

| 检查维度 | 「深化：Buck/LDO 电源树与纹波 接口契约规格…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-011） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-011） |
| 风险样例 | 是否覆盖 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D03-deepen-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-011 |

## 反例与修正（D03-deepen-011）

1. **误区（D03-deepen-011）：** 在「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」中把「引脚复用冲突核对：围绕「Buck/LDO 电源树与纹波 接口契约规格：R04…」当口号，没有写成可执行验收标准（D03-deepen-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D03-deepen-011）：** 处理「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」时忽略 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D03-deepen-011）；**纠正：** 为 D03-deepen-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-011）：** 撰写「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-011）；**纠正：** 回到 D03-deepen-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-011）：** 推进「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-011）；**纠正：** 对 D03-deepen-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-011）：** 交付「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-011）；**纠正：** 为 D03-deepen-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-deepen-011）

- [ ] 已写明「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」的范围、禁止项与完成定义（D03-deepen-011）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- [ ] 已为 反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）

## 深化与延伸（D03-deepen-011）

- R04 基础页：[r04-011-buck-power-contract.md](r04-011-buck-power-contract.md)
- 同模块关联：[r04-deepen-018-battery-charge-adr-template-trim.md](r04-deepen-018-battery-charge-adr-template-trim.md)（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）

## 来源与核验日期（D03-deepen-011）

以下来源用于「深化：Buck/LDO 电源树与纹波 接口契约规格：R04…」口径核对（记录 D03-deepen-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-011）（补充：见「深化：Buck/LDO 电源树与纹波 接口契约规格：R04 规格与验收——引脚复用冲突核对」）
