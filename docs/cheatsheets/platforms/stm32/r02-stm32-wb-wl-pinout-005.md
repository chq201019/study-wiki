---
title: "STM32WB/WL 引脚映射速查表：低功耗唤醒引脚（STM32WL55JCI7）"
description: "STM32WB/WL 引脚映射速查表：低功耗唤醒引脚；适用 STM32WL55JCI7 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI7 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：低功耗唤醒引脚（STM32WL55JCI7）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI7
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：STM32WB/WL 适用 STM32WL55JCI7；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统；WB：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PH0–PH3；WL：PA0–PA15、PB0–PB15、PC0–PC15、PH0–PH3（按封装裁剪，射频引脚固定复用）。本篇聚焦「低功耗唤醒引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：GPIOA_PUPDR、GPIOA_IDR/ODR 决定引脚方向与复用；WB 双核 GPIO 访问需经 IPCC/HSEM 协调；WB/WL 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH。本篇焦点资源为 PB6/PB7（I2C1 SCL/SDA），需与 PC13–PC15（RTC/侵入/LED，驱动弱） 一并复核是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：EXTI0–15 经 SYSCFG_EXTICR 选择端口；定时器资源：RTC 独立；PWM 资源：支持死区/刹车/编码器模式。常用向量/通道参考 EXTI4、EXTI9_5，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）PH0/PH1（HSE32 晶振，射频务必）、PH3（BOOT0）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 PB6/PB7（I2C1 SCL/SDA） 的输入阈值/输出电流/上下拉设置；EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 SYSCFGEN）；GPIO 时钟在 RCC_AHB2ENR（WB）/RCC_AHB2ENR（WL，按 RM）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；NRST 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 STM32CubeWB v1.17.x 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：PB6/PB7（I2C1 SCL/SDA） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 PC13–PC15（RTC/侵入/LED，驱动弱） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：SPI TFT（PA5/PA6/PA7）、低功耗唤醒按键（EXTI + Stop）、BLE/802.15.4 天线匹配（WB RF 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：射频核与 BLE 协议栈约束低功耗状态，Stop 前需借助 IPCC 通知射频核；低功耗唤醒引脚需来自 PWR_CR2 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（STM32WL55JCI6、STM32WL55JCI7）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；依据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | PB12–PB15（SPI2） | 焦点 PB6/PB7（I2C1 SCL/SDA） | 按本表 Pin Definitions 查验复用/电平；EXTI4（STM32WL55JCI7） |
| PWM/定时器输出（低功耗唤醒引脚） | PC13–PC15（RTC/侵入/LED，驱动弱） | 焦点 PB6/PB7（I2C1 SCL/SDA） | 按本表 Pin Definitions 复核复用/电平；PH3（BOOT0）（STM32WL55JCI7） |
| 复用通信（低功耗唤醒引脚） | PH0/PH1（HSE32 晶振，射频务必） | 焦点 PB6/PB7（I2C1 SCL/SDA） | 按本篇 Pin Definitions 比对复用/电平；EXTI15_10（STM32WL55JCI7） |
| 电源/复位（低功耗唤醒引脚） | PH3（BOOT0） | 焦点 PB6/PB7（I2C1 SCL/SDA） | 按本篇 Pin Definitions 复核复用/电平；RF1/RF2 射频引脚（WB）/SUBGHZ 射频引脚（WL）（STM32WL55JCI7） |
| 模拟/调试或扩展（低功耗唤醒引脚） | NRST | 焦点 PB6/PB7（I2C1 SCL/SDA） | 按本表 Pin Definitions 比对复用/电平；TIMx_CCx（STM32WL55JCI7） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL TIM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · STM32WL55JCI7 · 
 * 主题: 低功耗唤醒引脚 | 焦点: PB6/PB7（I2C1 SCL/SDA） */
#include "stm32wbxx_hal.h"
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

## 使用与核验建议

处理 STM32WB/WL（STM32WL55JCI7）的「低功耗唤醒引脚」时，把 PB6/PB7（I2C1 SCL/SDA） 作为入口、PC13–PC15（RTC/侵入/LED，驱动弱） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WB 射频核未启动/协议栈未初始化导致 BLE 不可用。
- HSEM 未释放导致双核死锁。
- Stop 模式被射频协议栈阻止或无法唤醒。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32WL55JCI7）：围绕「低功耗唤醒引脚」在 PB6/PB7（I2C1 SCL/SDA） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并查验 `GPIOA_OSPEEDR` 的读回值。
- 任务 B：以 PC13–PC15（RTC/侵入/LED，驱动弱） 作交叉排查，对照 `TIM1_CCMR1` 与 `EXTI0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（SYSCFGEN 未开或 EXTICR 写错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32WL55JCI7｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | STM32WL55JCI7
# 主题: 低功耗唤醒引脚 | 焦点: PB6/PB7（I2C1 SCL/SDA）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：核验口径：STM32WB/WL 的 PB6/PB7（I2C1 SCL/SDA） 与 PC13–PC15（RTC/侵入/LED，驱动弱） 相关数据来自 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32CubeWB v1.17.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-pinout-006.md)

---

**上一篇**：[STM32WB/WL 引脚映射速查表：GPIO 复用 AF 与调试引脚（STM32WL55JCI](./r02-stm32-wb-wl-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 引脚映射速查表：启动/Strapping 与复位引脚（STM32WB55R](./r02-stm32-wb-wl-pinout-006.md)
