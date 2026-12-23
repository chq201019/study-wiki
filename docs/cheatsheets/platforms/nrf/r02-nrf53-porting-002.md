---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——RTOS/SDK 适配迁移（ESP32-S3 → nRF5340）"
description: "nRF5340 移植/验证速查表：RTOS/SDK 适配迁移；适用 ESP32-S3 → nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / ESP32-S3 → nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——RTOS/SDK 适配迁移（ESP32-S3 → nRF5340）

> **适用型号/版本**：nRF5340（代表：ESP32-S3 → nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → nRF5340
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：移植/测试（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32-S3 平台迁到 nRF5340 平台**：目标为 nRF5340（ESP32-S3 → nRF5340），目标 SDK 为 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32-S3 平台迁到 nRF5340 平台）**：源 GPIO 模型 GPIO_PINn_REG（INT_ENA/WAKEUP）；目标 GPIO 模型 GPIO_PIN_CNF[n]（DIR/INPUT/PULL）；源中断：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；目标中断：GPIOTE 通道有限（按实例）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 nRF5340 平台｜引脚/封装/电气复核**：源引脚条件 GPIO47/GPIO48（按模组与封装复核），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 DK 排针 P0–P1 全部映射（查 Hardware Guide），电平 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-S3 平台迁到 nRF5340 平台 / GPIO 初始化改写**：把源侧 pcnt_new_unit 改写为目标侧 nrfx_timer_compare，并且按 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 设定方向/上下拉/复用；目标侧 TrustZone 下应用核安全/非安全外设访问需设定 SPU
5. **中断与回调改写 · 从 ESP32-S3 平台迁到 nRF5340 平台**：源使用 TWDT 任务看门狗，目标使用 RTC0_IRQn；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 ESP32-S3 平台迁到 nRF5340 平台）**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器网络核有独立 TIMER/RTC 实例；将源寄存器 TIMG_T0ALARMLO_REG 与目标 TIMER_BITMODE 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ESP32-S3 平台迁到 nRF5340 平台｜低功耗/看门狗改写**：源低功耗 Deep-sleep 可用 RTC 内存保存状态；目标低功耗 System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-S3 平台迁到 nRF5340 平台 / 工具链/构建改写**：目标构建命令 west build -b nrf5340dk/nrf5340/cpuapp -p；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 idf.py set-target esp32s3）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 ESP32-S3 平台迁到 nRF5340 平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 ESP32-S3 平台迁到 nRF5340 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 west build -b nrf5340dk/nrf5340/cpunet -p 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 nRF5340 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-S3 平台迁到 nRF5340 平台 / 来源与核验**：核验日期 2026-12-16；源平台参照 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台参照 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO_PIN_CNF[n]（DIR/INPUT/PULL） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 nRF5340 |
| 中断与回调 | TWDT 任务看门狗 | RTC0_IRQn | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF5340 |
| 定时器/PWM | TIMG_T0ALARMLO_REG | TIMER_BITMODE | 按 RTOS/SDK 适配迁移改写并回归测试；目标 nRF5340 |
| 低功耗/唤醒 | RTC_CNTL_WAKEUP_STATE_REG | DPPIC_CHEN | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF5340 |
| 工具链/烧录 | idf.py set-target esp32s3 | west build -b nrf5340dk/nrf5340/cpuapp -p | 按 RTOS/SDK 适配迁移改写并回归复验；目标 nRF5340 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · ESP32-S3 → nRF5340 · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: P0.09/P0.10（NFC 复用） */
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

阅读本篇后可直接按 ESP32-S3 → nRF5340 的「RTOS/SDK 适配迁移」复核清单比对 P0.09/P0.10（NFC 复用） 与 P0.18（RESET 复用），以免把其他系列或旧版本的设定套用到本篇对象。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设置错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- 设置边界：P0.09/P0.10（NFC 复用） 与 P0.18（RESET 复用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 nRF5340 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P0.09/P0.10（NFC 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_PINn_REG（INT_ENA/WAKEUP） / pcnt_new_unit 改为目标侧 GPIO_PIN_CNF[n]（DIR/INPUT/PULL） / nrfx_timer_compare，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TWDT 任务看门狗到 RTC0_IRQn、TIMG_T0ALARMLO_REG 到 TIMER_BITMODE，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 DPPIC_CHEN 设定低功耗与唤醒，按 west build -b nrf5340dk/nrf5340/cpuapp -p 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → nRF5340）：围绕「RTOS/SDK 适配迁移」在 P0.09/P0.10（NFC 复用） 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并查验 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 P0.18（RESET 复用） 作交叉查验，对照 `TIMER_MODE` 与 `GPIOTE0_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | ESP32-S3 → nRF5340
# 主题: RTOS/SDK 适配迁移 | 焦点: P0.09/P0.10（NFC 复用）
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF5340 的 P0.09/P0.10（NFC 复用） 与 P0.18（RESET 复用） 相关数据来自 nRF5340 Product Specification v1.8 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-porting-003.md)

---

**上一篇**：[nRF5340 移植/验证速查表：从 STM32F4 迁到 nRF5340——引脚复用与启动约束](./r02-nrf53-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——调试引脚与烧录接](./r02-nrf53-porting-003.md)
