---
title: "STM32F2 外设/寄存器速查表：Flash / 选项字节（STM32F205RET6）"
description: "STM32F2 外设/寄存器速查表：Flash / 选项字节；适用 STM32F205RET6 与 STM32CubeF2 v1.9.0 / HAL v1.9.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RET6 / STM32CubeF2 v1.9.0 / HAL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9"
  - "ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation"
  - "STM32F2 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：Flash / 选项字节（STM32F205RET6）

> **适用型号/版本**：STM32F2（代表型号：STM32F205RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.0 / HAL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F205RET6（STM32F2）
- 芯片/内核：Cortex-M3 120 MHz
- 存储/SDK 版本：128–1024 KB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.0 / HAL v1.9.x
- 文档版本：ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash / 选项字节**：关键寄存器/接口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR；配置与用法：等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项；易错/边界：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿。
2. **EXTI / SYSCFG** 寄存器组：SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；使用要点：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；限制条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；初始化前先确认外设时钟/引脚复用与复位值。
3. **DAC（按型号）** — 配置入口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；边界条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RNG / CRYP / HASH / PKA**：关键寄存器/接口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；配置与用法：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；易错/边界：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理。
5. **USB** 寄存器组：USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；使用要点：USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；限制条件：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C** — 配置入口 I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR）；主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA；边界条件：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC**：关键寄存器/接口 ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；配置与用法：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；易错/边界：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦。
8. **系列专属外设/特性** 寄存器组：各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；F2 有 USB OTG HS、Ethernet MAC、摄像头接口、加密加速（部分）；128-bit 总线/ART；使用要点：先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；限制条件：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树；初始化前先确认外设时钟/引脚复用与复位值。
9. **RTC / 备份域** — 配置入口 RTC_TR / RTC_DR / RTC_CR / RTC_PRER / RTC_ISR；RCC_BDCR；日历/闹钟/周期唤醒/时间戳；LSE 32.768kHz；备份寄存器与防篡改（部分）；边界条件：备份域写保护需解除 DBP；LSE 起振与负载电容；VBAT 供电与电池切换；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Flash 与启动**：关键寄存器/接口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；配置与用法：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；易错/边界：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同。
11. **SPI** 寄存器组：SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；使用要点：主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；限制条件：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO；初始化前先确认外设时钟/引脚复用与复位值。
12. **DMA / DMAMUX** — 配置入口 DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；边界条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Flash / 选项字节 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR | 等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项 | 不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿 |
| EXTI / SYSCFG | SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER | 外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级 | EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除 |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |
| RNG / CRYP / HASH / PKA | RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_* | 硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名 | 部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理 |
| USB | USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_* | USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件 | USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同 |
| I2C | I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR） | 主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA | 旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响 |

## 命令 / 代码片段

```c
/* STM32F2 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：Flash / 选项字节；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32F2 的「Flash / 选项字节」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32F205RET6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿。
- 边界条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32L4/L4+ 时：先核对目标平台 Pin Definitions/设备树中与「Flash / 选项字节」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash / 选项字节」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation
- STM32F2 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-f2-periph-006](./r01-stm32-f2-periph-006.md)

---

**上一篇**：[STM32F2 错误码速查表：HSE not ready / RCC 时钟初始化超时（STM32](./r01-stm32-f2-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 外设/寄存器速查表：RTC / 备份域（STM32F207ZGT6 ·](./r01-stm32-f2-periph-002.md)
