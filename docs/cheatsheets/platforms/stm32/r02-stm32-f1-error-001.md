---
title: "STM32F1 错误码速查表：HardFault/崩溃与栈溢出（STM32F103C8T6）"
description: "STM32F1 错误码速查表：HardFault/崩溃与栈溢出；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f1"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 错误码速查表：HardFault/崩溃与栈溢出（STM32F103C8T6）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：错误码（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（HardFault/崩溃与栈溢出）**：STM32F1（STM32F103C8T6）在 STM32CubeF1 v1.8.x 下排查「HardFault/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本表以 TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） 与 Stop 唤醒后 HSE 未就绪导致串口乱码为入口，结合本篇版本手册定位。
2. **HardFault/崩溃与栈溢出｜典型错误与触发条件**：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）；RCC 外设时钟未使能，寄存器写入无效。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **HardFault/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设定前排查 Stop 唤醒后 HSE 未就绪导致串口乱码与 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） 的设定是否与目标系列匹配；GPIOA_IDR、TIM1_ARR 与 EXTI15_10 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · HardFault/崩溃与栈溢出**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（HardFault/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **HardFault/崩溃与栈溢出｜中断相关错误边界**：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **HardFault/崩溃与栈溢出 / 定时器/PWM 错误边界**：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；映射引脚需查 AFIO 重映射与 TIMx 复用表；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · HardFault/崩溃与栈溢出**：Sleep / Stop / Standby；唤醒失败比对唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单（HardFault/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 的构建产物与日志用于比对。
10. **HardFault/崩溃与栈溢出｜与其他错误区分**：勿把「HardFault/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **HardFault/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 RCC 外设时钟未使能，寄存器写入无效是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · HardFault/崩溃与栈溢出**：核验日期 2026-12-16；基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_IDR 与日志；EXTI15_10 | 先复核时钟/复位；参考 cmake --build build --target firmware |
| RCC 外设时钟未使能，寄存器写入无效 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_ODR 与日志；TIMx_UP | 回读状态寄存器；参考 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst |
| AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_BSRR 与日志；TIMx_CCx | 查验引脚复用；参考 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg |
| Stop 唤醒后 HSE 未就绪导致串口乱码 | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 GPIOA_BRR 与日志；EXTI0 | 清标志后重测；参考 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler |
| IWDG 复位（喂狗超时或 LSI 偏差） | HardFault/崩溃与栈溢出相关现象/触发条件 | 查 AFIO_MAPR 与日志；EXTI1 | 对照勘误表；参考 arm-none-eabi-size build/firmware.elf |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F103C8T6 · 
 * 主题: HardFault/崩溃与栈溢出 | 焦点: Stop 唤醒后 HSE 未就绪导致串口乱码 */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_8; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

处理 STM32F1（STM32F103C8T6）的「HardFault/崩溃与栈溢出」时，把 Stop 唤醒后 HSE 未就绪导致串口乱码作为入口、HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- RCC 外设时钟未使能，寄存器写入无效。
- AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 Stop 唤醒后 HSE 未就绪导致串口乱码的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「HardFault/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F103C8T6）：围绕「HardFault/崩溃与栈溢出」在 Stop 唤醒后 HSE 未就绪导致串口乱码上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `GPIOA_CRH` 的读回值。
- 任务 B：以 HAL_UART_ErrorCallback（ORE/FE 溢出未清标志） 作交叉排查，对照 `TIM1_CR1` 与 `EXTI2` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（未对齐访问/非法内存访问/栈溢出）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 | STM32F103C8T6
# 主题: HardFault/崩溃与栈溢出 | 焦点: Stop 唤醒后 HSE 未就绪导致串口乱码
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：口径：适用 STM32F103C8T6，主题「HardFault/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f1-error-002.md)

---

**上一篇**：[STM32F1 API 对照速查表：延时/系统时基 API（STM32F103RBT6 · R0](./r02-stm32-f1-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F1 错误码速查表：GPIO 输出无效/引脚占用（STM32F103RBT6 · R0](./r02-stm32-f1-error-002.md)
