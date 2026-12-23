---
title: "STM32F2 外设/寄存器速查表：I2C（STM32F207ZGT6）"
description: "STM32F2 外设/寄存器速查表：I2C；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.0 / HAL v1.9.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.0 / HAL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9"
  - "ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation"
  - "STM32F2 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F2 外设/寄存器速查表：I2C（STM32F207ZGT6）

> **适用型号/版本**：STM32F2（代表型号：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.0 / HAL v1.9.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F207ZGT6（STM32F2）
- 芯片/内核：Cortex-M3 120 MHz
- 存储/SDK 版本：128–1024 KB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.0 / HAL v1.9.x
- 文档版本：ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C**：关键寄存器/接口 I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR）；配置与用法：主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA；易错/边界：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响。
2. **SYSCFG / AFIO / 封装** 寄存器组：SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；使用要点：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；限制条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟；初始化前先确认外设时钟/引脚复用与复位值。
3. **RCC 时钟树** — 配置入口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL）；CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容；边界条件：Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USART / UART**：关键寄存器/接口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；配置与用法：波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；易错/边界：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同。
5. **RNG / CRYP / HASH / PKA** 寄存器组：RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；使用要点：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；限制条件：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理；初始化前先确认外设时钟/引脚复用与复位值。
6. **DMA / DMAMUX** — 配置入口 DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；边界条件：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC**：关键寄存器/接口 ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；配置与用法：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；易错/边界：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦。
8. **低功耗模式** 寄存器组：PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；使用要点：Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；限制条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；初始化前先确认外设时钟/引脚复用与复位值。
9. **TIM（通用/高级）** — 配置入口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；边界条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **PWR 低功耗**：关键寄存器/接口 PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；配置与用法：Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；易错/边界：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配。
11. **Flash 与启动** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；使用要点：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；限制条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；初始化前先确认外设时钟/引脚复用与复位值。
12. **定时器/PWM** — 配置入口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级定时器）；编码器模式；PWM 频率 = TimerClk / ((PSC+1)(ARR+1))；高级定时器输出需使能 MOE/BDTR；边界条件：APB 定时器时钟可能为 APB 总线 2 倍（APB 预分频≠1）；F1/F4 需查时钟树；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| I2C | I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR） | 主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA | 旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响 |
| SYSCFG / AFIO / 封装 | SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR | 引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region） | F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟 |
| RCC 时钟树 | RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（F4+ 有 PLLM/N/P/Q；F1 PLLMUL） | CubeMX 时钟图核对 HSE/HSI、PLL、总线分频与 Flash latency；HSE 起振超时先查晶振负载电容 | Flash latency 未随主频调整会导致取指错误/HardFault；F7/H7 还需 Cache 配置 |
| USART / UART | USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR） | 波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分） | HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同 |
| RNG / CRYP / HASH / PKA | RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_* | 硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名 | 部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理 |
| DMA / DMAMUX | DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA | 外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增 | 通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志 |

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
    // 备注：I2C；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32F2 的「I2C」核对：先确认供电/共地与 STM32F207ZGT6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响。
- 边界条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stm32-f2-periph-005](./r01-stm32-f2-periph-005.md)

---

**上一篇**：[STM32F2 外设/寄存器速查表：PWR 低功耗（STM32F205RET6](./r01-stm32-f2-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 引脚映射速查表：PA14（STM32F205RET6）](./r01-stm32-f2-pinout-001.md)
