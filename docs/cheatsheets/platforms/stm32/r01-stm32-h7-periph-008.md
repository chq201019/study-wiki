---
title: "STM32H7 外设/寄存器速查表：DMA / DMAMUX（Nucleo-H743ZI2）"
description: "STM32H7 外设/寄存器速查表：DMA / DMAMUX；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：DMA / DMAMUX（Nucleo-H743ZI2）

> **适用型号/版本**：STM32H7（代表型号：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA / DMAMUX**：关键寄存器/接口 DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；配置与用法：外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；易错/边界：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志。
2. **SYSCFG / AFIO / 封装** 寄存器组：SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；使用要点：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；限制条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟；初始化前先确认外设时钟/引脚复用与复位值。
3. **DAC（按型号）** — 配置入口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；边界条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI**：关键寄存器/接口 SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；配置与用法：主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；易错/边界：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO。
5. **USB** 寄存器组：USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；使用要点：USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；限制条件：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **IWDG / WWDG** — 配置入口 IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR；独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR；边界条件：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC**：关键寄存器/接口 ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；配置与用法：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；易错/边界：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦。
8. **Flash 与启动** 寄存器组：FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；使用要点：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；限制条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **USART / UART** — 配置入口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；边界条件：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **RNG / CRYP / HASH / PKA**：关键寄存器/接口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；配置与用法：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；易错/边界：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理。
11. **EXTI / SYSCFG** 寄存器组：SYSCFG_EXTICRx / EXTI_IMR / EXTI_RTSR / EXTI_FTSR / EXTI_PR / NVIC_ISER；使用要点：外部引脚中断映射到 EXTI0–15；上升/下降沿触发；NVIC 使能/优先级；限制条件：EXTI 线按引脚编号共享（PA0/PB0/PC0 共用 EXTI0），不能同时使用；中断标志需写 1 清除；初始化前先确认外设时钟/引脚复用与复位值。
12. **Flash / 选项字节** — 配置入口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；FLASH_OPTKEYR/OPTCR/OPTR；等待周期/预取/Cache；页/扇区擦除、编程、写保护、读出保护 RDP、BOR/复位选项；边界条件：不同系列页/扇区大小不同；误开 RDP Level 2 永久锁定调试；Flash 写期间中断取指可能停顿；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| DMA / DMAMUX | DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA | 外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增 | 通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志 |
| SYSCFG / AFIO / 封装 | SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR | 引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region） | F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟 |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |
| SPI | SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR | 主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求 | NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO |
| USB | USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_* | USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件 | USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同 |
| IWDG / WWDG | IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR | 独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR | IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行 |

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
    // 备注：DMA / DMAMUX；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32H7 的「DMA / DMAMUX」检查单：硬件上先查 Nucleo-H743ZI2 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志。
- 边界条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「DMA / DMAMUX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA / DMAMUX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-stm32-h7-periph-011](./r01-stm32-h7-periph-011.md)

---

**上一篇**：[STM32H7 外设/寄存器速查表：系列专属外设/特性（STM32H723ZGT6 ·](./r01-stm32-h7-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 外设/寄存器速查表：Flash 与启动（STM32H743ZIT6 ·](./r01-stm32-h7-periph-009.md)
