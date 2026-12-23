---
title: "STM32 跨系列 API 对照速查表：PWM 输出（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列 API 对照速查表：PWM 输出；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# STM32 跨系列 API 对照速查表：PWM 输出（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：API 对照（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 输出**：STM32 HAL：`HAL: HAL_TIM_PWM_Start(&htim, TIM_CHANNEL_1); __HAL_TIM_SET_COMPARE(&htim, ch, value); HAL_TIM_PWM_Start_DMA()`；LL/寄存器：`LL/寄存器: TIMx_CR1/PSC/ARR/CCR/CCMR/CCER/BDTR；启动计数器`；差异/注意：高级定时器需 MOE；PSC/ARR 16-bit 注意；APB 定时器时钟可能×2；互补通道/死区配置。
2. **IWDG 看门狗** — STM32 HAL 写法：HAL: HAL_IWDG_Init(&hiwdg); HAL_IWDG_Refresh(&hiwdg)；LL/寄存器写法：LL/寄存器: IWDG_KR=0xCCCC 启动，PR/RLR 配置，KR=0xAAAA 喂狗；迁移边界：IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗；注意初始化顺序/时钟与错误返回。
3. **RCC 时钟配置**：STM32 HAL → CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig；LL/寄存器 → LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache；关键差异：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU；封装时保留统一错误码与超时。
4. **外部中断**：STM32 HAL：`HAL: HAL_GPIO_EXTI_Callback(uint16_t pin) 中处理；HAL_NVIC_EnableIRQ()`；LL/寄存器：`LL/寄存器: 配置 SYSCFG_EXTICR + EXTI_IMR/RTSR/FTSR + NVIC；EXTIx_IRQHandler 清 PR`；差异/注意：EXTI 线按引脚编号共享（PA0/PB0 不能同时）；回调在 ISR 上下文，避免阻塞；共享变量 volatile。
5. **STM32duino/Arduino 兼容** — STM32 HAL 写法：Arduino: pinMode/digitalWrite/analogRead/Serial/Wire/SPI（STM32duino 核心）；LL/寄存器写法：HAL/LL: 直接 HAL/LL 或寄存器；STM32duino 底层调用 HAL；迁移边界：STM32duino 板型/核心版本差异；引脚编号映射（PA0 = digital pin，映射按板卡核对）；定时器/库占用资源；注意初始化顺序/时钟与错误返回。
6. **定时器中断/延时**：STM32 HAL → HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms)；LL/寄存器 → LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置；关键差异：HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级；封装时保留统一错误码与超时。
7. **GPIO 读取/上下拉**：STM32 HAL：`HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET`；LL/寄存器：`LL: LL_GPIO_IsInputPinSet(); 寄存器 GPIOx->IDR & pin`；差异/注意：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖。
8. **RTC 时间/闹钟** — STM32 HAL 写法：HAL: HAL_RTC_SetTime/SetDate; HAL_RTC_SetAlarm_IT; HAL_RTC_GetTime/Date；LL/寄存器写法：LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域；迁移边界：备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电；注意初始化顺序/时钟与错误返回。
9. **CAN 收发**：STM32 HAL → HAL: HAL_CAN_Start; HAL_CAN_AddTxMessage; HAL_CAN_GetRxMessage；LL/寄存器 → LL/寄存器: bxCAN MCR/BTR/filter/mailbox；FDCAN 新寄存器；关键差异：需收发器/120Ω 终端；过滤器配置；F1 CAN 与 USB 共享资源；FDCAN 与经典 CAN 不同；封装时保留统一错误码与超时。
10. **SPI 收发**：STM32 HAL：`HAL: HAL_SPI_Transmit(&hspi, tx, len, timeout); HAL_SPI_Receive(); HAL_SPI_TransmitReceive()`；LL/寄存器：`LL/寄存器: SPI_CR1/CR2/SR/DR + 等待 TXE/RXNE；DMA`；差异/注意：CPOL/CPHA/位宽/NSS 配置；HAL 阻塞超时；SPI 时钟上限 ≤PCLK/2；片选手动控制时序。
11. **Flash 读写/选项字节** — STM32 HAL 写法：HAL: HAL_FLASH_Unlock; HAL_FLASHEx_Erase; HAL_FLASH_Program; HAL_FLASH_Lock；LL/寄存器写法：LL/寄存器: FLASH_KEYR/CR/SR；HAL_FLASH_OB_Program 选项字节；迁移边界：页/扇区大小随系列；写保护/读保护 RDP 风险；写期间中断/看门狗；断电保护；注意初始化顺序/时钟与错误返回。
12. **GPIO 初始化/输出**：STM32 HAL → HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；LL/寄存器 → LL/寄存器: LL_GPIO_SetPinMode/gpio MODER; GPIOx->BSRR = pin; GPIOx->ODR ^= pin；关键差异：HAL 带参数检查/句柄开销；LL/寄存器更快更小；现代系列复位默认模拟模式；F1 与 F4+ 复用配置不同；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（STM32 HAL） | API B（LL/寄存器） | 差异/注意 |
| --- | --- | --- | --- |
| PWM 输出 | HAL: HAL_TIM_PWM_Start(&htim, TIM_CHANNEL_1); __HAL_TIM_SET_COMPARE(&htim, ch, value); HAL_TIM_PWM_Start_DMA | LL/寄存器: TIMx_CR1/PSC/ARR/CCR/CCMR/CCER/BDTR；启动计数器 | 高级定时器需 MOE；PSC/ARR 16-bit 注意；APB 定时器时钟可能×2；互补通道/死区配置 |
| IWDG 看门狗 | HAL: HAL_IWDG_Init(&hiwdg); HAL_IWDG_Refresh(&hiwdg) | LL/寄存器: IWDG_KR=0xCCCC 启动，PR/RLR 配置，KR=0xAAAA 喂狗 | IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗 |
| RCC 时钟配置 | CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig | LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache | HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU |
| 外部中断 | HAL: HAL_GPIO_EXTI_Callback(uint16_t pin) 中处理；HAL_NVIC_EnableIRQ | LL/寄存器: 配置 SYSCFG_EXTICR + EXTI_IMR/RTSR/FTSR + NVIC；EXTIx_IRQHandler 清 PR | EXTI 线按引脚编号共享（PA0/PB0 不能同时）；回调在 ISR 上下文，避免阻塞；共享变量 volatile |
| STM32duino/Arduino 兼容 | Arduino: pinMode/digitalWrite/analogRead/Serial/Wire/SPI（STM32duino 核心） | HAL/LL: 直接 HAL/LL 或寄存器；STM32duino 底层调用 HAL | STM32duino 板型/核心版本差异；引脚编号映射（PA0 = digital pin，映射按板卡核对）；定时器/库占用资源 |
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
    // 备注：PWM 输出；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32 跨系列的「PWM 输出」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：高级定时器需 MOE；PSC/ARR 16-bit 注意；APB 定时器时钟可能×2；互补通道/死区配置。
- 边界条件：IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「PWM 输出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 输出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-stm32-cross-api-003](./r01-stm32-cross-api-003.md)

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列 API 对照速查表：IWDG 看门狗（STM32 F0/F1/F2/F3/F](./r01-stm32-cross-api-002.md)
