---
title: "STM32U0/U5 外设/寄存器速查表：DAC（按型号）（STM32U031C8T6）"
description: "STM32U0/U5 外设/寄存器速查表：DAC（按型号）；适用 STM32U031C8T6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U031C8T6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "STM32U0/U5 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：DAC（按型号）（STM32U031C8T6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U031C8T6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U031C8T6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DAC（按型号）**：关键寄存器/接口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；配置与用法：12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；易错/边界：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC。
2. **定时器/PWM** 寄存器组：TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式；使用要点：PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR；限制条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树；初始化前先确认外设时钟/引脚复用与复位值。
3. **RCC 时钟控制** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；边界条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA / DMAMUX**：关键寄存器/接口 DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；配置与用法：DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；易错/边界：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual。
5. **EXTI / SYSCFG** 寄存器组：SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；使用要点：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；限制条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO** — 配置入口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；边界条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USB**：关键寄存器/接口 USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；配置与用法：USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；易错/边界：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同。
8. **系列专属外设/特性** 寄存器组：各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；U0 超低功耗入门；U5 有 TrustZone、LPBAM、ADC、DAC、运放、USB、FDCAN（按型号）、NeoChrom GPU（U5Gx）；使用要点：先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；限制条件：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树；初始化前先确认外设时钟/引脚复用与复位值。
9. **CAN / FDCAN** — 配置入口 CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；边界条件：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **PWR 低功耗**：关键寄存器/接口 PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；配置与用法：Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；易错/边界：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配。
11. **RCC 时钟树** 寄存器组：RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；使用要点：CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；限制条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；初始化前先确认外设时钟/引脚复用与复位值。
12. **低功耗模式** — 配置入口 PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；边界条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |
| 定时器/PWM | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式 | PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR | APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树 |
| RCC 时钟控制 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR） | HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控 | 不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效 |
| DMA / DMAMUX | DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA | DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7） | DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual |
| EXTI / SYSCFG | SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER | 外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级 | EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除 |
| GPIO | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2 | 模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位 | 复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V |

## 命令 / 代码片段

```c
/* STM32U0/U5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
#include "stm32xx_hal.h"   // 按系列替换为 stm32f4xx_hal.h 等
void board_pin_init(void) {
    __HAL_RCC_GPIOC_CLK_ENABLE();
    GPIO_InitTypeDef io = {0};
    io.Pin  = GPIO_PIN_13;
    io.Mode = GPIO_MODE_OUTPUT_PP;
    io.Pull = GPIO_NOPULL;
    io.Speed = GPIO_SPEED_FREQ_LOW;
    HAL_GPIO_Init(GPIOC, &io);
    HAL_GPIO_WritePin(GPIOC, GPIO_PIN_13, GPIO_PIN_SET);
    // 备注：DAC（按型号）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32U0/U5 的「DAC（按型号）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32U031C8T6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC。
- 边界条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「DAC（按型号）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DAC（按型号）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0456 STM32U575/585 Reference Manual Rev 5
- ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet
- ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation
- STM32U0/U5 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-u0-u5-periph-001](./r01-stm32-u0-u5-periph-001.md)

---

**上一篇**：[STM32U0/U5 外设/寄存器速查表：GPIO 复用与电气（STM32U599NJH6](./r01-stm32-u0-u5-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 外设/寄存器速查表：RTC / 备份域（STM32U083RCT6 · R](./r01-stm32-u0-u5-periph-006.md)
