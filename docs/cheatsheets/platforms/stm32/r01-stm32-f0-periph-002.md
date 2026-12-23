---
title: "STM32F0 外设/寄存器速查表：系列专属外设/特性（STM32F072C8T6）"
description: "STM32F0 外设/寄存器速查表：系列专属外设/特性；适用 STM32F072C8T6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F072C8T6 / STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART"
  - "ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions"
  - "ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F0 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F0 外设/寄存器速查表：系列专属外设/特性（STM32F072C8T6）

> **适用型号/版本**：STM32F0（代表型号：STM32F072C8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F072C8T6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **系列专属外设/特性**：关键寄存器/接口各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；STM32F0 有 Touch Sensing、HDMI-CEC、CAN（F072）、USB（F072）；时钟树较简单（HSI48）；配置与用法：先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；易错/边界：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树。
2. **DMA / DMAMUX** 寄存器组：DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；使用要点：DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；限制条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；初始化前先确认外设时钟/引脚复用与复位值。
3. **DAC（按型号）** — 配置入口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；边界条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **IWDG / WWDG**：关键寄存器/接口 IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR；配置与用法：独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR；易错/边界：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行。
5. **RCC 时钟控制** 寄存器组：RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；使用要点：HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；限制条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效；初始化前先确认外设时钟/引脚复用与复位值。
6. **TIM（通用/高级）** — 配置入口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；边界条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 复用与电气**：关键寄存器/接口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2）；配置与用法：现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射；易错/边界：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同。
8. **LCD / FMC / DCMI / 以太网** 寄存器组：LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；使用要点：LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；限制条件：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂；初始化前先确认外设时钟/引脚复用与复位值。
9. **SPI** — 配置入口 SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；边界条件：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USART / UART**：关键寄存器/接口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；配置与用法：波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；易错/边界：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
11. **Flash / 选项字节** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR；使用要点：等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项；限制条件：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿；初始化前先确认外设时钟/引脚复用与复位值。
12. **RCC 时钟树** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；边界条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 系列专属外设/特性 | 各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；STM32F0 有 Touch Sensing、HDMI-CEC、CAN（F072）、USB（F072）；时钟树较简单（HSI48） | 先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树 | 不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树 |
| DMA / DMAMUX | DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA | DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7） | DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |
| IWDG / WWDG | IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR | 独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR | IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行 |
| RCC 时钟控制 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR） | HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控 | 不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效 |
| TIM（通用/高级） | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口 | 定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列 | 高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出 |

## 命令 / 代码片段

```c
/* STM32F0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：系列专属外设/特性；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32F072C8T6 上落实「系列专属外设/特性」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树。
- 边界条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「系列专属外设/特性」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「系列专属外设/特性」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions
- ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation
- STM32F0 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-f0-periph-001](./r01-stm32-f0-periph-001.md)

---

**上一篇**：[STM32F0 外设/寄存器速查表：EXTI / SYSCFG（STM32F030F4P6](./r01-stm32-f0-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 外设/寄存器速查表：RTC / 备份域（STM32F030R8T6 ·](./r01-stm32-f0-periph-003.md)
