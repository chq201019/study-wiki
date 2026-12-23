---
title: "STM32L1 外设/寄存器速查表：TIM（通用/高级）（STM32L162ZET6）"
description: "STM32L1 外设/寄存器速查表：TIM（通用/高级）；适用 STM32L162ZET6 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L162ZET6 / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：TIM（通用/高级）（STM32L162ZET6）

> **适用型号/版本**：STM32L1（代表型号：STM32L162ZET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L162ZET6（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TIM（通用/高级）**：关键寄存器/接口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；配置与用法：定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；易错/边界：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出。
2. **EXTI / SYSCFG** 寄存器组：SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；使用要点：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；限制条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；初始化前先确认外设时钟/引脚复用与复位值。
3. **Flash / 选项字节** — 配置入口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR；等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项；边界条件：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **比较器 / 运放 / CORDIC / FMAC**：关键寄存器/接口 COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1；配置与用法：带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列）；易错/边界：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM。
5. **RCC 时钟树** 寄存器组：RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；使用要点：CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；限制条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；初始化前先确认外设时钟/引脚复用与复位值。
6. **DAC（按型号）** — 配置入口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；边界条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **CAN / FDCAN**：关键寄存器/接口 CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；配置与用法：CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；易错/边界：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确。
8. **Flash 与启动** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；使用要点：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；限制条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **GPIO 复用与电气** — 配置入口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2）；现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射；边界条件：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC**：关键寄存器/接口 ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；配置与用法：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；易错/边界：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦。
11. **定时器/PWM** 寄存器组：TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式；使用要点：PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR；限制条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO** — 配置入口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；边界条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| TIM（通用/高级） | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口 | 定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列 | 高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出 |
| EXTI / SYSCFG | SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER | 外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级 | EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除 |
| Flash / 选项字节 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR | 等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项 | 不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿 |
| 比较器 / 运放 / CORDIC / FMAC | COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1 | 带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列） | 仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM |
| RCC 时钟树 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL） | CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容 | Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置 |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |

## 命令 / 代码片段

```c
/* STM32L1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：TIM（通用/高级）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32L1「TIM（通用/高级）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32L162ZET6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出。
- 边界条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「TIM（通用/高级）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「TIM（通用/高级）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation
- STM32L1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-l1-periph-002](./r01-stm32-l1-periph-002.md)

---

**上一篇**：[STM32L1 外设/寄存器速查表：IWDG / WWDG（STM32L152RET6 · R0](./r01-stm32-l1-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 引脚映射速查表：电气与驱动能力（STM32L1）（STM32L151CBT6](./r01-stm32-l1-pinout-001.md)
