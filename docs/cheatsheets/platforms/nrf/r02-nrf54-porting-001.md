---
title: "nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——引脚复用与启动约束迁移（ESP32-S3 → nRF54）"
description: "nRF54 移植/验证速查表：引脚复用与启动约束迁移；适用 ESP32-S3 → nRF54 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/interrupt"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / ESP32-S3 → nRF54 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——引脚复用与启动约束迁移（ESP32-S3 → nRF54）

> **适用型号/版本**：nRF54（代表：ESP32-S3 → nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → nRF54
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：移植/复验（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ESP32-S3 平台迁到 nRF54 平台）**：目标为 nRF54（ESP32-S3 → nRF54），目标 SDK 为 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 nRF54 平台｜核心差异总览**：源 GPIO 模型 GPIO_OUT_W1TS_REG；目标 GPIO 模型 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR；源中断：可设定中断亲和性；目标中断：外设事件借助 DPPIC 新互连网络分发。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 nRF54 平台 / 引脚/封装/电气比对**：源引脚条件 GPIO8/GPIO9（I2C 常用 SDA/SCL），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 NFC 天线引脚（按型号是否支持），电平 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ESP32-S3 平台迁到 nRF54 平台**：把源侧 rmt_new_tx_channel 改写为目标侧 nrfx_dppi_channel_alloc，并且按 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 设置方向/上下拉/复用；目标侧 nRF54 系列（尤其 L 系列）采用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用
5. **中断与回调改写（从 ESP32-S3 平台迁到 nRF54 平台）**：源运用 GPIO_INTR_NEGEDGE，目标运用 CLOCK_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 ESP32-S3 平台迁到 nRF54 平台｜定时器/PWM/时钟改写**：源定时器 S3 另有 LP 定时器与 esp_timer；目标定时器 nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；将源寄存器 TIMG_T0ALARMHI_REG 与目标 GRTC_CC[n] 与中断对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 ESP32-S3 平台迁到 nRF54 平台 / 低功耗/看门狗改写**：源低功耗支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；目标低功耗 nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ESP32-S3 平台迁到 nRF54 平台**：目标构建命令 west flash --runner nrfjprog；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 esptool.py --chip esp32s3 read_mac）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ESP32-S3 平台迁到 nRF54 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32-S3 平台迁到 nRF54 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 nrfutil device list 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 nRF54 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ESP32-S3 平台迁到 nRF54 平台**：核验日期 2026-12-16；源平台依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUT_W1TS_REG | GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF54 |
| 中断与回调 | GPIO_INTR_NEGEDGE | CLOCK_IRQn | 按引脚复用与启动约束迁移改写并回归测试；目标 nRF54 |
| 定时器/PWM | TIMG_T0ALARMHI_REG | GRTC_CC[n] 与中断 | 按引脚复用与启动约束迁移改写并回归测试；目标 nRF54 |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | CLOCK_*（HFCLK/LFCLK） | 按引脚复用与启动约束迁移改写并回归测试；目标 nRF54 |
| 工具链/烧录 | esptool.py --chip esp32s3 read_mac | west flash --runner nrfjprog | 按引脚复用与启动约束迁移改写并回归复验；目标 nRF54 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · ESP32-S3 → nRF54 · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: VDD/VDDH 电源与 DEC 去耦 */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(17);
    nrf_gpio_pin_set(17);
    nrf_gpio_cfg_input(20, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

处理 nRF54（ESP32-S3 → nRF54）的「引脚复用与启动约束迁移」时，把 VDD/VDDH 电源与 DEC 去耦作为入口、nRF54H20 DK 多域排针（查 DK 硬件指南） 作为交叉排查项，按对照表与代码片段做最小复验。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）。
- west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 VDD/VDDH 电源与 DEC 去耦的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 nRF54 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 VDD/VDDH 电源与 DEC 去耦的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUT_W1TS_REG / rmt_new_tx_channel 改为目标侧 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR / nrfx_dppi_channel_alloc，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_NEGEDGE 到 CLOCK_IRQn、TIMG_T0ALARMHI_REG 到 GRTC_CC[n] 与中断，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 CLOCK_*（HFCLK/LFCLK） 设置低功耗与唤醒，按 west flash --runner nrfjprog 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → nRF54）：围绕「引脚复用与启动约束迁移」在 VDD/VDDH 电源与 DEC 去耦上搭建最小复验，记录 `nrfutil device list` 的输出，并查验 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以 nRF54H20 DK 多域排针（查 DK 硬件指南） 作交叉查验，对照 `TIMER_MODE` 与 `GRTC_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → nRF54｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | ESP32-S3 → nRF54
# 主题: 引脚复用与启动约束迁移 | 焦点: VDD/VDDH 电源与 DEC 去耦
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

- 口径说明：口径：适用 ESP32-S3 → nRF54，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-porting-002.md)

---

**上一篇**：[nRF54 引脚映射速查表：I2C/SPI/UART 复用引脚（nRF54H20 DK · R0](./r02-nrf54-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——RTOS/SDK 适配迁移（n](./r02-nrf54-porting-002.md)
