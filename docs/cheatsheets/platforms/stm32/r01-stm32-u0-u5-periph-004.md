---
title: "STM32U0/U5 外设/寄存器速查表：GPIO 复用与电气（STM32U599NJH6）"
description: "STM32U0/U5 外设/寄存器速查表：GPIO 复用与电气；适用 STM32U599NJH6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U599NJH6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "STM32U0/U5 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32U0/U5 外设/寄存器速查表：GPIO 复用与电气（STM32U599NJH6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U599NJH6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U599NJH6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 复用与电气**：关键寄存器/接口 GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2）；配置与用法：现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射；易错/边界：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同。
2. **IWDG / WWDG** 寄存器组：IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR；使用要点：独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR；限制条件：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行；初始化前先确认外设时钟/引脚复用与复位值。
3. **USART / UART** — 配置入口 USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR）；波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分）；边界条件：HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **Flash 与启动**：关键寄存器/接口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；配置与用法：Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；易错/边界：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同。
5. **TIM（通用/高级）** 寄存器组：TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口；使用要点：定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列；限制条件：高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出；初始化前先确认外设时钟/引脚复用与复位值。
6. **CAN / FDCAN** — 配置入口 CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC；CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式；边界条件：需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RCC 时钟控制**：关键寄存器/接口 RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR）；配置与用法：HSE/HSI/LSE/LSI 选择与 PLL 倍频/分频；总线预分频与 Flash latency；外设时钟门控；易错/边界：不同系列 PLL 寄存器布局不同（F1 PLLMUL vs F4 PLLM/N/P/Q）；忘记开外设时钟写寄存器无效。
8. **ADC** 寄存器组：ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；使用要点：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；限制条件：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB** — 配置入口 USB_EPxR / USB_CNTR / USB_ISTR / USB_BTABLE；OTG: OTG_FS_* / OTG_HS_*；USB 2.0 FS/HS 设备/主机（按系列）；端点/缓冲区/中断；HAL USB 中间件；边界条件：USB D+/D- 差分走线 90Ω；VBUS 检测/上拉 1.5k；不同系列 USB 外设版本不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **DAC（按型号）**：关键寄存器/接口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；配置与用法：12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；易错/边界：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC。
11. **I2C** 寄存器组：I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR）；使用要点：主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA；限制条件：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响；初始化前先确认外设时钟/引脚复用与复位值。
12. **PWR 低功耗** — 配置入口 PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；边界条件：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO 复用与电气 | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / AFR[0:1]（F1 特殊：AFIO_MAPR/EVCR/MAPR2） | 现代系列默认模拟模式，使用前先使能 GPIO 时钟并配置 MODER/AFR；F1 先开 AFIO 时钟再重映射 | 未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同 |
| IWDG / WWDG | IWDG_KR / IWDG_PR / IWDG_RLR / IWDG_SR；WWDG_CR / CFR / SR | 独立看门狗（LSI 时钟）与窗口看门狗（APB 时钟）；复位源标志 RCC_CSR | IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行 |
| USART / UART | USART_SR / USART_BRR / USART_CR1–3 / USART_DR（新系列 ISR/ICR/RDR/TDR） | 波特率 BRR 计算、过采样 8/16、校验/停止位、DMA/中断收发、RS485 DE 控制（部分） | HAL_UART 回调需清 ORE 错误标志；时钟源配置影响波特率；F1 与 F4 寄存器命名不同 |
| Flash 与启动 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR） | Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动 | 误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同 |
| TIM（通用/高级） | TIMx_CR1 / PSC / ARR / CCRx / CCMRx / BDTR（高级）；编码器接口 | 定时/PWM/输入捕获/输出比较/编码器/死区互补输出；16/32-bit 按系列 | 高级定时器需使能 BDTR.MOE 才有输出；APB 定时器时钟可能 2×PCLK；PSC/ARR 为 16-bit 需注意溢出 |
| CAN / FDCAN | CAN_MCR / CAN_MSR / CAN_BTR / CAN_sTxMailBox / CAN_sFIFOMailBox；FDCAN_CCCR / NBTP / RXGFC | CAN 2.0B/FD（按系列）；过滤器配置、收发邮箱/FIFO、错误状态、回环/静默模式 | 需外部 CAN 收发器与 120Ω 终端；FDCAN 与经典 CAN 寄存器不同；时钟需精确 |

## 命令 / 代码片段

```c
/* STM32U0/U5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

在 STM32U599NJH6 上落实「GPIO 复用与电气」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：未使能 GPIO 时钟写寄存器无效；F1 与 F4+ 复用配置方式完全不同。
- 边界条件：IWDG 启动后不可关闭；喂狗窗口/超时计算；低功耗时 LSI 仍运行。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 复用与电气」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 复用与电气」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0456 STM32U575/585 Reference Manual Rev 5
- ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet
- ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation
- STM32U0/U5 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-u0-u5-periph-006](./r01-stm32-u0-u5-periph-006.md)

---

**上一篇**：[STM32U0/U5 外设/寄存器速查表：比较器 / 运放 / CORDIC / FMAC（ST](./r01-stm32-u0-u5-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 外设/寄存器速查表：DAC（按型号）（STM32U031C8T6 · R0](./r01-stm32-u0-u5-periph-005.md)
