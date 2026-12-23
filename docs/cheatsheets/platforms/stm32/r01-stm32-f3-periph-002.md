---
title: "STM32F3 外设/寄存器速查表：GPIO 复用与电气（STM32F302R8T6）"
description: "STM32F3 外设/寄存器速查表：GPIO 复用与电气；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.5 / HAL v1.11.x"
sources:
  - "ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10"
  - "ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：GPIO 复用与电气（STM32F302R8T6）

> **适用型号/版本**：STM32F3（代表型号：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F302R8T6（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用与电气**：关键寄存器/接口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2）；配置与用法：现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射；易错/边界：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同。
2. **RCC 时钟控制** 寄存器组：RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；使用要点：HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；限制条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效；初始化前先确认外设时钟/引脚复用与复位值。
3. **RCC 时钟树** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；边界条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PWR 低功耗**：关键寄存器/接口 PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；配置与用法：Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；易错/边界：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配。
5. **DAC（按型号）** 寄存器组：DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；使用要点：12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；限制条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；初始化前先确认外设时钟/引脚复用与复位值。
6. **LCD / FMC / DCMI / 以太网** — 配置入口 LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；边界条件：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **Flash 与启动**：关键寄存器/接口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；配置与用法：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；易错/边界：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同。
8. **CAN / FDCAN** 寄存器组：CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；使用要点：CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；限制条件：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC** — 配置入口 ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；边界条件：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RTC / 备份域**：关键寄存器/接口 RTC_TR / RTC_DR / RTC_CR / RTC_PRER / RTC_ISR；RCC_BDCR；配置与用法：日历/闹钟/周期唤醒/时间戳；LSE 32.768kHz；备份寄存器与防篡改（部分）；易错/边界：备份域写保护需解除 DBP；LSE 起振与负载电容；VBAT 供电与电池切换。
11. **EXTI / SYSCFG** 寄存器组：SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；使用要点：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；限制条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；初始化前先确认外设时钟/引脚复用与复位值。
12. **系列专属外设/特性** — 配置入口各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；F3 模拟外设强：OPAMP、比较器、快速 ADC（5MSPS）、F3 无 CORDIC（G4/H7 有）；先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；边界条件：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO 复用与电气 | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2） | 现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射 | 未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同 |
| RCC 时钟控制 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR） | HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控 | 不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效 |
| RCC 时钟树 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL） | CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容 | Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置 |
| PWR 低功耗 | PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE | Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC | Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配 |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |
| LCD / FMC / DCMI / 以太网 | LTDC_* / DCMI_* / FMC_* / ETH_MAC_* | LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列） | 高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂 |

## 命令 / 代码片段

```c
/* STM32F3 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：GPIO 复用与电气；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32F3 的「GPIO 复用与电气」问题时，先对照本表确认 STM32F302R8T6 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同。
- 边界条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 复用与电气」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 复用与电气」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation
- STM32F3 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-f3-periph-003](./r01-stm32-f3-periph-003.md)

---

**上一篇**：[STM32F3 外设/寄存器速查表：SYSCFG / AFIO / 封装（STM32F303CC](./r01-stm32-f3-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F3 外设/寄存器速查表：ADC（STM32F334C8T6）](./r01-stm32-f3-periph-003.md)
