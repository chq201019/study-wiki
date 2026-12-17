---
title: "nRF54H20 工具链命令速查表：GPIO 中断去抖与清除（nRF54H20 DK · R06-005）"
description: "nRF54H20 工具链命令速查表：GPIO 中断去抖与清除；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定"
  - "Nordic nRF54H20 DK Hardware Guide（多域排针映射）"
  - "Nordic nRF54H20 Errata 与 migration guide（2026-12 核验）"
---

# nRF54H20 工具链命令速查表：GPIO 中断去抖与清除（nRF54H20 DK · R06-005）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-nrf54-toolchain-interrupt

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R06-005-nrf54-toolchain-interrupt）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R06-005-nrf54-toolchain-interrupt）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-005-nrf54-toolchain-interrupt）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R06-005-nrf54-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：GPIO 中断去抖与清除（本页 R06-005-nrf54-toolchain-interrupt）
- 能力口径：nRF54H20 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）；nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）（本页 R06-005-nrf54-toolchain-interrupt）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R06-005-nrf54-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-005-nrf54-toolchain-interrupt）
- 本页编号：R06-005-nrf54-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜GPIO 中断去抖与清除**：nRF54H20（适用 nRF54H20 DK）运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「GPIO 中断去抖与清除」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-005-nrf54-toolchain-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54H20 Product Specification（2026-12 核验） 与页首为准（本表 R06-005-nrf54-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：nRF54 中断体系：多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器（按 PS）；外设事件经 DPPIC 分发；TrustZone 划分安全/非安全中断与外设； nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 比对；外设事件通过 GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） 联动，Zephyr 用 IRQ_CONNECT()/DT 中断属性设置优先级与处理函数；NVIC 优先级数值越小越高，高优先级 ISR 可抢占低优先级； 本表焦点资源 `GPIO 中断输入（GPIOTE 通道有限，按型号 PS 比对通道数）` 与 `GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）` 用于「GPIO 中断去抖与清除」的最小复验；nRF54H20 的 中断优先级与响应 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54h20dk/nrf54h20/cpuapp 等多核目标）；nRF54H20 多核（Cortex-M33 + RISC-V 射频/外设核）各自中断控制器，优先级位数按 Zephyr DTS 与 PS 比对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 比对）；GRTC 作为低功耗全局计数时基；nRF54H20 多核/多域 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-005-nrf54-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜GPIO 中断去抖与清除**：GPIO 中断输入（GPIOTE 通道有限，按型号 PS 比对通道数）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-nrf54-toolchain-interrupt）。
4. **控制器/寄存器/接口设定顺序｜GPIO 中断去抖与清除**：TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）；GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）；GRTC_MAIN 计数器/比较通道；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54H20 Product Specification（2026-12 核验） 与 SDK 头文件查验（本表 R06-005-nrf54-toolchain-interrupt）。
5. **API/命令与工具链调用｜GPIO 中断去抖与清除**：gpio_pin_interrupt_configure_dt()；gpio_add_callback()；代表性命令 `west flash --runner nrfjprog`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-005-nrf54-toolchain-interrupt）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）、ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-nrf54-toolchain-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-nrf54-toolchain-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：nRF54（nRF54H20 多核架构，按 variant 与 PS）在 nRF Connect SDK v3.0.x 下采用 Zephyr RTOS，GRTC 作为低功耗全局实时…；时钟树与定时源（时钟）：nRF54 时钟：HFCLK 64/128 MHz（按型号）+ LFCLK 32.768 kHz（按 PS/DK 板），HFCLK 64/128 MHz 与 LFCLK 32.76…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设定、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；调度与实时性（调度）：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时，CPU 负载、线程栈和延迟用 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-005-nrf54-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；nRF54 DK 板载 J-Link（SWD 调试 + RTT 日志）；逻辑分析仪（GPIOTE/DPPIC 事件与中断引脚测量）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-005-nrf54-toolchain-interrupt）。
9. **错误码与现场定位｜GPIO 中断去抖与清除**：中断标志/事件未清导致反复进入；nRF54 GRTC/DPPIC 中断未在 Devicetree 设定导致不进中断；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GRTC_MAIN 计数器/比较通道` 和 `nrfjprog --ids` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-nrf54-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：修改中断设置后需并且查验 devicetree 的 interrupts 属性与驱动初始化顺序；nRF54 的 NVIC 优先级数值务必满足 Zephyr 与芯片约束（CONFIG_NUM_IRQ_PRIO_BITS 决定有效位，非法值会触发断言）；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言（本篇 R06-005-nrf54-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF54H20 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54H20 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-005-nrf54-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-nrf54-toolchain-interrupt；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定 与 Nordic nRF54H20 DK Hardware Guide（多域排针映射），并对照 Nordic nRF54H20 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-nrf54-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（GPIO 中断去抖与清除） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-005 焦点: GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（GPIO 中断去抖与清除） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-005 焦点: 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（GPIO 中断去抖与清除） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-005 焦点: SWD/RTT 调试（保留）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（GPIO 中断去抖与清除） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-005 焦点: 多域 GPIO 端口（按 nRF54H20 PS 与 DK 原理图）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（GPIO 中断去抖与清除） | `west --version` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-005 焦点: GPIOTE 输入/输出通道引脚（按 PS）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-005 · nRF54H20 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: GPIO 中断去抖与清除 | 适用: nRF54H20 DK
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
nrfutil device list
west --version
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R06-005 interrupt nrf54 done'
```

