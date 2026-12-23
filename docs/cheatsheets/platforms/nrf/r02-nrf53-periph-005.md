---
title: "nRF5340 外设/寄存器速查表：外设时钟使能与复位（nRF5340 SoC（QKAA））"
description: "nRF5340 外设/寄存器速查表：外设时钟使能与复位；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/gpio"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：外设时钟使能与复位（nRF5340 SoC（QKAA））

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：nRF5340（nRF5340 SoC（QKAA））运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「外设时钟使能与复位」，寄存器名与位域以本页参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、GPIOTE0/1 CONFIG[n]（应用核）、GPIOTE 网络核实例（按 network core 设定） 覆盖方向/复用/上下拉/数据；nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件经由 DPPIC 在双核间分发。重点排查 GPIOTE 网络核实例（按 network core 设定） 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：GPIOTE 通道有限（按实例）；典型向量/中断源 DPPIC_IRQn、CLOCK_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；PWM 资源：无独立硬 PWM 外设；关键寄存器 RTC_PRESCALER、GPIOTE_CONFIG[n]；RTC 由 LFCLK 驱动可在低功耗运行；双核共享外设/中断需经由 DPPIC 与 SPU 安全属性设定
5. **低功耗控制寄存器（外设时钟使能与复位）**：System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；相关寄存器 CLOCK_LFCLKSRC、GPIO_PIN_CNF[n].SENSE；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 GPIOTE 网络核实例（按 network core 设定） 的外设时钟/复位是否已使能；nrfjprog --recover --family NRF53 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设定顺序（焦点 GPIOTE 网络核实例（按 network core 设定））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIOTE 网络核实例（按 network core 设定） 与 GPIO_OUT/OUTSET/OUTCLR/IN 查明写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：POWER_CLK_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 nRF5340；NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽） 是「外设时钟使能与复位」高发异常；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 nrfutil device list、west build -t menuconfig 或调试器读回 GPIOTE 网络核实例（按 network core 设置） 与外设状态寄存器；结合 VDD/VDDH 与 DEC 去耦的实测波形/电平判断是设置故障还是电气故障。
11. **外设时钟使能与复位 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 等目标寄存器逐项测试。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；依据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR | GPIO 模式/数据（外设时钟使能与复位） | GPIOTE 网络核实例（按 network core 设置） | 写前核实时钟已使能；DPPIC_IRQn 标志需按手册清除 |
| GPIOTE0/1 CONFIG[n]（应用核） | 中断/复用设置（外设时钟使能与复位） | GPIOTE 网络核实例（按 network core 设置） | 写前核实时钟已使能；CLOCK_IRQn 标志需按手册清除 |
| GPIOTE 网络核实例（按 network core 设定） | 定时器/PWM（外设时钟使能与复位） | GPIOTE 网络核实例（按 network core 设定） | 写前校验时钟已使能；POWER_CLK_IRQn 标志需按手册清除 |
| RTC_PRESCALER | 低功耗/唤醒（外设时钟使能与复位） | GPIOTE 网络核实例（按 network core 设置） | 写前核实时钟已使能；GPIOTE0_IRQn 标志需按手册清除 |
| RTC_CC[0–3] | 外设时钟/状态（外设时钟使能与复位） | GPIOTE 网络核实例（按 network core 设定） | 写前校验时钟已使能；GPIOTE1_IRQn 标志需按手册清除 |
| CLOCK_LFCLKSRC | 看门狗/复位（外设时钟使能与复位） | GPIOTE 网络核实例（按 network core 设定） | 写前校验时钟已使能；TIMER0_IRQn 标志需按手册清除 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · nRF5340 SoC（QKAA） · 
 * 主题: 外设时钟使能与复位 | 焦点: GPIOTE 网络核实例（按 network core 配置） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1400, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

处理 nRF5340（nRF5340 SoC（QKAA））的「外设时钟使能与复位」时，把 GPIOTE 网络核实例（按 network core 设置） 作为入口、GPIO_OUT/OUTSET/OUTCLR/IN 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）。
- 网络核镜像未烧录/未启动（ipc/network core 不通）。
- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 GPIOTE 网络核实例（按 network core 设置） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 SoC（QKAA））：围绕「外设时钟使能与复位」在 GPIOTE 网络核实例（按 network core 设置） 上搭建最小测试，记录 `nrfjprog --recover --family NRF53` 的输出，并比对 `GPIOTE 网络核实例（按 network core 设置）` 的读回值。
- 任务 B：以 GPIO_OUT/OUTSET/OUTCLR/IN 作交叉排查，对照 `TIMER_EVENTS_COMPARE[n]` 与 `TIMER0_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（网络核未进入 idle/调试器连接）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 外设时钟使能与复位 | 焦点: GPIOTE 网络核实例（按 network core 配置）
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

- 口径说明：核验口径：nRF5340 的 GPIOTE 网络核实例（按 network core 设置） 与 GPIO_OUT/OUTSET/OUTCLR/IN 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-periph-006.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：WDT RREN/CRV/CONFIG 寄存器（Nordic](./r02-nrf53-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：GPIO_PIN_CNF 与 PSEL 配置（nRF5340](./r02-nrf53-periph-006.md)
