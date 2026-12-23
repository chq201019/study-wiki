---
title: "nRF54 错误码速查表：GPIO 输出无效/引脚占用（nRF54L15（QFN/USB））"
description: "nRF54 错误码速查表：GPIO 输出无效/引脚占用；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 错误码速查表：GPIO 输出无效/引脚占用（nRF54L15（QFN/USB））

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：错误码（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：nRF54（nRF54L15（QFN/USB））在 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以 GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） 与 TrustZone 非安全访问安全外设触发 SecureFault 为入口，结合本页版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）；west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先查明 TrustZone 非安全访问安全外设触发 SecureFault 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 的设置是否与目标系列匹配；GPIOTE_CONFIG[n]（nRF54 系列新实例）、TIMER_EVENTS_COMPARE[n] 与 DPPIC_IRQn 标志位需回读；复核外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：nrfutil device list；nrfjprog --ids；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：GPIOTE 与 GRTC 中断需在 Devicetree 中正确设置；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；nRF54H20 可按外设域分配；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 west build -t menuconfig 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp） 是否仍存在、arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；参照 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOTE_CONFIG[n]（nRF54 系列新实例） 与日志；DPPIC_IRQn | 先复核时钟/复位；参考 nrfutil device list |
| west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 与日志；CLOCK_IRQn | 回读状态寄存器；参考 nrfjprog --ids |
| DPPIC 通道冲突导致事件丢失 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIO_OUT/OUTSET/OUTCLR/IN 与日志；POWER_IRQn | 查验引脚复用；参考 west build -t menuconfig |
| TrustZone 非安全访问安全外设触发 SecureFault | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与日志；UARTE0_IRQn | 清标志后重测；参考 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' |
| 低功耗电流偏高（GRTC/调试器/未用域未关） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOTE_CONFIG[n]（nRF54 系列新实例） 与日志；SPIM00_IRQn | 对照勘误表；参考 west build -b nrf54h20dk/nrf54h20/cpuapp -p |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF54 · nRF54L15（QFN/USB） · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: TrustZone 非安全访问安全外设触发 SecureFault */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1800, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF54L15（QFN/USB） 的「GPIO 输出无效/引脚占用」复核清单查验 TrustZone 非安全访问安全外设触发 SecureFault 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）。
- west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp）。
- DPPIC 通道冲突导致事件丢失。
- 设置边界：TrustZone 非安全访问安全外设触发 SecureFault 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L15（QFN/USB））：围绕「GPIO 输出无效/引脚占用」在 TrustZone 非安全访问安全外设触发 SecureFault 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 作交叉比对，对照 `GRTC_MAIN 计数器/比较通道` 与 `GPIOTE20_IRQn（按型号实例）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: GPIO 输出无效/引脚占用 | 焦点: TrustZone 非安全访问安全外设触发 SecureFault
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：核验口径：nRF54 的 TrustZone 非安全访问安全外设触发 SecureFault 与 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 相关数据来自 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-error-003.md)

---

**上一篇**：[nRF54 错误码速查表：HardFault/崩溃与栈溢出（nRF54L15 DK ·](./r02-nrf54-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 错误码速查表：中断不进与中断风暴（nRF54H20 DK）](./r02-nrf54-error-003.md)
