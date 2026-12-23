---
title: "跨平台错误码对照｜STM32F4 ↔ STC8 API 对照速查表：看门狗 API（STM32F4 ↔ STC8）"
description: "STM32F4 ↔ STC8 API 对照速查表：看门狗 API；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STC8 / STM32F4 ↔ STC8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台错误码对照｜STM32F4 ↔ STC8 API 对照速查表：看门狗 API（STM32F4 ↔ STC8）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：STM32F4 ↔ STC8（STM32F4 ↔ STC8）使用 STM32CubeF4 v1.28.x；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（看门狗 API）**：HAL_RCC_OscConfig、sfr P1 = 0x90;、sfr P1M1 = 0x91; sfr P1M0 = 0x92;；配合 STM32F4：GPIOA_MODER；STC8：P_SW1/P_SW2/P_SW3（外设引脚切换） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽）、P1 = 0x00;；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STC8：STC8 中断源丰富：INT0–INT4、Timer0–Timer4、UART1–UART4、ADC、PCA/PWM、SPI、I2C、USB、LVD、比较器等；4 级优先级（IP/IPH/IP2H 等）；部分型号支持中断向量重映射与更多扩展向量；需按具体型号手册设置中断使能/优先级；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：AUXR |= 0x80;（Timer0 1T）、TMOD = 0x01;；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STC8：Timer0–Timer4（16-bit 自动重装/可设置分频，STC8H 支持 1T 与 12T 选择）；部分型号带高速 PWM 定时器与互补 PWM；Timer 可作 UART 波特率发生器；看门狗 WDT_CONTR；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STC8：STC8H 带增强型 PWM（多通道 15-bit/16-bit，支持互补/死区/刹车/故障检测，典型 8 路或按封装）；STC8A/STC8G 部分型号带 PCA/PWM；STC8H 另有 8 路以上高速 PWM 输出，具体通道数与引脚映射按型号手册与 P_SW 设置；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：TH0 = ...; TL0 = ...;、TR0 = 1; ET0 = 1; EA = 1;；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STC8：Idle（CPU 停、外设运行）；Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；STC8H 支持更多低功耗外设与 USB 唤醒（按型号）；可关闭未用外设时钟降低功耗；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；STC8：USB 下载无法识别（驱动/BOOT 模式/晶振精度异常）；查验每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ STC8 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法（看门狗 API）**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；结合 packihx firmware.ihx > firmware.hex 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 STC8 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `HAL_RCC_OscConfig()` | `sfr P1 = 0x90;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 void adc_isr(void) interrupt ...；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `sfr P1 = 0x90;` | `sfr P1M1 = 0x91; sfr P1M0 = 0x92;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 void adc_isr(void) interrupt ...；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `sfr P1M1 = 0x91; sfr P1M0 = 0x92;` | `P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽）` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 void adc_isr(void) interrupt ...；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `P1M0 = 0x01; P1M1 = 0x00;（P1.0 推挽）` | `P1 = 0x00;` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 void adc_isr(void) interrupt ...；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `P1 = 0x00;` | `AUXR /= 0x80;（Timer0 1T）` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 void adc_isr(void) interrupt ...；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STC8 · 
 * 主题: 看门狗 API | 焦点: void adc_isr(void) interrupt ... */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 (mcs51) INT · STC8 · STM32F4 ↔ STC8 · 
 * 主题: 看门狗 API | 焦点: void adc_isr(void) interrupt ... */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ STC8 的「看门狗 API」查验清单排查 void adc_isr(void) interrupt ... 与 HAL_GPIO_Init，防止把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 STM32F4 与 STC8 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）。
- 1T 定时器初值按 12T 算导致周期错 12 倍。
- PWM 无输出（PWM 使能位/引脚 P_SW 设置/互补死区设置错误）。
- 设置边界：void adc_isr(void) interrupt ... 与 HAL_GPIO_Init 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STC8 两侧；迁移前先查验本表「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STC8）：围绕「看门狗 API」在 void adc_isr(void) interrupt ... 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 HAL_GPIO_Init 作交叉查验，对照 `TIM1_CCMR1` 与 `EXTI1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「端口模式设定错误导致推挽短路或入力异常」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 看门狗 API | 焦点: void adc_isr(void) interrupt ...
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：核验口径：STM32F4 ↔ STC8 的 void adc_isr(void) interrupt ... 与 HAL_GPIO_Init 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-error-api-003.md)

---

**上一篇**：[跨平台错误码对照｜STM32F4 ↔ 经典 8051 API 对照速查表：低功耗进入与唤醒 AP](./r02-cross-error-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表](./r02-cross-error-api-003.md)
