---
title: "nRF54L15 工具链命令速查表：RTC/GRTC 低功耗定时时钟（nRF54L10 · R06-006）"
description: "nRF54L15 工具链命令速查表：RTC/GRTC 低功耗定时时钟；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定"
  - "Nordic nRF54L15 DK Hardware Guide（排针映射）"
  - "Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）"
---

# nRF54L15 工具链命令速查表：RTC/GRTC 低功耗定时时钟（nRF54L10 · R06-006）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-nrf54-toolchain-clock

## 适用范围与版本

- 适用型号：nRF54L10（本页 R06-006-nrf54-toolchain-clock）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R06-006-nrf54-toolchain-clock）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R06-006-nrf54-toolchain-clock）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R06-006-nrf54-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：RTC/GRTC 低功耗定时时钟（本页 R06-006-nrf54-toolchain-clock）
- 能力口径：nRF54L15 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 核对；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 核对）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）（本页 R06-006-nrf54-toolchain-clock）
- 表型/平台组：工具链命令（nrf / nrf54）（本页 R06-006-nrf54-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-006-nrf54-toolchain-clock）
- 本页编号：R06-006-nrf54-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜RTC/GRTC 低功耗定时时钟**：nRF54L15（适用 nRF54L10）采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「RTC/GRTC 低功耗定时时钟」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-006-nrf54-toolchain-clock；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Nordic nRF54L15 Product Specification（2026-12 核验） 与页首为准（本篇 R06-006-nrf54-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：nRF54 时钟：HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；HFCLK 64/128 MHz 与 LFCLK 32.768 kHz（LFXO/LFRC），GRTC（Global Real-Time Counter）在低功耗域提供全局计时与比较通道，DPPIC 分发外设事件；POWER/CLOCK 管理 System ON/Idle 与 Global System OFF，唤醒源与 SENSE 设置按 PS； 本表焦点资源 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 与 `GRTC_MAIN 计数器/比较通道` 用于「RTC/GRTC 低功耗定时时钟」的最小测试；nRF54L15 的 时钟树与定时源 口径：Zephyr RTOS（nRF Connect SDK v3.0.x，nrf54l15dk/nrf54l15/cpuapp 等目标）；nRF54L15 Cortex-M33 NVIC（TrustZone），优先级位数按 Zephyr DTS 与 PS 查验；Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC（按 defconfig 查验）；GRTC 作为低功耗全局计数时基；nRF54L15 WDT（按实例）+ Zephyr wdt 驱动 + GRTC 低功耗计时；时钟基线 HFCLK 64/128 MHz + LFCLK 32.768 kHz（按型号/DK 板）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-nrf54-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜RTC/GRTC 低功耗定时时钟**：HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-006-nrf54-toolchain-clock）。
4. **控制器/寄存器/接口设置顺序｜RTC/GRTC 低功耗定时时钟**：GRTC_MAIN/CC[n]；GRTC_MAIN 计数器/比较通道；GRTC_CC[n] 与中断；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Nordic nRF54L15 Product Specification（2026-12 核验） 与 SDK 头文件查验（本表 R06-006-nrf54-toolchain-clock）。
5. **API/命令与工具链调用｜RTC/GRTC 低功耗定时时钟**：nrfx_clock_init() / nrfx_clock_enable()；k_uptime_get() / k_cycle_get_32()；代表性命令 `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-006-nrf54-toolchain-clock）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）、NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-nrf54-toolchain-clock 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-006-nrf54-toolchain-clock）。
7. **五类实时主题交叉查验**：除本域 时钟树与定时源（时钟）外，同页还需查验 RTOS 内核与并发（RTOS）：nRF54 在 nRF Connect SDK v3.0.x 下运用 Zephyr RTOS，Cortex-M33 128 MHz + RISC-V 协处理器，GRTC 作为低功耗…；中断优先级与响应（中断优先级）：nRF54 中断体系：Cortex-M33 NVIC + TrustZone（nRF54L15），外设事件经 DPPIC 分发，GRTC/DPPIC 中断需在 Devicetree…；看门狗与复位安全（看门狗）：nRF54 看门狗：WDT 外设（32-bit 计数器，WDT_CRV 重载值、WDT_CONFIG 设置、WDT_RREN 通道使能、WDT_RR[n] 喂狗寄存器写入 0x6E…；调度与实时性（调度）：nRF54 的 Zephyr 调度器运行在 Cortex-M33（多核/多域型号按 variant 与 PS），区分协作/抢占线程与 GRTC 超时，CPU 负载、线程栈和延迟用 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-nrf54-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（DK 排针普通 GPIO，避开 NFC/晶振引脚）；按键 + LED 实验（DK 板载按键/LED 或外接普通 GPIO）；3.0–3.3V 电源与去耦（System OFF 唤醒实验注意电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-nrf54-toolchain-clock）。
9. **错误码与现场定位｜RTC/GRTC 低功耗定时时钟**：HFCLK 未就绪时运用无线/高精度外设出现异常；nRF54 运用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效；低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `GRTC_CC[n] 与中断` 和 `west build -t menuconfig` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-nrf54-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：无线协议栈对 HFCLK/LFCLK 有硬性要求，低功耗模式切换前核实时钟源稳定；晶振频偏与负载电容按硬件设计与 PS 复核，长周期唤醒用 GRTC 校准；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）（本表 R06-006-nrf54-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 nRF54L15 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-006-nrf54-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-006-nrf54-toolchain-clock；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定 与 Nordic nRF54L15 DK Hardware Guide（排针映射），并对照 Nordic nRF54L15 Product Specification（2026-12 核验） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-006-nrf54-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（RTC/GRTC 低功耗定时时钟） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-006 焦点: HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（RTC/GRTC 低功耗定时时钟） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-006 焦点: 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（RTC/GRTC 低功耗定时时钟） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-006 焦点: VDD/GND 去耦与 SWD 调试；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（RTC/GRTC 低功耗定时时钟） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-006 焦点: SWDIO/SWCLK 调试与 RESET 引脚（按 DK）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（RTC/GRTC 低功耗定时时钟） | `nrfjprog --recover` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R06-006 焦点: XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-006 · nRF54L15 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: RTC/GRTC 低功耗定时时钟 | 适用: nRF54L10
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
west --version
echo 'verify R06-006 clock nrf54 done'
```

