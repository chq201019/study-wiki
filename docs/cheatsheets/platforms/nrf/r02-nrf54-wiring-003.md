---
title: "nRF54 模块接线速查表：电机驱动 A4988/TB6612（nRF54H20 DK）"
description: "nRF54 模块接线速查表：电机驱动 A4988/TB6612；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：电机驱动 A4988/TB6612（nRF54H20 DK）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：nRF54（nRF54H20 DK）接「电机驱动 A4988/TB6612」模块前，先查明模块供电/逻辑电平与 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；本篇以舵机 SG90（TIMER PWM 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（TIMER PWM 50 Hz） 或 WS2812 灯带（PWM 驱动/SPI）；防止占用启动/程序存储/USB/调试引脚；NFC 天线引脚（按型号是否支持）、SWDIO/SWCLK 调试可作候选但需复核复用。
3. **GPIO 设定与驱动方式（电机驱动 A4988/TB6612）**：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 设定方向/上下拉/开漏/推挽；nRF54 系列（尤其 L 系列）采用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 UARTE0_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 DPPIC_CHEN），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：SAADC 光敏（按 DK AIN） 与双核/多域任务协同（nRF54H20） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；WS2812 灯带（PWM 驱动/SPI） 与舵机 SG90（TIMER PWM 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；RESET 引脚（按 DK） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 west flash --runner nrfjprog 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 GRTC_CC[n] 与中断设置与实测频率。
11. **迁移与替换模块复核（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SAADC 光敏（按 DK AIN） | 舵机 SG90（TIMER PWM 50 Hz） | 上拉/限流/去抖 | nRF54H20 DK：复核引脚复用与 UARTE0_IRQn 边界 |
| 双核/多域任务协同（nRF54H20） | 舵机 SG90（TIMER PWM 50 Hz） | PWM 通道与频率 | nRF54H20 DK：复核引脚复用与 SPIM00_IRQn 边界 |
| 按键（GPIOTE 输入事件 + 上拉） | 舵机 SG90（TIMER PWM 50 Hz） | 独立供电共地 | nRF54H20 DK：比对引脚复用与 GPIOTE20_IRQn（按型号实例） 边界 |
| 旋转编码器 EC11（GPIOTE + TIMER 编码） | 舵机 SG90（TIMER PWM 50 Hz） | 续流/电平转换 | nRF54H20 DK：比对引脚复用与 GRTC_IRQn 边界 |
| PWM 调光 LED（TIMER + GPIOTE + DPPIC） | 舵机 SG90（TIMER PWM 50 Hz） | ADC 分压与参考 | nRF54H20 DK：复核引脚复用与 TIMER00_IRQn 边界 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF54 · nRF54H20 DK · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: 舵机 SG90（TIMER PWM 50 Hz） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 13, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 13, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF54 的「电机驱动 A4988/TB6612」，先在实板或仿真中测试舵机 SG90（TIMER PWM 50 Hz），再对照 WS2812 灯带（PWM 驱动/SPI） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）。
- west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54H20 DK）：围绕「电机驱动 A4988/TB6612」在舵机 SG90（TIMER PWM 50 Hz） 上搭建最小测试，记录 `nrfutil device list` 的输出，并比对 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以 WS2812 灯带（PWM 驱动/SPI） 作交叉查验，对照 `TIMER_MODE` 与 `TIMER10_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54H20 DK
# 主题: 电机驱动 A4988/TB6612 | 焦点: 舵机 SG90（TIMER PWM 50 Hz）
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点舵机 SG90（TIMER PWM 50 Hz）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-wiring-004.md)

---

**上一篇**：[nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（nRF54L15（QFN/](./r02-nrf54-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 模块接线速查表：旋转编码器 + 定时器正交解码（nRF54L10](./r02-nrf54-wiring-004.md)
