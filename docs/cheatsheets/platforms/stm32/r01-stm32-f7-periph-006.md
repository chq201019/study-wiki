---
title: "STM32F7 外设/寄存器速查表：GPIO（STM32F767ZIT6）"
description: "STM32F7 外设/寄存器速查表：GPIO；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：GPIO（STM32F767ZIT6）

> **适用型号/版本**：STM32F7（代表型号：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F767ZIT6（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO**：关键寄存器/接口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；配置与用法：模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；易错/边界：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V。
2. **DMA / DMAMUX** 寄存器组：DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；使用要点：外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；限制条件：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC** — 配置入口 ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；边界条件：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **LCD / FMC / DCMI / 以太网**：关键寄存器/接口 LTDC_* / DCMI_* / FMC_* / ETH_MAC_*；配置与用法：LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列）；易错/边界：高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂。
5. **PWR 低功耗** 寄存器组：PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；使用要点：Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；限制条件：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配；初始化前先确认外设时钟/引脚复用与复位值。
6. **DAC（按型号）** — 配置入口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；边界条件：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RCC 时钟控制**：关键寄存器/接口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；配置与用法：HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；易错/边界：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效。
8. **系列专属外设/特性** 寄存器组：各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；F7 有 Cortex-M7、ART 加速器、I/D Cache、DTCM/ITCM、LCD-TFT（部分）、以太网、USB OTG；使用要点：先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；限制条件：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB** — 配置入口 USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；边界条件：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **IWDG / WWDG**：关键寄存器/接口 IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR；配置与用法：独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR；易错/边界：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行。
11. **DMA / DMAMUX** 寄存器组：DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；使用要点：DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；限制条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；初始化前先确认外设时钟/引脚复用与复位值。
12. **SPI** — 配置入口 SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；边界条件：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2 | 模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位 | 复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V |
| DMA / DMAMUX | DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA | 外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增 | 通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志 |
| ADC | ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR） | 12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道 | ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦 |
| LCD / FMC / DCMI / 以太网 | LTDC_* / DCMI_* / FMC_* / ETH_MAC_* | LCD-TFT 控制器、并口摄像头、外部存储器总线、Ethernet MAC（按系列） | 高引脚数封装才有；DMA/Cache 与总线带宽；外部 SDRAM 时序配置复杂 |
| PWR 低功耗 | PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE | Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC | Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配 |
| DAC（按型号） | DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx | 12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成 | 无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC |

## 命令 / 代码片段

```c
/* STM32F7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：GPIO；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32F7 的「GPIO」问题时，先对照本表确认 STM32F767ZIT6 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V。
- 边界条件：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「GPIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions
- ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation
- STM32F7 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-f7-periph-009](./r01-stm32-f7-periph-009.md)

---

**上一篇**：[STM32F7 外设/寄存器速查表：Flash / 选项字节（STM32F746NGH6 · R](./r01-stm32-f7-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（STM32](./r01-stm32-f7-periph-007.md)
