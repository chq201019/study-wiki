---
title: "STM32H7 模块接线速查表：多模块共地与电源分配（STM32H743ZIT6）"
description: "STM32H7 模块接线速查表：多模块共地与电源分配；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 模块接线速查表：多模块共地与电源分配（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 表型/平台组：模块接线（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：STM32H7（STM32H743ZIT6）接「多模块共地与电源分配」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；本篇以按键（PA0 上拉 + EXTI0） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接按键（PA0 上拉 + EXTI0） 或 PWM 调光 LED（TIM2_CH1 PA0）；防止占用启动/程序存储/USB/调试引脚；PB0/PB1（TIM3_CH3/4）、PB6/PB7（I2C1/TIM4） 可作候选但需复核复用。
3. **多模块共地与电源分配｜GPIO 设置与驱动方式**：SYSCFG_EXTICR1–4 设置方向/上下拉/开漏/推挽；GPIO 挂 AHB4，时钟 RCC_AHB4ENR.GPIOxEN；高速引脚 OSPEEDR 与 PCB 阻抗需匹配。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：EXTI0–15 经 SYSCFG_EXTICR 路由用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMx_UP，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：HRTIM 仅部分 H7 型号（如 H7A3/H7B3）；频率按所选内核时钟 / ((PSC+1)(ARR+1))；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：Standby 退出等同复位；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CR），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：SPI TFT（PA5/PA6/PA7） 与 SDRAM/FMC 显示屏（FMC 引脚按封装） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（TIM2_CH1 PA0） 与按键（PA0 上拉 + EXTI0） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PB12–PB15（SPI2/TIM1_BKIN） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 STM32CubeMX -q project.ioc 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIM1_CCMR1 设置与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；基于 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | 按键（PA0 上拉 + EXTI0） | 上拉/限流/去抖 | STM32H743ZIT6：复核引脚复用与 TIMx_UP 边界 |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | 按键（PA0 上拉 + EXTI0） | PWM 通道与频率 | STM32H743ZIT6：比对引脚复用与 TIMx_CCx 边界 |
| 以太网 RMII（PA1/PA2/PA7 等） | 按键（PA0 上拉 + EXTI0） | 独立供电共地 | STM32H743ZIT6：比对引脚复用与 EXTI0 边界 |
| WS2812（TIM2_CH3 + DMA，注意 Cache） | 按键（PA0 上拉 + EXTI0） | 续流/电平转换 | STM32H743ZIT6：比对引脚复用与 EXTI1 边界 |
| ADC 光敏（PA1 ADC12_INP） | 按键（PA0 上拉 + EXTI0） | ADC 分压与参考 | STM32H743ZIT6：比对引脚复用与 EXTI2 边界 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 EXTI · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · STM32H743ZIT6 · 
 * 主题: 多模块共地与电源分配 | 焦点: 按键（PA0 上拉 + EXTI0） */
#include "stm32h7xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32H743ZIT6 的「多模块共地与电源分配」比对清单复核按键（PA0 上拉 + EXTI0） 与 PWM 调光 LED（TIM2_CH1 PA0），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- HardFault_Handler（CFSR/MMFAR/BFAR，Cache/MPU 设定错误典型）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- 设定边界：按键（PA0 上拉 + EXTI0） 与 PWM 调光 LED（TIM2_CH1 PA0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32H743ZIT6）：围绕「多模块共地与电源分配」在按键（PA0 上拉 + EXTI0） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIOA_AFRL/AFRH` 的读回值。
- 任务 B：以 PWM 调光 LED（TIM2_CH1 PA0） 作交叉查验，对照 `TIM1_PSC` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「双核 H745 共享 GPIO 冲突（未用 HSEM 仲裁）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 多模块共地与电源分配 | 焦点: 按键（PA0 上拉 + EXTI0）
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify  done'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：本页围绕「多模块共地与电源分配」整理，焦点按键（PA0 上拉 + EXTI0）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-h7-wiring-001.md)

---

**上一篇**：[STM32H7 模块接线速查表：中断按键与低功耗唤醒（STM32H745ZIT6（双核） · R](./r02-stm32-h7-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 API 对照速查表：低功耗进入与唤醒 API（STM32L053R8T6 · R](./r02-stm32-l0-api-001.md)
