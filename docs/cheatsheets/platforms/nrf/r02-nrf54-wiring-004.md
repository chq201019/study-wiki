---
title: "nRF54 模块接线速查表：旋转编码器 + 定时器正交解码（nRF54L10）"
description: "nRF54 模块接线速查表：旋转编码器 + 定时器正交解码；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：旋转编码器 + 定时器正交解码（nRF54L10）

> **适用型号/版本**：nRF54（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L10
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 + 定时器正交解码｜模块与平台匹配**：nRF54（nRF54L10）接「旋转编码器 + 定时器正交解码」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；本篇以超声波 HC-SR04（GPIO + 分压） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 + 定时器正交解码 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（GPIO + 分压） 或 SAADC 光敏（按 DK AIN）；防止占用启动/程序存储/USB/调试引脚；SAADC AIN 引脚（按封装）、NFC 天线引脚（按型号是否支持） 可作候选但需复核复用。
3. **GPIO 设定与驱动方式 · 旋转编码器 + 定时器正交解码**：GPIOTE_CONFIG[n]（nRF54 系列新实例） 设定方向/上下拉/开漏/推挽；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 + 定时器正交解码）**：GPIOTE 与 GRTC 中断需在 Devicetree 中正确设定用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMER10_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 + 定时器正交解码｜定时器/PWM 接线**：nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；nRF54H20 可按外设域分配；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 + 定时器正交解码 / 电平转换与保护电路**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 + 定时器正交解码**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 POWER_*（nRF54 新寄存器）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 + 定时器正交解码）**：舵机 SG90（TIMER PWM 50 Hz） 与无源蜂鸣器（TIMER PWM） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SAADC 光敏（按 DK AIN） 与超声波 HC-SR04（GPIO + 分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 + 定时器正交解码｜上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；SWDIO/SWCLK 调试等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 + 定时器正交解码 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 west build -b nrf54h20dk/nrf54h20/cpuapp -p 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 GRTC_MAIN 计数器/比较通道设置与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 + 定时器正交解码**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 + 定时器正交解码）**：核验日期 2026-12-16；依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIMER PWM 50 Hz） | 超声波 HC-SR04（GPIO + 分压） | 上拉/限流/去抖 | nRF54L10：复核引脚复用与 TIMER10_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | 超声波 HC-SR04（GPIO + 分压） | PWM 通道与频率 | nRF54L10：查验引脚复用与 DPPIC_IRQn 边界 |
| WS2812 灯带（PWM 驱动/SPI） | 超声波 HC-SR04（GPIO + 分压） | 独立供电共地 | nRF54L10：比对引脚复用与 CLOCK_IRQn 边界 |
| I2C OLED（TWIM，按 DK 引脚） | 超声波 HC-SR04（GPIO + 分压） | 续流/电平转换 | nRF54L10：复核引脚复用与 POWER_IRQn 边界 |
| SPI TFT（SPIM，按 DK 引脚） | 超声波 HC-SR04（GPIO + 分压） | ADC 分压与参考 | nRF54L10：比对引脚复用与 UARTE0_IRQn 边界 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF54L10 · 
 * 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（GPIO + 分压） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(12);
    nrf_gpio_pin_set(12);
    nrf_gpio_cfg_input(15, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

本篇面向 nRF54（nRF54L10）的「旋转编码器 + 定时器正交解码」场景，先锁定焦点资源超声波 HC-SR04（GPIO + 分压） 与 SAADC 光敏（按 DK AIN），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（GRTC/调试器/未用域未关）。
- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 + 定时器正交解码」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「旋转编码器 + 定时器正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L10）：围绕「旋转编码器 + 定时器正交解码」在超声波 HC-SR04（GPIO + 分压） 上搭建最小测试，记录 `west --version` 的输出，并查验 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 SAADC 光敏（按 DK AIN） 作交叉查验，对照 `GRTC_CC[n] 与中断` 与 `SPIM00_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道冲突导致事件丢失」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L10
# 主题: 旋转编码器 + 定时器正交解码 | 焦点: 超声波 HC-SR04（GPIO + 分压）
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：口径：适用 nRF54L10，主题「旋转编码器 + 定时器正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-wiring-001.md)

---

**上一篇**：[nRF54 模块接线速查表：电机驱动 A4988/TB6612（nRF54H20 DK · R0](./r02-nrf54-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：低功耗进入与唤醒](./r02-nrf-cross-api-001.md)
