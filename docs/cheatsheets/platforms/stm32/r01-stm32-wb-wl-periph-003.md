---
title: "STM32WB/WL 外设/寄存器速查表：USB（STM32WL55JCI6）"
description: "STM32WB/WL 外设/寄存器速查表：USB；适用 STM32WL55JCI6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：USB（STM32WL55JCI6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WL55JCI6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB**：关键寄存器/接口 USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；配置与用法：USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；易错/边界：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同。
2. **GPIO** 寄存器组：GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；使用要点：模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；限制条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V；初始化前先确认外设时钟/引脚复用与复位值。
3. **IWDG / WWDG** — 配置入口 IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR；独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR；边界条件：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Flash / 选项字节**：关键寄存器/接口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR；配置与用法：等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项；易错/边界：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿。
5. **低功耗模式** 寄存器组：PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；使用要点：Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；限制条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；初始化前先确认外设时钟/引脚复用与复位值。
6. **RNG / CRYP / HASH / PKA** — 配置入口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；边界条件：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **系列专属外设/特性**：关键寄存器/接口各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；WB 有 BLE 5.2/802.15.4（部分）、双核（M4+M0+）与射频；WL 有 Sub-GHz LoRa（STM32WL55 双核，WLE5 单核）；配置与用法：先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；易错/边界：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树。
8. **CAN / FDCAN** 寄存器组：CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；使用要点：CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；限制条件：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确；初始化前先确认外设时钟/引脚复用与复位值。
9. **DMA / DMAMUX** — 配置入口 DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；边界条件：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RTC / 备份域**：关键寄存器/接口 RTC_TR / RTC_DR / RTC_CR / RTC_PRER / RTC_ISR；RCC_BDCR；配置与用法：日历/闹钟/周期唤醒/时间戳；LSE 32.768kHz；备份寄存器与防篡改（部分）；易错/边界：备份域写保护需解除 DBP；LSE 起振与负载电容；VBAT 供电与电池切换。
11. **DMA / DMAMUX** 寄存器组：DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；使用要点：DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；限制条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；初始化前先确认外设时钟/引脚复用与复位值。
12. **RCC 时钟控制** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；边界条件：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| USB | USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_* | USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件 | USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同 |
| GPIO | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2 | 模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位 | 复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V |
| IWDG / WWDG | IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR | 独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR | IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行 |
| Flash / 选项字节 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR | 等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项 | 不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿 |
| 低功耗模式 | PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒 | Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位） | 进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信 |
| RNG / CRYP / HASH / PKA | RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_* | 硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名 | 部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理 |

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

阅读顺序建议：先看 12 个核心要点建立 STM32WB/WL「USB」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32WL55JCI6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同。
- 边界条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「USB」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：外设/寄存器 / r01-stm32-wb-wl-periph-001](./r01-stm32-wb-wl-periph-001.md)

---

**上一篇**：[STM32WB/WL 外设/寄存器速查表：系列专属外设/特性（STM32WB5MMG](./r01-stm32-wb-wl-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 外设/寄存器速查表：Flash 与启动（STM32WLE5CCU6 · R](./r01-stm32-wb-wl-periph-004.md)
