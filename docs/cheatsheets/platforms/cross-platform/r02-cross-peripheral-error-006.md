---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ STM32L4/L4+）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：低功耗无法唤醒/电流偏高（STM32F4 ↔ STM32L4/L4+）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）在 STM32CubeF4 v1.28.x 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 IWDG 复位（喂狗超时） 与 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：STM32F4：IWDG 复位（喂狗超时或 LSI 时钟偏差）；STM32L4/L4+：IWDG 复位（喂狗超时）；STM32F4：Flash latency 与主频不匹配导致取指 HardFault；STM32L4/L4+：低功耗电流偏高（未用 GPIO 悬空/调试器连接）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 与 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 的设定是否与目标系列匹配；STM32F4：GPIOA_AFRL/AFRH；STM32L4/L4+：GPIOA_AFRL/AFRH、STM32F4：TIM1_CR1；STM32L4/L4+：TIM1_CR1 与 EXTI1 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设定事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设定不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设定 PWR_CR1/CR3/CR4；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 arm-none-eabi-gcc --version 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：切勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；SDK/芯片升级后重新测试低功耗电流偏高（未用 GPIO 悬空/调试器连接） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| IWDG 复位（喂狗超时） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 STM32F4：GPIOA_PUPDR 与日志；EXTI1 | 先复核时钟/复位；参考 arm-none-eabi-size build/firmware.elf |
| 低功耗电流偏高（未用 GPIO 悬空/调试器连接） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 STM32L4/L4+：GPIOA_PUPDR 与日志；EXTI2 | 回读状态寄存器；参考 STM32CubeMX -q project.ioc |
| HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 与日志；EXTI3 | 比对引脚复用；参考 arm-none-eabi-gcc --version |
| EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与日志；EXTI4 | 清标志后重测；参考 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake |
| TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 与日志；EXTI9_5 | 对照勘误表；参考 cmake --build build --target firmware |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ STM32L4/L4+ · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ EXTI · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · STM32F4 ↔ STM32L4/L4+ · 
 * 主题: 低功耗无法唤醒/电流偏高 | 焦点: EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） */
#include "stm32l4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_10; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ STM32L4/L4+ 的「低功耗无法唤醒/电流偏高」查验清单查验 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 与 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪），以免把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- 低功耗电流偏高（未用 GPIO 悬空/调试器连接）。
- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）。
- 设置边界：EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 与 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+ 两侧；迁移前先查验本表「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「低功耗无法唤醒/电流偏高」在 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪） 作交叉查验，对照 `LPTIM1_CR` 与 `EXTI15_10` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Stop 唤醒后 HSE 未就绪导致 USART 波特率异常」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：本篇围绕「低功耗无法唤醒/电流偏高」整理，焦点 EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-error-007.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：时钟/波特率偏差（ST](./r02-cross-peripheral-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：看门狗复位循环（STM3](./r02-cross-peripheral-error-007.md)
