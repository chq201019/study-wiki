---
title: "STM32F4 外设/寄存器速查表：EXTI / SYSCFG（STM32F407VGT6）"
description: "STM32F4 外设/寄存器速查表：EXTI / SYSCFG；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.0 / HAL v1.28.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.0 / HAL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19"
  - "ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation"
  - "STM32F4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：EXTI / SYSCFG（STM32F407VGT6）

> **适用型号/版本**：STM32F4（代表型号：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.0 / HAL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F407VGT6（STM32F4）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储/SDK 版本：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.0 / HAL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EXTI / SYSCFG**：关键寄存器/接口 SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；配置与用法：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；易错/边界：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除。
2. **PWR 低功耗** 寄存器组：PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；使用要点：Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；限制条件：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配；初始化前先确认外设时钟/引脚复用与复位值。
3. **定时器/PWM** — 配置入口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式；PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR；边界条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI**：关键寄存器/接口 SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；配置与用法：主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；易错/边界：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO。
5. **SYSCFG / AFIO / 封装** 寄存器组：SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；使用要点：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；限制条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟；初始化前先确认外设时钟/引脚复用与复位值。
6. **LCD / FMC / DCMI / 以太网** — 配置入口 LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；边界条件：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **TIM（通用/高级）**：关键寄存器/接口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；配置与用法：定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；易错/边界：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出。
8. **Flash 与启动** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；使用要点：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；限制条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **低功耗模式** — 配置入口 PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；边界条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RCC 时钟控制**：关键寄存器/接口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；配置与用法：HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；易错/边界：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效。
11. **RTC / 备份域** 寄存器组：RTC_TR / RTC_DR / RTC_CR / RTC_PRER / RTC_ISR；RCC_BDCR；使用要点：日历/闹钟/周期唤醒/时间戳；LSE 32.768kHz；备份寄存器与防篡改（部分）；限制条件：备份域写保护需解除 DBP；LSE 起振与负载电容；VBAT 供电与电池切换；初始化前先确认外设时钟/引脚复用与复位值。
12. **DMA / DMAMUX** — 配置入口 DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；边界条件：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| EXTI / SYSCFG | SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER | 外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级 | EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除 |
| PWR 低功耗 | PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE | Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC | Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配 |
| 定时器/PWM | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式 | PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR | APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树 |
| SPI | SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR | 主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求 | NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO |
| SYSCFG / AFIO / 封装 | SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR | 引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region） | F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟 |
| LCD / FMC / DCMI / 以太网 | LTDC_* / DCMI_* / FMC_* / ETH_MAC_* | LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列） | 高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂 |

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
    // 备注：EXTI / SYSCFG；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32F407VGT6 上落实「EXTI / SYSCFG」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除。
- 边界条件：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「EXTI / SYSCFG」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EXTI / SYSCFG」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stm32-f4-periph-010](./r01-stm32-f4-periph-010.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：RTC / 备份域（Nucleo-F401RE ·](./r01-stm32-f4-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：系列专属外设/特性（STM32F411CEU6 (Black](./r01-stm32-f4-periph-007.md)
