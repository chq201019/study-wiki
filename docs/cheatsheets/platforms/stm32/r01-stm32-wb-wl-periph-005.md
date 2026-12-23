---
title: "STM32WB/WL 外设/寄存器速查表：USB（STM32WB55CGU6）"
description: "STM32WB/WL 外设/寄存器速查表：USB；适用 STM32WB55CGU6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：USB（STM32WB55CGU6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55CGU6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB**：关键寄存器/接口 USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；配置与用法：USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；易错/边界：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同。
2. **比较器 / 运放 / CORDIC / FMAC** 寄存器组：COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1；使用要点：带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列）；限制条件：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM；初始化前先确认外设时钟/引脚复用与复位值。
3. **LCD / FMC / DCMI / 以太网** — 配置入口 LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；边界条件：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO**：关键寄存器/接口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；配置与用法：模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；易错/边界：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V。
5. **Flash 与启动** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；使用要点：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；限制条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **TIM（通用/高级）** — 配置入口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；边界条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RTC / 备份域**：关键寄存器/接口 RTC_TR / RTC_DR / RTC_CR / RTC_PRER / RTC_ISR；RCC_BDCR；配置与用法：日历/闹钟/周期唤醒/时间戳；LSE 32.768kHz；备份寄存器与防篡改（部分）；易错/边界：备份域写保护需解除 DBP；LSE 起振与负载电容；VBAT 供电与电池切换。
8. **DAC（按型号）** 寄存器组：DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；使用要点：12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；限制条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；初始化前先确认外设时钟/引脚复用与复位值。
9. **EXTI / SYSCFG** — 配置入口 SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；边界条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USART / UART**：关键寄存器/接口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；配置与用法：波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；易错/边界：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
11. **I2C** 寄存器组：I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR）；使用要点：主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA；限制条件：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响；初始化前先确认外设时钟/引脚复用与复位值。
12. **PWR 低功耗** — 配置入口 PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；边界条件：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USB | USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_* | USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件 | USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同 |
| 比较器 / 运放 / CORDIC / FMAC | COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1 | 带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列） | 仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM |
| LCD / FMC / DCMI / 以太网 | LTDC_* / DCMI_* / FMC_* / ETH_MAC_* | LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列） | 高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂 |
| GPIO | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2 | 模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位 | 复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V |
| Flash 与启动 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR） | Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动 | 误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同 |
| TIM（通用/高级） | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口 | 定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列 | 高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出 |

## 命令 / 代码片段

```c
/* STM32WB/WL GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：USB；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32WB/WL 的「USB」核对：先确认供电/共地与 STM32WB55CGU6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同。
- 边界条件：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「USB」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0434 STM32WB55xx Reference Manual Rev 9
- ST RM0461 STM32WL55xx Reference Manual Rev 6
- ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL
- STM32WB/WL Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-wb-wl-periph-006](./r01-stm32-wb-wl-periph-006.md)

---

**上一篇**：[STM32WB/WL 外设/寄存器速查表：Flash 与启动（STM32WLE5CCU6 · R](./r01-stm32-wb-wl-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 外设/寄存器速查表：DMA / DMAMUX（STM32WB5MMG](./r01-stm32-wb-wl-periph-006.md)
