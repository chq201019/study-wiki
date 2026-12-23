---
title: "STM32H7 外设/寄存器速查表：USART / UART（STM32H743ZIT6）"
description: "STM32H7 外设/寄存器速查表：USART / UART；适用 STM32H743ZIT6 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：USART / UART（STM32H743ZIT6）

> **适用型号/版本**：STM32H7（代表型号：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H743ZIT6（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USART / UART**：关键寄存器/接口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；配置与用法：波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；易错/边界：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
2. **TIM（通用/高级）** 寄存器组：TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；使用要点：定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；限制条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出；初始化前先确认外设时钟/引脚复用与复位值。
3. **比较器 / 运放 / CORDIC / FMAC** — 配置入口 COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1；带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列）；边界条件：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EXTI / SYSCFG**：关键寄存器/接口 SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；配置与用法：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；易错/边界：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除。
5. **Flash 与启动** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；使用要点：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；限制条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **CAN / FDCAN** — 配置入口 CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；边界条件：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SYSCFG / AFIO / 封装**：关键寄存器/接口 SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；配置与用法：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；易错/边界：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟。
8. **RCC 时钟树** 寄存器组：RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；使用要点：CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；限制条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；初始化前先确认外设时钟/引脚复用与复位值。
9. **LCD / FMC / DCMI / 以太网** — 配置入口 LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；边界条件：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RNG / CRYP / HASH / PKA**：关键寄存器/接口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；配置与用法：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；易错/边界：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理。
11. **低功耗模式** 寄存器组：PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；使用要点：Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；限制条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；初始化前先确认外设时钟/引脚复用与复位值。
12. **DMA / DMAMUX** — 配置入口 DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；边界条件：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USART / UART | USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR） | 波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分） | HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同 |
| TIM（通用/高级） | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口 | 定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列 | 高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出 |
| 比较器 / 运放 / CORDIC / FMAC | COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1 | 带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列） | 仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM |
| EXTI / SYSCFG | SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER | 外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级 | EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除 |
| Flash 与启动 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR） | Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动 | 误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同 |
| CAN / FDCAN | CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC | CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式 | 需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确 |

## 命令 / 代码片段

```c
/* STM32H7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

阅读顺序建议：先看 12 个核心要点建立 STM32H7「USART / UART」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32H743ZIT6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
- 边界条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「USART / UART」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USART / UART」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions
- ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation
- STM32H7 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-h7-periph-004](./r01-stm32-h7-periph-004.md)

---

**上一篇**：[STM32H7 外设/寄存器速查表：GPIO 复用与电气（Nucleo-H743ZI2 · R0](./r01-stm32-h7-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 外设/寄存器速查表：低功耗模式（STM32H750VBT6）](./r01-stm32-h7-periph-006.md)
