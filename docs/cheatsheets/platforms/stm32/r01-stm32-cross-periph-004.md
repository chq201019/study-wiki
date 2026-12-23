---
title: "STM32 跨系列外设/寄存器速查表：LCD / FMC / DCMI / 以太网（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列外设/寄存器速查表：LCD / FMC / DCMI / 以太网；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "STM32 跨系列 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32 跨系列外设/寄存器速查表：LCD / FMC / DCMI / 以太网（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **LCD / FMC / DCMI / 以太网**：关键寄存器/接口 LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；配置与用法：LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；易错/边界：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂。
2. **ADC** 寄存器组：ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；使用要点：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；限制条件：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦；初始化前先确认外设时钟/引脚复用与复位值。
3. **比较器 / 运放 / CORDIC / FMAC** — 配置入口 COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1；带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列）；边界条件：仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SYSCFG / AFIO / 封装**：关键寄存器/接口 SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；配置与用法：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；易错/边界：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟。
5. **低功耗模式** 寄存器组：PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒；使用要点：Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位）；限制条件：进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信；初始化前先确认外设时钟/引脚复用与复位值。
6. **DMA / DMAMUX** — 配置入口 DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；边界条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RNG / CRYP / HASH / PKA**：关键寄存器/接口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；配置与用法：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；易错/边界：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理。
8. **Flash / 选项字节** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR；使用要点：等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项；限制条件：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿；初始化前先确认外设时钟/引脚复用与复位值。
9. **TIM（通用/高级）** — 配置入口 TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；边界条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO**：关键寄存器/接口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；配置与用法：模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；易错/边界：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V。
11. **DAC（按型号）** 寄存器组：DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；使用要点：12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；限制条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；初始化前先确认外设时钟/引脚复用与复位值。
12. **EXTI / SYSCFG** — 配置入口 SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；边界条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| LCD / FMC / DCMI / 以太网 | LTDC_* / DCMI_* / FMC_* / ETH_MAC_* | LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列） | 高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂 |
| ADC | ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR） | 12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道 | ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦 |
| 比较器 / 运放 / CORDIC / FMAC | COMP_CSR / OPAMP_CSR / CORDIC_CSR / FMAC_X1 | 带滞回比较器、内置运放/PGA、CORDIC 加速三角函数、FMAC 滤波（按系列） | 仅部分系列（F3/G4/H7/L4 等）有；模拟电源/地需干净；配置复杂需对照 RM |
| SYSCFG / AFIO / 封装 | SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR | 引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region） | F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟 |
| 低功耗模式 | PWR_CR/CSR（F1/F4）或 PWR_CR1/CR2/SR2（L4/H7 等）；WFI/WFE；RTC 唤醒 | Sleep/Stop/Standby 模式时钟与 SRAM 保持不同；唤醒后需重新配置时钟/外设（Standby 相当于复位） | 进入 Stop 前未清标志或未配置唤醒源会无法唤醒；调试器连接时低功耗电流不可信 |
| DMA / DMAMUX | DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA | DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7） | DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual |

## 命令 / 代码片段

```c
/* STM32 跨系列 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：LCD / FMC / DCMI / 以太网；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32 跨系列的「LCD / FMC / DCMI / 以太网」核对：先确认供电/共地与 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂。
- 边界条件：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「LCD / FMC / DCMI / 以太网」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「LCD / FMC / DCMI / 以太网」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- STM32 跨系列 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-cross-periph-001](./r01-stm32-cross-periph-001.md)

---

**上一篇**：[STM32 跨系列外设/寄存器速查表：Flash 与启动（STM32 F0/F1/F2/F3/](./r01-stm32-cross-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列外设/寄存器速查表：EXTI / SYSCFG（STM32 F0/F1/F2](./r01-stm32-cross-periph-005.md)
