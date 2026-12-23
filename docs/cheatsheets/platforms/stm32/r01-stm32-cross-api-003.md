---
title: "STM32 跨系列 API 对照速查表：UART 初始化发送（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列 API 对照速查表：UART 初始化发送；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "STM32 跨系列 官方 SDK API 参考与例程（2026-12 核验）"
---

# STM32 跨系列 API 对照速查表：UART 初始化发送（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：API 对照（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 初始化发送**：STM32 HAL：`HAL: HAL_UART_Init(&huart); HAL_UART_Transmit(&huart, buf, len, timeout); HAL_UART_Receive_IT()`；LL/寄存器：`LL/寄存器: LL_USART_Init(); LL_USART_Enable(); 写 TDR/读 RDR；DMA 通道配置`；差异/注意：HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同。
2. **USB CDC/设备** — STM32 HAL 写法：HAL: MX_USB_DEVICE_Init; CDC_Transmit_FS; CDC_Receive_FS 回调；LL/寄存器写法：LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符；迁移边界：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符；注意初始化顺序/时钟与错误返回。
3. **低功耗进入/唤醒**：STM32 HAL → HAL: HAL_PWR_EnterSLEEPMode/STOPMode/STANDBYMode; HAL_SuspendTick；LL/寄存器 → LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置；关键差异：Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗；封装时保留统一错误码与超时。
4. **PWM 输出**：STM32 HAL：`HAL: HAL_TIM_PWM_Start(&htim, TIM_CHANNEL_1); __HAL_TIM_SET_COMPARE(&htim, ch, value); HAL_TIM_PWM_Start_DMA()`；LL/寄存器：`LL/寄存器: TIMx_CR1/PSC/ARR/CCR/CCMR/CCER/BDTR；启动计数器`；差异/注意：高级定时器需 MOE；PSC/ARR 16-bit 注意；APB 定时器时钟可能×2；互补通道/死区配置。
5. **I2C 读写** — STM32 HAL 写法：HAL: HAL_I2C_Mem_Write/Mem_Read(&hi2c, addr, reg, I2C_MEMADD_SIZE_8BIT, buf, len, timeout)；HAL_I2C_IsDeviceReady；LL/寄存器写法：LL/寄存器: 旧系列 I2C CR/DR/SR 或新系列 TIMINGR/ISR/RDR/TDR 手动状态机；软件模拟 I2C；迁移边界：HAL I2C 需正确配置时序/上拉；F1/F4 旧 I2C 勘误多；错误返回 HAL_BUSY/ERROR/TIMEOUT；注意初始化顺序/时钟与错误返回。
6. **定时器中断/延时**：STM32 HAL → HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms)；LL/寄存器 → LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置；关键差异：HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级；封装时保留统一错误码与超时。
7. **GPIO 初始化/输出**：STM32 HAL：`HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin()`；LL/寄存器：`LL/寄存器: LL_GPIO_SetPinMode/gpio MODER; GPIOx->BSRR = pin; GPIOx->ODR ^= pin`；差异/注意：HAL 带参数检查/句柄开销；LL/寄存器更快更小；现代系列复位默认模拟模式；F1 与 F4+ 复用配置不同。
8. **GPIO 读取/上下拉** — STM32 HAL 写法：HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET；LL/寄存器写法：LL: LL_GPIO_IsInputPinSet; 寄存器 GPIOx->IDR & pin；迁移边界：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖；注意初始化顺序/时钟与错误返回。
9. **ADC 采样**：STM32 HAL → HAL: HAL_ADC_Start(&hadc); HAL_ADC_PollForConversion; HAL_ADC_GetValue；DMA 多通道；LL/寄存器 → LL/寄存器: 配置 ADC_CR/SQR/SMPR；启动转换等 EOC；读 DR；关键差异：校准/参考电压/采样时间；ADC 时钟限制；DMA 缓冲；不同系列寄存器（F1/F4/H7）差异；封装时保留统一错误码与超时。
10. **RCC 时钟配置**：STM32 HAL：`CubeMX 图形化时钟树生成 SystemClock_Config()；HAL_RCC_OscConfig/ClockConfig`；LL/寄存器：`LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache`；差异/注意：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU。
11. **IWDG 看门狗** — STM32 HAL 写法：HAL: HAL_IWDG_Init(&hiwdg); HAL_IWDG_Refresh(&hiwdg)；LL/寄存器写法：LL/寄存器: IWDG_KR=0xCCCC 启动，PR/RLR 配置，KR=0xAAAA 喂狗；迁移边界：IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗；注意初始化顺序/时钟与错误返回。
12. **STM32duino/Arduino 兼容**：STM32 HAL → Arduino: pinMode/digitalWrite/analogRead/Serial/Wire/SPI（STM32duino 核心）；LL/寄存器 → HAL/LL: 直接 HAL/LL 或寄存器；STM32duino 底层调用 HAL；关键差异：STM32duino 板型/核心版本差异；引脚编号映射（PA0 = digital pin，映射按板卡核对）；定时器/库占用资源；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（STM32 HAL） | API B（LL/寄存器） | 差异/注意 |
| --- | --- | --- | --- |
| UART 初始化发送 | HAL: HAL_UART_Init(&huart); HAL_UART_Transmit(&huart, buf, len, timeout); HAL_UART_Receive_IT | LL/寄存器: LL_USART_Init; LL_USART_Enable; 写 TDR/读 RDR；DMA 通道配置 | HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同 |
| USB CDC/设备 | HAL: MX_USB_DEVICE_Init; CDC_Transmit_FS; CDC_Receive_FS 回调 | LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符 | 时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符 |
| 低功耗进入/唤醒 | HAL: HAL_PWR_EnterSLEEPMode/STOPMode/STANDBYMode; HAL_SuspendTick | LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置 | Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗 |
| PWM 输出 | HAL: HAL_TIM_PWM_Start(&htim, TIM_CHANNEL_1); __HAL_TIM_SET_COMPARE(&htim, ch, value); HAL_TIM_PWM_Start_DMA | LL/寄存器: TIMx_CR1/PSC/ARR/CCR/CCMR/CCER/BDTR；启动计数器 | 高级定时器需 MOE；PSC/ARR 16-bit 注意；APB 定时器时钟可能×2；互补通道/死区配置 |
| I2C 读写 | HAL: HAL_I2C_Mem_Write/Mem_Read(&hi2c, addr, reg, I2C_MEMADD_SIZE_8BIT, buf, len, timeout)；HAL_I2C_IsDeviceReady | LL/寄存器: 旧系列 I2C CR/DR/SR 或新系列 TIMINGR/ISR/RDR/TDR 手动状态机；软件模拟 I2C | HAL I2C 需正确配置时序/上拉；F1/F4 旧 I2C 勘误多；错误返回 HAL_BUSY/ERROR/TIMEOUT |
| 定时器中断/延时 | HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms) | LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置 | HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级 |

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
    // 备注：UART 初始化发送；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32 跨系列的「UART 初始化发送」问题时，先对照本表确认 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同。
- 边界条件：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「UART 初始化发送」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 初始化发送」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- STM32 跨系列官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-stm32-cross-api-004](./r01-stm32-cross-api-004.md)

---

**上一篇**：[STM32 跨系列 API 对照速查表：IWDG 看门狗（STM32 F0/F1/F2/F3/F](./r01-stm32-cross-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列 API 对照速查表：GPIO 初始化/输出（STM32 F0/F1/F2/F](./r01-stm32-cross-api-004.md)
