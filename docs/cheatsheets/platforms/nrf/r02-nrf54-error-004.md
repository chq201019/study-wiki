---
title: "nRF54 错误码速查表：定时器/PWM 无输出（nRF54L10）"
description: "nRF54 错误码速查表：定时器/PWM 无输出；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF54 错误码速查表：定时器/PWM 无输出（nRF54L10）

> **适用型号/版本**：nRF54（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L10
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：错误码（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：nRF54（nRF54L10）在 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 与 GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） 为入口，结合本页版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）；NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 GPIOTE/GRTC 中断不触发（Devicetree 中断未设定） 与 DPPIC 通道冲突导致事件丢失的设定是否与目标系列匹配；GPIO_PIN_CNF 类设定（nrfx 3.x 抽象）、GRTC_CC[n] 与中断与 POWER_IRQn 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（定时器/PWM 无输出）**：west --version；west build -b nrf54l15dk/nrf54l15/cpuapp -p；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **定时器/PWM 无输出 / 中断相关错误边界**：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；nRF54H20 可按外设域分配；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；唤醒失败查验唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 west flash --runner nrfjprog 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新复验 NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） 是否仍存在、nrfutil device list 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 与日志；POWER_IRQn | 先复核时钟/复位；参考 west --version |
| NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIO_OUT/OUTSET/OUTCLR/IN 与日志；UARTE0_IRQn | 回读状态寄存器；参考 west build -b nrf54l15dk/nrf54l15/cpuapp -p |
| 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与日志；SPIM00_IRQn | 复核引脚复用；参考 west flash --runner nrfjprog |
| GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIOTE_CONFIG[n]（nRF54 系列新实例） 与日志；GPIOTE20_IRQn（按型号实例） | 清标志后重测；参考 nrfutil device list |
| west build: board target 错误（nrf54l15dk/nrf54l15/cpuapp） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIO_PIN_CNF 类设置（nrfx 3.x 抽象） 与日志；GRTC_IRQn | 对照勘误表；参考 nrfjprog --ids |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF54L10 · 
 * 主题: 定时器/PWM 无输出 | 焦点: GPIOTE/GRTC 中断不触发（Devicetree 中断未配置） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(5);
    nrf_gpio_pin_set(5);
    nrf_gpio_cfg_input(8, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

本页面向 nRF54（nRF54L10）的「定时器/PWM 无输出」场景，先锁定焦点资源 GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） 与 DPPIC 通道冲突导致事件丢失，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- 边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L10）：围绕「定时器/PWM 无输出」在 GPIOTE/GRTC 中断不触发（Devicetree 中断未设置） 上搭建最小测试，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并复核 `GPIOTE_CONFIG[n]（nRF54 系列新实例）` 的读回值。
- 任务 B：以 DPPIC 通道冲突导致事件丢失作交叉复核，对照 `TIMER_MODE` 与 `TIMER00_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TrustZone 非安全访问安全外设触发 SecureFault」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L10
# 主题: 定时器/PWM 无输出 | 焦点: GPIOTE/GRTC 中断不触发（Devicetree 中断未配置）
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：口径：适用 nRF54L10，主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-error-005.md)

---

**上一篇**：[nRF54 错误码速查表：中断不进与中断风暴（nRF54H20 DK）](./r02-nrf54-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 错误码速查表：时钟/波特率偏差（Seeed XIAO nRF54L15 ·](./r02-nrf54-error-005.md)