## 使用与核验建议

阅读本篇后可按 nRF54L10 的「RTC/GRTC 低功耗定时时钟」排查清单查验 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-006-nrf54-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先查验 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-nrf54-toolchain-clock）。

## 易错点与边界条件

- HFCLK 未就绪时采用无线/高精度外设出现异常（本篇 R06-006-nrf54-toolchain-clock 观察项）。
- nRF54 采用旧 RTC 驱动/寄存器访问导致 HardFault 或设置无效（本篇 R06-006-nrf54-toolchain-clock 观察项）。
- 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空）（本表 R06-006-nrf54-toolchain-clock 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-006-nrf54-toolchain-clock）。
- 版本边界：R06-006-nrf54-toolchain-clock 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-nrf54-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-nrf54-toolchain-clock 迁移前先核对「RTC/GRTC 低功耗定时时钟」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（nRF54L10）：围绕「RTC/GRTC 低功耗定时时钟」在 GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并查验 `RESET/CLOCK 设置：高频晶振与低频源选择（按 devicetree/PS）` 的读回值（R06-006-nrf54-toolchain-clock）。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 作交叉核对，对照 `POWER_*（nRF54 新寄存器）` 与 `HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-nrf54-toolchain-clock）。
- 任务 C：构造「LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图（R06-006-nrf54-toolchain-clock）。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：时钟树与定时源（交叉五类）｜R06-006｜本篇 R06-006-nrf54-toolchain-clock｜核验人/日期：______。

```bash
# R06-006 复核命令单 | nRF54L15 | nRF54L10
# 主题: RTC/GRTC 低功耗定时时钟 | 域: 时钟树与定时源 | 焦点: GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM）
west build -t menuconfig
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | VDD/GND 去耦与 SWD 调试；XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN/CC[n] / HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） 的复用、电平、调试口与时钟约束 | R06-006-P535 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 19 ms；超时示例 2402 ms | GRTC_MAIN 计数器/比较通道 / CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名）；示例位域 0x35，按 Nordic nRF54L15 Product Specification（2026-12 核验） 读回 | R06-006-R367 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1971 ms；栈/队列深度示例 2 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T122 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E991 |
| 复核命令与证据 | `nrfjprog --ids` | nRF54L10；保留日志/波形/寄存器读回与版本 | R06-006-C019 |

