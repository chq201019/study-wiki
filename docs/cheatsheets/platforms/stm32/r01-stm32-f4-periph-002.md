---
title: "STM32F4 外设/寄存器速查表：定时器/PWM（STM32F411CEU6 (BlackPill)）"
description: "STM32F4 外设/寄存器速查表：定时器/PWM；适用 STM32F411CEU6 (BlackPill) 与 STM32CubeF4 v1.28.0 / HAL v1.28.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F411CEU6 (BlackPill) / STM32CubeF4 v1.28.0 / HAL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19"
  - "ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation"
  - "STM32F4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：定时器/PWM（STM32F411CEU6 (BlackPill)）

> **适用型号/版本**：STM32F4（代表型号：STM32F411CEU6 (BlackPill)）｜ **SDK/工具链**：STM32CubeF4 v1.28.0 / HAL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F411CEU6 (BlackPill)（STM32F4）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储/SDK 版本：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.0 / HAL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM**：关键寄存器/接口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式；配置与用法：PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR；易错/边界：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树。
2. **SPI** 寄存器组：SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；使用要点：主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；限制条件：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO；初始化前先确认外设时钟/引脚复用与复位值。
3. **RCC 时钟控制** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；边界条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EXTI / SYSCFG**：关键寄存器/接口 SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；配置与用法：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；易错/边界：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除。
5. **CAN / FDCAN** 寄存器组：CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；使用要点：CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；限制条件：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确；初始化前先确认外设时钟/引脚复用与复位值。
6. **USART / UART** — 配置入口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；边界条件：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / 运放 / CORDIC / FMAC**：关键寄存器/接口 COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1；配置与用法：带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列）；易错/边界：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM。
8. **GPIO 复用与电气** 寄存器组：GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2）；使用要点：现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射；限制条件：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **DMA / DMAMUX** — 配置入口 DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；边界条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RNG / CRYP / HASH / PKA**：关键寄存器/接口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；配置与用法：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；易错/边界：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理。
11. **SYSCFG / AFIO / 封装** 寄存器组：SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；使用要点：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；限制条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟；初始化前先确认外设时钟/引脚复用与复位值。
12. **低功耗模式** — 配置入口 PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；边界条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 定时器/PWM | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式 | PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR | APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树 |
| SPI | SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR | 主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求 | NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO |
| RCC 时钟控制 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR） | HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控 | 不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效 |
| EXTI / SYSCFG | SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER | 外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级 | EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除 |
| CAN / FDCAN | CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC | CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式 | 需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确 |
| USART / UART | USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR） | 波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分） | HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同 |

## 命令 / 代码片段

```c
/* STM32F4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：定时器/PWM；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32F4「定时器/PWM」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32F411CEU6 (BlackPill) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树。
- 边界条件：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「定时器/PWM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器/PWM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation
- STM32F4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-f4-periph-001](./r01-stm32-f4-periph-001.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32](./r01-stm32-f4-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：GPIO 复用与电气（STM32F429ZIT6](./r01-stm32-f4-periph-003.md)
