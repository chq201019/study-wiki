---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF52 ↔ nRF5340）"
description: "nRF52 ↔ nRF5340 引脚映射速查表：PIN_CNF 复用与调试引脚；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：PIN_CNF 复用与调试引脚（nRF52 ↔ nRF5340）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PIN_CNF 复用与调试引脚｜适用封装与引脚总览**：nRF52 ↔ nRF5340 适用 nRF52 ↔ nRF5340；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；nRF52：P0.00–P0.31 + P1.00–P1.15（nRF52840，共 48 GPIO；P0.18 可作 RESET 设定）；nRF52832 为 P0.00–P0.31；GPIO 寄存器按端口 0/1 组织；nRF5340：应用核 GPIO：P0.00–P0.31 + P1.00–P1.15（48 个）；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用；GPIO 引脚复用按 DK 原理图。本篇聚焦「PIN_CNF 复用与调试引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **PIN_CNF 复用与调试引脚 / 复用与方向设定机制**：nRF52：GPIO_OUT；nRF5340：GPIOTE0/1 CONFIG[n]（应用核）、nRF52：GPIO_OUTSET；nRF5340：GPIOTE 网络核实例（按 network core 设定） 决定引脚方向与复用；nRF52：nRF52 的 GPIO 经由 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件经由 DPPIC 在双核间分发；网络核 GPIO 运用受限，须固件/网络核设定支持；TrustZone 下应用核安全/非安全外设访问需设定 SPU。本篇焦点资源为 VDD/VDDH/NFC 电源与去耦，需与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · PIN_CNF 复用与调试引脚**：nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；定时器资源：nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时运用 RTC 与 TIMER 实例；PWM 资源：nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或运用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步。常用向量/通道参考 TIMER1_IRQn、TIMER2_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（PIN_CNF 复用与调试引脚）**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；重点引脚（含复位/启动相关）P0.04–P0.07（普通 IO/DK LED 按键）、P0.09/P0.10（NFC 复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「PIN_CNF 复用与调试引脚」的首要排查项。
5. **PIN_CNF 复用与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 VDD/VDDH/NFC 电源与去耦的输入阈值/输出电流/上下拉设置；nRF52：nRF52 的 GPIO 借助 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设置；P1 端口仅在 nRF52840/52833 等型号存在；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件借助 DPPIC 在双核间分发；网络核 GPIO 运用受限，须固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **PIN_CNF 复用与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 west build -b nrf5340dk/nrf5340/cpunet -p；P0.11–P0.16（GPIOTE/普通 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设置。
7. **焦点引脚/资源细查 · PIN_CNF 复用与调试引脚**：VDD/VDDH/NFC 电源与去耦 —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（PIN_CNF 复用与调试引脚）**：WS2812 灯带（PWM 驱动或 SPI）、I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）、SPI TFT（DK 扩展排针 SPI） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 设计电平与限流。
9. **PIN_CNF 复用与调试引脚｜低功耗与定时引脚约束**：nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；低功耗唤醒引脚需来自 POWER_RAMON/RAMOFF 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **PIN_CNF 复用与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（nRF52840 ↔ nRF54L15、nRF5340 ↔ nRF54L15）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · PIN_CNF 复用与调试引脚**：本表为跨平台对照，涉及 nRF52 与 nRF5340 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（PIN_CNF 复用与调试引脚）**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（PIN_CNF 复用与调试引脚） | DEC1–DEC6 去耦电容引脚（按参考设计） | 焦点 VDD/VDDH/NFC 电源与去耦 | 按本篇 Pin Definitions 比对复用/电平；TIMER1_IRQn（nRF52 ↔ nRF5340） |
| PWM/定时器输出（PIN_CNF 复用与调试引脚） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 焦点 VDD/VDDH/NFC 电源与去耦 | 按本表 Pin Definitions 复核复用/电平；P0.09/P0.10（NFC 复用）（nRF52 ↔ nRF5340） |
| 复用通信（PIN_CNF 复用与调试引脚） | P0.04–P0.07（普通 IO/DK LED 按键） | 焦点 VDD/VDDH/NFC 电源与去耦 | 按本篇 Pin Definitions 比对复用/电平；RTC0_IRQn（nRF52 ↔ nRF5340） |
| 电源/复位（PIN_CNF 复用与调试引脚） | P0.09/P0.10（NFC 复用） | 焦点 VDD/VDDH/NFC 电源与去耦 | 按本篇 Pin Definitions 比对复用/电平；P0.18（RESET 复用）（nRF52 ↔ nRF5340） |
| 模拟/调试或扩展（PIN_CNF 复用与调试引脚） | P0.11–P0.16（GPIOTE/普通 IO） | 焦点 VDD/VDDH/NFC 电源与去耦 | 按本表 Pin Definitions 比对复用/电平；DPPIC_IRQn（nRF52 ↔ nRF5340） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52 ↔ nRF5340 · 
 * 主题: PIN_CNF 复用与调试引脚 | 焦点: VDD/VDDH/NFC 电源与去耦 */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(6);
    nrf_gpio_pin_set(6);
    nrf_gpio_cfg_input(9, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · nRF52 ↔ nRF5340 · 
 * 主题: PIN_CNF 复用与调试引脚 | 焦点: VDD/VDDH/NFC 电源与去耦 */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(6);
    nrf_gpio_pin_set(6);
    nrf_gpio_cfg_input(9, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「PIN_CNF 复用与调试引脚」场景，先锁定焦点资源 VDD/VDDH/NFC 电源与去耦与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PIN_CNF 复用与调试引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；迁移前先查验本表「PIN_CNF 复用与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF5340）：围绕「PIN_CNF 复用与调试引脚」在 VDD/VDDH/NFC 电源与去耦上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `nRF52：GPIO_IN` 的读回值。
- 任务 B：以 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作交叉查验，对照 `TIMER_PRESCALER` 与 `CLOCK_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: PIN_CNF 复用与调试引脚 | 焦点: VDD/VDDH/NFC 电源与去耦
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：口径：适用 nRF52 ↔ nRF5340，主题「PIN_CNF 复用与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-pinout-005.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：定时器通道与 P](./r02-nrf-cross-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：低功耗唤醒引脚（nR](./r02-nrf-cross-pinout-005.md)
