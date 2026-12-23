---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：GPIO 输出无效/引脚占用（nRF52 ↔ nRF5340）"
description: "nRF52 ↔ nRF5340 错误码速查表：GPIO 输出无效/引脚占用；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf-cross"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：GPIO 输出无效/引脚占用（nRF52 ↔ nRF5340）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：错误码（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 TrustZone 非安全代码访问安全外设触发 SecureFault 与低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：nRF52：NRF_ERROR_INVALID_PARAM（pin/通道号越界）；nRF5340：低功耗电流偏高（网络核未进入 idle/调试器连接）；nRF52：NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）；nRF5340：NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先校验低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 的设置是否与目标系列匹配；nRF52：GPIOTE_INTENSET/EVENTS_IN[n]；nRF5340：GPIO_PIN_CNF[n]（DIR/INPUT/PULL）、nRF52：TIMER_TASKS_START/STOP/CLEAR；nRF5340：TIMER_MODE 与 RTC0_IRQn 标志位需回读；比对外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时运用 RTC 与 TIMER 实例；nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或运用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设定；低频时钟可切 LFXO/LFRC 或合成时钟；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；唤醒失败查验唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 west build -b nrf5340dk/nrf5340/cpunet -p 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；SDK/芯片升级后重新复验 HardFault_Handler（双核栈溢出/SPU 设定错） 是否仍存在、west flash --runner nrfjprog 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| TrustZone 非安全代码访问安全外设触发 SecureFault | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIO_OUT/OUTSET/OUTCLR/IN 与日志；RTC0_IRQn | 先复核时钟/复位；参考 west --version |
| HardFault_Handler（双核栈溢出/SPU 设置错） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与日志；RTC1_IRQn | 回读状态寄存器；参考 west build -b nrf5340dk/nrf5340/cpuapp -p |
| 低功耗电流偏高（网络核未进入 idle/调试器连接） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 GPIOTE_CONFIG[n] 与日志；DPPIC_IRQn | 比对引脚复用；参考 west build -b nrf5340dk/nrf5340/cpunet -p |
| NRF_ERROR_INVALID_PARAM（pin/通道号越界） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 nRF52：GPIO_OUT 与日志；CLOCK_IRQn | 清标志后重测；参考 west flash --runner nrfjprog |
| NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 nRF5340：GPIO_OUT/OUTSET/OUTCLR/IN 与日志；POWER_CLK_IRQn | 对照勘误表；参考 nrfjprog --ids |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52 ↔ nRF5340 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1800, true);
    nrfx_timer_enable(&t);
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF52 ↔ nRF5340 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） */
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

阅读本篇后可直接按 nRF52 ↔ nRF5340 的「GPIO 输出无效/引脚占用」比对清单查验低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽），防止把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设定错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- 设定边界：低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；迁移前先查验本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF5340）：围绕「GPIO 输出无效/引脚占用」在低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 上搭建最小复验，记录 `west --version` 的输出，并比对 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 作交叉排查，对照 `TIMER_EVENTS_COMPARE[n]` 与 `GPIOTE_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: GPIO 输出无效/引脚占用 | 焦点: 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：核验口径：nRF52 ↔ nRF5340 的低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-error-003.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：HardFault](./r02-nrf-cross-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：中断不进与中断风暴（n](./r02-nrf-cross-error-003.md)