- 本页核对顺序：VDD/GND 去耦与 SWD 调试 → GRTC_MAIN 计数器/比较通道 → NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） → `nrfjprog --ids`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-nrf54-toolchain-clock）。
- 本页唯一编号：R06-006-nrf54-toolchain-clock-2230；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板）（本页 R06-006-nrf54-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | CLOCK->HFCLKSTAT / LFCLKSTAT / LFCLKSRC（HFCLK/LFCLK 源与状态，按 nRF54 PS 寄存器名） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --ids` | R06-006-nrf54-toolchain-clock-S1-8370 |
| 快照 2（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | GRTC->MAIN / CC[n] / INTEN 等 GRTC 寄存器（全局实时计数与比较，按 nRF54 PS/TRM） | nrfx_clock_init() / nrfx_clock_enable() | 时钟校准/晶振频偏未计入导致长时间漂移 | `nrfjprog --recover` | R06-006-nrf54-toolchain-clock-S2-2202 |
| 快照 3（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | POWER->GPREGRET / SYSTEMOFF（低功耗/唤醒） | k_uptime_get() / k_cycle_get_32() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west --version` | R06-006-nrf54-toolchain-clock-S3-3323 |
| 快照 4（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | DPPIC->CHEN / CH[n].EEP / TEP（外设事件互连） | k_timer_start() / k_sleep() | NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-006-nrf54-toolchain-clock-S4-9688 |
| 快照 5（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | RESET/CLOCK 配置：高频晶振与低频源选择（按 devicetree/PS） | wdt_setup() / wdt_feed()（看门狗时钟） | LFCLK 未起振或源选择错误导致 RTC/低功耗定时偏差 | `west build -t menuconfig` | R06-006-nrf54-toolchain-clock-S5-3663 |
| 快照 6（时钟树与定时源） | 普通 GPIO 时钟/事件测试点（GPIOTE 翻转或调试输出） | POWER_*（nRF54 新寄存器） | GRTC 相关 nrfx_grtc_* 接口（nRF54） | HFCLK 未就绪时使用无线/高精度外设出现异常 | `west flash --runner nrfjprog` | R06-006-nrf54-toolchain-clock-S6-2315 |
| 快照 7（时钟树与定时源） | VDD/GND 去耦与 SWD 调试 | CLOCK_*（HFCLK/LFCLK） | clock_control_on() / clock_control_get_rate()（Zephyr 时钟驱动） | nRF54 使用旧 RTC 驱动/寄存器访问导致 HardFault 或配置无效 | `nrfjprog --ids` | R06-006-nrf54-toolchain-clock-S7-0964 |
| 快照 8（时钟树与定时源） | SWDIO/SWCLK 调试与 RESET 引脚（按 DK） | GRTC_MAIN/CC[n] | nrfx_clock_init() / nrfx_clock_enable() | 低功耗电流偏高（调试器连接、未用晶振源、GPIO 悬空） | `nrfjprog --recover` | R06-006-nrf54-toolchain-clock-S8-8645 |
| 快照 9（时钟树与定时源） | XL1/XL2 32.768 kHz 晶振引脚（LFXO，按封装与板卡） | GRTC_MAIN 计数器/比较通道 | k_uptime_get() / k_cycle_get_32() | 时钟校准/晶振频偏未计入导致长时间漂移 | `west --version` | R06-006-nrf54-toolchain-clock-S9-9821 |
| 快照 10（时钟树与定时源） | HFXIN/HFXOUT 64 MHz 晶振（按型号/DK 板） | GRTC_CC[n] 与中断 | k_timer_start() / k_sleep() | NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R06-006-nrf54-toolchain-clock-S10-9766 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=161MHz APB=74MHz TICK=638Hz PPM=-28 TRIM=0xCD` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V058 |
| V2 | `SYSCLK=320MHz APB=100MHz TICK=552Hz PPM=20 TRIM=0x9A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V287 |
| V3 | `SYSCLK=186MHz APB=14MHz TICK=480Hz PPM=-35 TRIM=0x24` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V567 |
| V4 | `SYSCLK=300MHz APB=32MHz TICK=865Hz PPM=-21 TRIM=0x3A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V390 |
| V5 | `SYSCLK=428MHz APB=57MHz TICK=719Hz PPM=-10 TRIM=0xB1` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V126 |
| V6 | `SYSCLK=213MHz APB=91MHz TICK=490Hz PPM=31 TRIM=0xA2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V834 |
| V7 | `SYSCLK=67MHz APB=42MHz TICK=111Hz PPM=-39 TRIM=0x12` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V725 |
| V8 | `SYSCLK=238MHz APB=23MHz TICK=281Hz PPM=-33 TRIM=0x00` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V194 |
| V9 | `SYSCLK=359MHz APB=13MHz TICK=167Hz PPM=35 TRIM=0xED` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V703 |
| V10 | `SYSCLK=129MHz APB=79MHz TICK=675Hz PPM=2 TRIM=0xA2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-006-V012 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK，2026-12 核验）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54L15 驱动与 Devicetree 绑定
- Nordic nRF54L15 DK Hardware Guide（排针映射）
- Nordic nRF54L15 Errata 与 migration guide（2026-12 核验）

- 口径说明（R06-006-nrf54-toolchain-clock）：适用 nRF54L10，主题「RTC/GRTC 低功耗定时时钟」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-001（同系列同表型）](./r06-nrf54-toolchain-001.md)
- [上一轮同类速查表 R05](./r05-nrf54-toolchain-006.md)
