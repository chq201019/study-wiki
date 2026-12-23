---
title: "STM32MP1 API 对照速查表：GPIO 初始化/输出（STM32MP135F-DK）"
description: "STM32MP1 API 对照速查表：GPIO 初始化/输出；适用 STM32MP135F-DK 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "STM32MP1 官方 SDK API 参考与例程（2026-12 核验）"
---

# STM32MP1 API 对照速查表：GPIO 初始化/输出（STM32MP135F-DK）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP135F-DK）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP135F-DK（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：API 对照（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 初始化/输出**：STM32 HAL：`HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin()`；LL/寄存器：`LL/寄存器: LL_GPIO_SetPinMode/gpio MODER; GPIOx->BSRR = pin; GPIOx->ODR ^= pin`；差异/注意：HAL 带参数检查/句柄开销；LL/寄存器更快更小；现代系列复位默认模拟模式；F1 与 F4+ 复用配置不同。
2. **UART 初始化发送** — STM32 HAL 写法：HAL: HAL_UART_Init(&huart); HAL_UART_Transmit(&huart, buf, len, timeout); HAL_UART_Receive_IT；LL/寄存器写法：LL/寄存器: LL_USART_Init; LL_USART_Enable; 写 TDR/读 RDR；DMA 通道配置；迁移边界：HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同；注意初始化顺序/时钟与错误返回。
3. **GPIO 读取/上下拉**：STM32 HAL → HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET；LL/寄存器 → LL: LL_GPIO_IsInputPinSet; 寄存器 GPIOx->IDR & pin；关键差异：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖；封装时保留统一错误码与超时。
4. **RCC 时钟配置**：STM32 HAL：`CubeMX 图形化时钟树生成 SystemClock_Config()；HAL_RCC_OscConfig/ClockConfig`；LL/寄存器：`LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache`；差异/注意：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU。
5. **定时器中断/延时** — STM32 HAL 写法：HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms)；LL/寄存器写法：LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置；迁移边界：HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级；注意初始化顺序/时钟与错误返回。
6. **RTC 时间/闹钟**：STM32 HAL → HAL: HAL_RTC_SetTime/SetDate; HAL_RTC_SetAlarm_IT; HAL_RTC_GetTime/Date；LL/寄存器 → LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域；关键差异：备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电；封装时保留统一错误码与超时。
7. **PWM 输出**：STM32 HAL：`HAL: HAL_TIM_PWM_Start(&htim, TIM_CHANNEL_1); __HAL_TIM_SET_COMPARE(&htim, ch, value); HAL_TIM_PWM_Start_DMA()`；LL/寄存器：`LL/寄存器: TIMx_CR1/PSC/ARR/CCR/CCMR/CCER/BDTR；启动计数器`；差异/注意：高级定时器需 MOE；PSC/ARR 16-bit 注意；APB 定时器时钟可能×2；互补通道/死区配置。
8. **Flash 读写/选项字节** — STM32 HAL 写法：HAL: HAL_FLASH_Unlock; HAL_FLASHEx_Erase; HAL_FLASH_Program; HAL_FLASH_Lock；LL/寄存器写法：LL/寄存器: FLASH_KEYR/CR/SR；HAL_FLASH_OB_Program 选项字节；迁移边界：页/扇区大小随系列；写保护/读保护 RDP 风险；写期间中断/看门狗；断电保护；注意初始化顺序/时钟与错误返回。
9. **USB CDC/设备**：STM32 HAL → HAL: MX_USB_DEVICE_Init; CDC_Transmit_FS; CDC_Receive_FS 回调；LL/寄存器 → LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符；关键差异：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符；封装时保留统一错误码与超时。
10. **低功耗进入/唤醒**：STM32 HAL：`HAL: HAL_PWR_EnterSLEEPMode()/STOPMode()/STANDBYMode(); HAL_SuspendTick()`；LL/寄存器：`LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置`；差异/注意：Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗。
11. **SPI 收发** — STM32 HAL 写法：HAL: HAL_SPI_Transmit(&hspi, tx, len, timeout); HAL_SPI_Receive; HAL_SPI_TransmitReceive；LL/寄存器写法：LL/寄存器: SPI_CR1/CR2/SR/DR + 等待 TXE/RXNE；DMA；迁移边界：CPOL/CPHA/位宽/NSS 配置；HAL 阻塞超时；SPI 时钟上限 ≤PCLK/2；片选手动控制时序；注意初始化顺序/时钟与错误返回。
12. **IWDG 看门狗**：STM32 HAL → HAL: HAL_IWDG_Init(&hiwdg); HAL_IWDG_Refresh(&hiwdg)；LL/寄存器 → LL/寄存器: IWDG_KR=0xCCCC 启动，PR/RLR 配置，KR=0xAAAA 喂狗；关键差异：IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（STM32 HAL） | API B（LL/寄存器） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 初始化/输出 | HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin | LL/寄存器: LL_GPIO_SetPinMode/gpio MODER; GPIOx->BSRR = pin; GPIOx->ODR ^= pin | HAL 带参数检查/句柄开销；LL/寄存器更快更小；现代系列复位默认模拟模式；F1 与 F4+ 复用配置不同 |
| UART 初始化发送 | HAL: HAL_UART_Init(&huart); HAL_UART_Transmit(&huart, buf, len, timeout); HAL_UART_Receive_IT | LL/寄存器: LL_USART_Init; LL_USART_Enable; 写 TDR/读 RDR；DMA 通道配置 | HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同 |
| GPIO 读取/上下拉 | HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET | LL: LL_GPIO_IsInputPinSet; 寄存器 GPIOx->IDR & pin | 确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖 |
| RCC 时钟配置 | CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig | LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache | HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU |
| 定时器中断/延时 | HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms) | LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置 | HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级 |
| RTC 时间/闹钟 | HAL: HAL_RTC_SetTime/SetDate; HAL_RTC_SetAlarm_IT; HAL_RTC_GetTime/Date | LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域 | 备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电 |

## 命令 / 代码片段

```c
/* STM32MP1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：GPIO 初始化/输出；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32MP1 的「GPIO 初始化/输出」核对：先确认供电/共地与 STM32MP135F-DK 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：HAL 带参数检查/句柄开销；LL/寄存器更快更小；现代系列复位默认模拟模式；F1 与 F4+ 复用配置不同。
- 边界条件：HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 初始化/输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 初始化/输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual Rev 7
- ST RM0786 STM32MP135 Reference Manual Rev 1
- ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）
- STM32MP1 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-stm32-mp1-api-001](./r01-stm32-mp1-api-001.md)

---

**上一篇**：[STM32MP1 API 对照速查表：USB CDC/设备（STM32MP157DAA1 · R](./r01-stm32-mp1-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 API 对照速查表：IWDG 看门狗（STM32MP157C-DK2 · R0](./r01-stm32-mp1-api-003.md)