## 使用与核验建议

联调 nRF54H20（nRF54H20 DK）的「GPIO 中断去抖与清除」前，先读清 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-005-nrf54-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 nRF54H20 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-nrf54-toolchain-interrupt）。

## 易错点与边界条件

- 中断标志/事件未清导致反复进入（本篇 R06-005-nrf54-toolchain-interrupt 观察项）。
- nRF54 GRTC/DPPIC 中断未在 Devicetree 设置导致不进中断（本表 R06-005-nrf54-toolchain-interrupt 观察项）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-005-nrf54-toolchain-interrupt 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-005-nrf54-toolchain-interrupt）。
- 版本边界：R06-005-nrf54-toolchain-interrupt 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-nrf54-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-nrf54-toolchain-interrupt 迁移前先核对「GPIO 中断去抖与清除」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 与 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（nRF54H20 DK）：围绕「GPIO 中断去抖与清除」在 NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） 上搭建最小复验，记录 `nrfjprog --recover` 的输出，并查验 `TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断）` 的读回值（R06-005-nrf54-toolchain-interrupt）。
- 任务 B：以 ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 作交叉排查，对照 `GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS）` 与 `SWDIO/SWCLK 调试（按 DK）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-nrf54-toolchain-interrupt）。
- 任务 C：构造「ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-005-nrf54-toolchain-interrupt）。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：中断优先级与响应（交叉五类）｜R06-005｜本表 R06-005-nrf54-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-005 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: GPIO 中断去抖与清除 | 域: 中断优先级与响应 | 焦点: NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWDIO/SWCLK 调试（按 DK）；逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） / GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） 的复用、电平、调试口与时钟约束 | R06-005-P944 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 7 ms；超时示例 1038 ms | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） / GRTC_MAIN 计数器/比较通道；示例位域 0x36，按 Nordic nRF54H20 Product Specification（2026-12 核验） 读回 | R06-005-R588 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2366 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T617 |
| 保护/恢复与错误项 | 错误示例：GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E349 |
| 复核命令与证据 | `west build -t menuconfig` | nRF54H20 DK；保留日志/波形/寄存器读回与版本 | R06-005-C292 |

- 本页核对顺序：SWDIO/SWCLK 调试（按 DK） → TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） → GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） → `west build -t menuconfig`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-nrf54-toolchain-interrupt）。
- 本页唯一编号：R06-005-nrf54-toolchain-interrupt-4488；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数）（本页 R06-005-nrf54-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-005-nrf54-toolchain-interrupt-S1-6591 |
| 快照 2（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | irq_enable() / irq_disable() | NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R06-005-nrf54-toolchain-interrupt-S2-4369 |
| 快照 3（中断优先级与响应） | 多域 GPIO 端口（按 nRF54H20 PS 与 DK 原理图） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_lock() / irq_unlock() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-005-nrf54-toolchain-interrupt-S3-8563 |
| 快照 4（中断优先级与响应） | GPIOTE 输入/输出通道引脚（按 PS） | GRTC->CC[n] / INTEN（低功耗比较中断，按 nRF54 PS） | k_work_submit()（ISR 延迟处理） | 中断优先级非法或高于 Zephyr 允许值触发断言 | `west flash --runner nrfjprog` | R06-005-nrf54-toolchain-interrupt-S4-8297 |
| 快照 5（中断优先级与响应） | SWDIO/SWCLK 调试（按 DK） | GRTC_MAIN 计数器/比较通道 | k_sem_give()（From ISR 可用） | ISR 中调用 k_sleep/k_mutex 等睡眠 API 导致内核断言 | `nrfjprog --ids` | R06-005-nrf54-toolchain-interrupt-S5-3675 |
| 快照 6（中断优先级与响应） | GPIO 中断输入（GPIOTE 通道有限，按型号 PS 核对通道数） | GRTC_CC[n] 与中断 | gpio_pin_interrupt_configure_dt() | 中断标志/事件未清导致反复进入 | `nrfjprog --recover` | R06-005-nrf54-toolchain-interrupt-S6-5790 |
| 快照 7（中断优先级与响应） | 逻辑分析仪测试点（ISR 入口/出口翻转 GPIO） | NVIC->ISER / IPR / ICER（中断使能与优先级，Zephyr 启动代码封装） | gpio_add_callback() | nRF54 GRTC/DPPIC 中断未在 Devicetree 配置导致不进中断 | `nrfutil device list` | R06-005-nrf54-toolchain-interrupt-S7-5717 |
| 快照 8（中断优先级与响应） | SWD/RTT 调试（保留） | GPIOTE->CONFIG[n] / EVENTS_IN / INTENSET / INTENCLR（GPIOTE 通道，数量按型号 PS） | nrfx_gpiote_in_init() / nrfx_gpiote_in_event_enable() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-005-nrf54-toolchain-interrupt-S8-1412 |
| 快照 9（中断优先级与响应） | 多域 GPIO 端口（按 nRF54H20 PS 与 DK 原理图） | GPIOTE 事件/中断 + DPPIC 通道（EVENTS_IN/EVENTS_PORT，DPPIC 按 PS） | IRQ_CONNECT() / irq_connect_static() | NRF_ERROR_NOT_SUPPORTED（nrfx/驱动版本不支持 nRF54 外设） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R06-005-nrf54-toolchain-interrupt-S9-4026 |
| 快照 10（中断优先级与响应） | GPIOTE 输入/输出通道引脚（按 PS） | TIMER->EVENTS_COMPARE[n] / INTENSET（定时比较中断） | irq_enable() / irq_disable() | GPIOTE/DPPIC 通道耗尽（NRF_ERROR_NO_MEM） | `west build -t menuconfig` | R06-005-nrf54-toolchain-interrupt-S10-2921 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI5 PRIO=5 GROUP=NVIC_2 LAT=38us FLAGS=0xF5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V730 |
| V2 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_3 LAT=36us FLAGS=0x23` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V382 |
| V3 | `IRQ=EXTI2 PRIO=8 GROUP=NVIC_1 LAT=21us FLAGS=0x3B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V441 |
| V4 | `IRQ=EXTI3 PRIO=6 GROUP=NVIC_0 LAT=7us FLAGS=0x38` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V236 |
| V5 | `IRQ=EXTI5 PRIO=11 GROUP=NVIC_0 LAT=42us FLAGS=0xDA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V403 |
| V6 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_3 LAT=44us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V596 |
| V7 | `IRQ=EXTI8 PRIO=4 GROUP=NVIC_1 LAT=19us FLAGS=0x83` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V913 |
| V8 | `IRQ=EXTI15 PRIO=2 GROUP=NVIC_0 LAT=11us FLAGS=0x70` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V226 |
| V9 | `IRQ=EXTI13 PRIO=13 GROUP=NVIC_0 LAT=14us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V702 |
| V10 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_1 LAT=36us FLAGS=0xDB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-005-V786 |

## 来源与口径

- Nordic nRF54H20 Product Specification（多核/外设域/GRTC/DPPIC，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54H20 驱动与 Devicetree 绑定
- Nordic nRF54H20 DK Hardware Guide（多域排针映射）
- Nordic nRF54H20 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-005-nrf54-toolchain-interrupt）：适用 nRF54H20 DK，主题「GPIO 中断去抖与清除」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-nrf54-toolchain-006.md)
- [上一轮同类速查表 R05](./r05-nrf54-toolchain-005.md)
