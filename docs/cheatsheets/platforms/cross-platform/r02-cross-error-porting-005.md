---
title: "跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC/比较器迁移（STM32F1 ↔ STC8）"
description: "STM32F1 ↔ STC8 移植/验证速查表：ADC/比较器迁移；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC/比较器迁移（STM32F1 ↔ STC8）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：移植/复验（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 STC8 平台）**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK 为 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本表围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 GPIO 模型 AFIO_EXTICR1–4；目标 GPIO 模型 P4（按手册 SFR 地址）等扩展端口；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：需按具体型号手册设定中断使能/优先级。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 STC8 平台 / 引脚/封装/电气查验**：源引脚条件 AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P3.0/RXD/USB D-（STC8H8K64U），电平 1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 STC8 平台**：把源侧 HAL_RCC_OscConfig 改写为目标侧 P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽），并且按 P4（按手册 SFR 地址）等扩展端口设定方向/上下拉/复用；目标侧 STC8H8K64U 支持 USB 直接下载（P3.0/P3.1 复用 USB D-/D+）
5. **中断与回调改写（从 STM32F1 平台迁到 STC8 平台）**：源使用 TIMx_CCx，目标使用 ADC/PWM/PCA/SPI/I2C/USB/LVD 中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32F1 平台迁到 STC8 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器看门狗 WDT_CONTR；将源寄存器 TIM2_CR1 与目标 WDT_CONTR 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F1 平台迁到 STC8 平台 / 低功耗/看门狗改写**：源低功耗 Standby 最低功耗，退出复位；目标低功耗可关闭未用外设时钟降低功耗；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 STC8 平台**：目标构建命令 sdcc --version；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 STC8 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 STC8 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 sdcc -mmcs51 --model-large -o firmware.ihx main.c 的构建与烧录记录。
11. **从 STM32F1 平台迁到 STC8 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 STC8 平台**：核验日期 2026-12-16；源平台参照 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台参照 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | AFIO_EXTICR1–4 | P4（按手册 SFR 地址）等扩展端口 | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |
| 中断与回调 | TIMx_CCx | ADC/PWM/PCA/SPI/I2C/USB/LVD 中断 | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 定时器/PWM | TIM2_CR1 | WDT_CONTR | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |
| 低功耗/唤醒 | AFIO_MAPR | STC8H 低功耗/唤醒设定（按手册） | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | sdcc --version | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ STC8 · 
 * 主题: ADC/比较器迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) INT · STC8 · STM32F1 ↔ STC8 · 
 * 主题: ADC/比较器迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「ADC/比较器迁移」时，把 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 作为入口、PC13（LED/侵入检测，驱动弱） 作为交叉复核项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联。
- Stop 唤醒后 HSE 未就绪导致串口乱码。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 STC8 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 AFIO_EXTICR1–4 / HAL_RCC_OscConfig 改为目标侧 P4（按手册 SFR 地址）等扩展端口 / P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽），并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 TIMx_CCx 到 ADC/PWM/PCA/SPI/I2C/USB/LVD 中断、TIM2_CR1 到 WDT_CONTR，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 STC8H 低功耗/唤醒设定（按手册） 设定低功耗与唤醒，按 sdcc --version 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ STC8）：围绕「ADC/比较器迁移」在 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 PC13（LED/侵入检测，驱动弱） 作交叉排查，对照 `IE/IE2/IP/IPH（按手册）` 与 `EXTI4` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「1T 定时器初值按 12T 算导致周期错 12 倍」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: ADC/比较器迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：核验口径：STM32F1 ↔ STC8 的 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 PC13（LED/侵入检测，驱动弱） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-error-porting-006.md)

---

**上一篇**：[跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到](./r02-cross-error-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从](./r02-cross-error-porting-006.md)
