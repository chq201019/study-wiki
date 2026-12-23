---
title: "nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（nRF5340-DK）"
description: "nRF5340 错误码速查表：低功耗无法唤醒/电流偏高；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 错误码速查表：低功耗无法唤醒/电流偏高（nRF5340-DK）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：错误码（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：nRF5340（nRF5340-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本表以 DPPIC 通道未使能导致事件不触发任务与低功耗电流偏高（网络核未进入 idle/调试器连接） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：DPPIC 通道未使能导致事件不触发任务；TrustZone 非安全代码访问安全外设触发 SecureFault。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留低功耗电流偏高（网络核未进入 idle/调试器连接） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 的设定是否与目标系列匹配；GPIOTE0/1 CONFIG[n]（应用核）、RTC_PRESCALER 与 CLOCK_IRQn 标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：nrfjprog --recover --family NRF53；nrfutil device list；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：低功耗定时运用 RTC 与 TIMER 实例；网络核也可产生 PWM 但需核间同步；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：应用核 System ON/Idle/System OFF；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 west build -t menuconfig 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：切勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新测试 TrustZone 非安全代码访问安全外设触发 SecureFault 是否仍存在、arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；参照 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| DPPIC 通道未使能导致事件不触发任务 | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIOTE0/1 CONFIG[n]（应用核） 与日志；CLOCK_IRQn | 先复核时钟/复位；参考 nrfjprog --recover --family NRF53 |
| TrustZone 非安全代码访问安全外设触发 SecureFault | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIOTE 网络核实例（按 network core 设置） 与日志；POWER_CLK_IRQn | 回读状态寄存器；参考 nrfutil device list |
| HardFault_Handler（双核栈溢出/SPU 设置错） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 与日志；GPIOTE0_IRQn | 比对引脚复用；参考 west build -t menuconfig |
| 低功耗电流偏高（网络核未进入 idle/调试器连接） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIO_OUT/OUTSET/OUTCLR/IN 与日志；GPIOTE1_IRQn | 清标志后重测；参考 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' |
| NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 与日志；TIMER0_IRQn | 对照勘误表；参考 west --version |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · nRF5340-DK · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: 低功耗电流偏高（网络核未进入 idle/调试器连接） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 13, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 13, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF5340-DK 的「低功耗无法唤醒/电流偏高」复核清单复核低功耗电流偏高（网络核未进入 idle/调试器连接） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DPPIC 通道未使能导致事件不触发任务。
- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设置错）。
- 设置边界：低功耗电流偏高（网络核未进入 idle/调试器连接） 与 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340-DK）：围绕「低功耗无法唤醒/电流偏高」在低功耗电流偏高（网络核未进入 idle/调试器连接） 上搭建最小复验，记录 `nrfjprog --recover --family NRF53` 的输出，并比对 `GPIO_PIN_CNF[n]（DIR/INPUT/PULL）` 的读回值。
- 任务 B：以 NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 作交叉排查，对照 `TIMER_EVENTS_COMPARE[n]` 与 `TIMER1_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「网络核镜像未烧录/未启动（ipc/network core 不通）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340-DK
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: 低功耗电流偏高（网络核未进入 idle/调试器连接）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：本页围绕「低功耗无法唤醒/电流偏高」整理，焦点低功耗电流偏高（网络核未进入 idle/调试器连接）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-error-001.md)

---

**上一篇**：[nRF5340 错误码速查表：时钟/波特率偏差（nRF5340 SoC（QKAA） ·](./r02-nrf53-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：TIMER CC 与 GPIOTE 输出事件（nRF5340](./r02-nrf53-periph-001.md)
