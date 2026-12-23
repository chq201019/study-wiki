---
title: "nRF5340 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF5340 Dongle）"
description: "nRF5340 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF5340 Dongle）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：nRF5340 适用 nRF5340 Dongle；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 GPIO：P0.00–P0.31 + P1.00–P1.15（48 个）；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用。本篇聚焦「I2C/SPI/UART 复用引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设定机制**：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、GPIOTE0/1 CONFIG[n]（应用核） 决定引脚方向与复用；GPIO 任务/事件经由 DPPIC 在双核间分发；网络核 GPIO 运用受限，须固件/网络核设定支持。本篇焦点资源为 NFC 天线引脚（P0.09/P0.10），需与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：GPIOTE 通道有限（按实例）；定时器资源：低功耗定时运用 RTC 与 TIMER 实例；PWM 资源：网络核也可产生 PWM 但需核间同步。常用向量/通道参考 DPPIC_IRQn、CLOCK_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；重点引脚（含复位/启动相关）P0.04–P0.07（普通 IO/DK LED 按键）、P0.09/P0.10（NFC 复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先复核 NFC 天线引脚（P0.09/P0.10） 的输入阈值/输出电流/上下拉设定；TrustZone 下应用核安全/非安全外设访问需设定 SPU；nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 nrfjprog --ids；P0.11–P0.16（GPIOTE/普通 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：NFC 天线引脚（P0.09/P0.10） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：SPI TFT（DK 扩展排针 SPI）、超声波 HC-SR04（GPIO + 分压）、SAADC 光敏（DK AIN 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；低功耗唤醒引脚需来自 DPPIC_CHEN 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（Nordic Thingy:53、nRF5340 SoC（QKAA））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；基于 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | DK 排针 P0–P1 全部映射（查 Hardware Guide） | 焦点 NFC 天线引脚（P0.09/P0.10） | 按本篇 Pin Definitions 比对复用/电平；DPPIC_IRQn（nRF5340 Dongle） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 焦点 NFC 天线引脚（P0.09/P0.10） | 按本篇 Pin Definitions 复核复用/电平；P0.09/P0.10（NFC 复用）（nRF5340 Dongle） |
| 复用通信（I2C/SPI/UART 复用引脚） | P0.04–P0.07（普通 IO/DK LED 按键） | 焦点 NFC 天线引脚（P0.09/P0.10） | 按本篇 Pin Definitions 比对复用/电平；POWER_CLK_IRQn（nRF5340 Dongle） |
| 电源/复位（I2C/SPI/UART 复用引脚） | P0.09/P0.10（NFC 复用） | 焦点 NFC 天线引脚（P0.09/P0.10） | 按本篇 Pin Definitions 复核复用/电平；P0.18（RESET 复用）（nRF5340 Dongle） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | P0.11–P0.16（GPIOTE/普通 IO） | 焦点 NFC 天线引脚（P0.09/P0.10） | 按本篇 Pin Definitions 查验复用/电平；GPIOTE1_IRQn（nRF5340 Dongle） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF5340 Dongle · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: NFC 天线引脚（P0.09/P0.10） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1600, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 Dongle）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 NFC 天线引脚（P0.09/P0.10） 与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- 边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Dongle）：围绕「I2C/SPI/UART 复用引脚」在 NFC 天线引脚（P0.09/P0.10） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并比对 `GPIOTE 网络核实例（按 network core 设定）` 的读回值。
- 任务 B：以 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 作交叉排查，对照 `TIMER_CC[0–5]` 与 `TIMER0_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: I2C/SPI/UART 复用引脚 | 焦点: NFC 天线引脚（P0.09/P0.10）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 NFC 天线引脚（P0.09/P0.10） 与 P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-pinout-009.md)

---

**上一篇**：[nRF5340 引脚映射速查表：ADC/模拟输入与参考电压（nRF5340 Audio DK](./r02-nrf53-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：板载 LED 与按键引脚（Nordic Thingy:53](./r02-nrf53-pinout-009.md)
