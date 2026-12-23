---
title: "STM32G0 外设/寄存器速查表：USART / UART（STM32G030F6P6）"
description: "STM32G0 外设/寄存器速查表：USART / UART；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.1 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.1 / HAL v1.6.x"
sources:
  - "ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6"
  - "ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation"
  - "STM32G0 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：USART / UART（STM32G030F6P6）

> **适用型号/版本**：STM32G0（代表型号：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.1 / HAL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G030F6P6（STM32G0）
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储/SDK 版本：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.1 / HAL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USART / UART**：关键寄存器/接口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；配置与用法：波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；易错/边界：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
2. **定时器/PWM** 寄存器组：TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式；使用要点：PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR；限制条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树；初始化前先确认外设时钟/引脚复用与复位值。
3. **RCC 时钟控制** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；边界条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **低功耗模式**：关键寄存器/接口 PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；配置与用法：Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；易错/边界：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信。
5. **GPIO** 寄存器组：GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；使用要点：模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；限制条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V；初始化前先确认外设时钟/引脚复用与复位值。
6. **比较器 / 运放 / CORDIC / FMAC** — 配置入口 COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1；带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列）；边界条件：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **CAN / FDCAN**：关键寄存器/接口 CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；配置与用法：CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；易错/边界：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确。
8. **RNG / CRYP / HASH / PKA** 寄存器组：RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；使用要点：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；限制条件：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理；初始化前先确认外设时钟/引脚复用与复位值。
9. **IWDG / WWDG** — 配置入口 IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR；独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR；边界条件：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **I2C**：关键寄存器/接口 I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR）；配置与用法：主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA；易错/边界：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响。
11. **RCC 时钟树** 寄存器组：RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；使用要点：CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；限制条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；初始化前先确认外设时钟/引脚复用与复位值。
12. **EXTI / SYSCFG** — 配置入口 SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；边界条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USART / UART | USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR） | 波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分） | HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同 |
| 定时器/PWM | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式 | PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR | APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树 |
| RCC 时钟控制 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR） | HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控 | 不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效 |
| 低功耗模式 | PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒 | Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位） | 进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信 |
| GPIO | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2 | 模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位 | 复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V |
| 比较器 / 运放 / CORDIC / FMAC | COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1 | 带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列） | 仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM |

## 命令 / 代码片段

```c
/* STM32G0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：USART / UART；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32G0「USART / UART」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32G030F6P6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
- 边界条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「USART / UART」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USART / UART」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions
- ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation
- STM32G0 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-g0-periph-004](./r01-stm32-g0-periph-004.md)

---

**上一篇**：[STM32G0 外设/寄存器速查表：RCC 时钟控制（Nucleo-G071RB](./r01-stm32-g0-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 外设/寄存器速查表：IWDG / WWDG（STM32G071RB ·](./r01-stm32-g0-periph-006.md)
