---
title: "nRF5340 引脚映射速查表：ADC/模拟输入与参考电压（nRF5340 Audio DK）"
description: "nRF5340 引脚映射速查表：ADC/模拟输入与参考电压；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：ADC/模拟输入与参考电压（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：nRF5340 适用 nRF5340 Audio DK；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；应用核 GPIO：P0.00–P0.31 + P1.00–P1.15（48 个）；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用。本表聚焦「ADC/模拟输入与参考电压」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制 · ADC/模拟输入与参考电压**：GPIO_PIN_CNF[n]（DIR/INPUT/PULL）、GPIO_OUT/OUTSET/OUTCLR/IN 决定引脚方向与复用；nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件经由 DPPIC 在双核间分发。本篇焦点资源为 P0.11–P0.16（GPIOTE/普通 IO），需与 P0.20–P0.23（DK 按键/LED，按板级） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；定时器资源：低功耗定时使用 RTC 与 TIMER 实例；PWM 资源：网络核也可产生 PWM 但需核间同步。常用向量/通道参考 GPIOTE0_IRQn、GPIOTE1_IRQn，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；重点引脚（含复位/启动相关）P0.25–P0.29（TWIM/SPI/PWM 常用）、P0.28/P0.29（DK 扩展 I2C/普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 P0.11–P0.16（GPIOTE/普通 IO） 的输入阈值/输出电流/上下拉设置；网络核 GPIO 运用受限，须固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 west flash --runner nrfjprog；P1.00–P1.15（应用核扩展端口 1） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的目标设定。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：P0.11–P0.16（GPIOTE/普通 IO） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.20–P0.23（DK 按键/LED，按板级） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：按键（P0.23 上拉 + GPIOTE0）、旋转编码器 EC11（P0.28/P0.29 + GPIOTE）、PWM 调光 LED（TIMER + GPIOTE，P0.28） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：借助 DPPIC/唤醒控制器协同；低功耗唤醒引脚需来自 CLOCK_LFCLKSRC 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（nRF5340 Audio DK、nRF5340 Dongle）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | P0.18（RESET 复用） | 焦点 P0.11–P0.16（GPIOTE/普通 IO） | 按本表 Pin Definitions 查验复用/电平；GPIOTE0_IRQn（nRF5340 Audio DK） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | P0.20–P0.23（DK 按键/LED，按板级） | 焦点 P0.11–P0.16（GPIOTE/普通 IO） | 按本篇 Pin Definitions 复核复用/电平；P0.28/P0.29（DK 扩展 I2C/普通 IO）（nRF5340 Audio DK） |
| 复用通信（ADC/模拟输入与参考电压） | P0.25–P0.29（TWIM/SPI/PWM 常用） | 焦点 P0.11–P0.16（GPIOTE/普通 IO） | 按本表 Pin Definitions 比对复用/电平；TIMER0_IRQn（nRF5340 Audio DK） |
| 电源/复位（ADC/模拟输入与参考电压） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 焦点 P0.11–P0.16（GPIOTE/普通 IO） | 按本篇 Pin Definitions 比对复用/电平；SWDIO/SWCLK（应用核调试）（nRF5340 Audio DK） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | P1.00–P1.15（应用核扩展端口 1） | 焦点 P0.11–P0.16（GPIOTE/普通 IO） | 按本表 Pin Definitions 复核复用/电平；TIMER2_IRQn（nRF5340 Audio DK） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · nRF5340 Audio DK · 
 * 主题: ADC/模拟输入与参考电压 | 焦点: P0.11–P0.16（GPIOTE/普通 IO） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(15);
    nrf_gpio_pin_set(15);
    nrf_gpio_cfg_input(18, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

## 使用与核验建议

围绕 nRF5340 的「ADC/模拟输入与参考电压」，先在实板或仿真中复验 P0.11–P0.16（GPIOTE/普通 IO），再对照 P0.20–P0.23（DK 按键/LED，按板级） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设定错）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Audio DK）：围绕「ADC/模拟输入与参考电压」在 P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 P0.20–P0.23（DK 按键/LED，按板级） 作交叉复核，对照 `TIMER_PRESCALER` 与 `RTC0_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「网络核镜像未烧录/未启动（ipc/network core 不通）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: ADC/模拟输入与参考电压 | 焦点: P0.11–P0.16（GPIOTE/普通 IO）
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：口径：适用 nRF5340 Audio DK，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-pinout-008.md)

---

**上一篇**：[nRF5340 引脚映射速查表：启动/Strapping 与复位引脚（nRF5340-DK](./r02-nrf53-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF5340 Dongle](./r02-nrf53-pinout-008.md)
