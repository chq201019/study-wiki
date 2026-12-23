---
title: "STM32MP1 API 对照速查表：USB CDC/设备（STM32MP157DAA1）"
description: "STM32MP1 API 对照速查表：USB CDC/设备；适用 STM32MP157DAA1 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157DAA1 / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "STM32MP1 官方 SDK API 参考与例程（2026-12 核验）"
---

# STM32MP1 API 对照速查表：USB CDC/设备（STM32MP157DAA1）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP157DAA1）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157DAA1（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：API 对照（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB CDC/设备**：STM32 HAL：`HAL: MX_USB_DEVICE_Init(); CDC_Transmit_FS(); CDC_Receive_FS 回调`；LL/寄存器：`LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符`；差异/注意：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符。
2. **UART DMA + 空闲中断** — STM32 HAL 写法：HAL: HAL_UARTEx_ReceiveToIdle_DMA(&huart, buf, size)（新系列/F4+）；LL/寄存器写法：LL/寄存器: 配置 DMA + USART IDLE 中断；清 IDLE 标志；迁移边界：F1 HAL 可能无 ReceiveToIdle API，需自己处理 IDLE；DMA 循环/普通模式；缓冲生命周期；注意初始化顺序/时钟与错误返回。
3. **FreeRTOS/RTOS 集成**：STM32 HAL → CMSIS-RTOS v2 / FreeRTOS: osThreadNew; osDelay; 队列/信号量；LL/寄存器 → 裸机: 状态机 + 中断 + 主循环；或寄存器级调度；关键差异：中断优先级与 RTOS 配置（configMAX_SYSCALL_INTERRUPT_PRIORITY）；HAL 阻塞 API 不适合 RTOS 任务长阻塞；栈大小；封装时保留统一错误码与超时。
4. **RTC 时间/闹钟**：STM32 HAL：`HAL: HAL_RTC_SetTime/SetDate(); HAL_RTC_SetAlarm_IT(); HAL_RTC_GetTime/Date()`；LL/寄存器：`LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域`；差异/注意：备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电。
5. **定时器中断/延时** — STM32 HAL 写法：HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms)；LL/寄存器写法：LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置；迁移边界：HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级；注意初始化顺序/时钟与错误返回。
6. **DMA 配置**：STM32 HAL → HAL: HAL_DMA_Start_IT/HAL_xxx_Transmit_DMA；HAL_DMA_Abort；LL/寄存器 → LL/寄存器: DMA_CCR/CNDTR/CPAR/CMAR/ISR/IFCR；F4+ Stream；H7 DMAMUX+Cache；关键差异：通道/请求映射按系列不同；Cache 一致性；传输完成/错误中断；缓冲区地址对齐；封装时保留统一错误码与超时。
7. **RCC 时钟配置**：STM32 HAL：`CubeMX 图形化时钟树生成 SystemClock_Config()；HAL_RCC_OscConfig/ClockConfig`；LL/寄存器：`LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache`；差异/注意：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU。
8. **STM32duino/Arduino 兼容** — STM32 HAL 写法：Arduino: pinMode/digitalWrite/analogRead/Serial/Wire/SPI（STM32duino 核心）；LL/寄存器写法：HAL/LL: 直接 HAL/LL 或寄存器；STM32duino 底层调用 HAL；迁移边界：STM32duino 板型/核心版本差异；引脚编号映射（PA0 = digital pin，映射按板卡核对）；定时器/库占用资源；注意初始化顺序/时钟与错误返回。
9. **I2C 读写**：STM32 HAL → HAL: HAL_I2C_Mem_Write/Mem_Read(&hi2c, addr, reg, I2C_MEMADD_SIZE_8BIT, buf, len, timeout)；HAL_I2C_IsDeviceReady；LL/寄存器 → LL/寄存器: 旧系列 I2C CR/DR/SR 或新系列 TIMINGR/ISR/RDR/TDR 手动状态机；软件模拟 I2C；关键差异：HAL I2C 需正确配置时序/上拉；F1/F4 旧 I2C 勘误多；错误返回 HAL_BUSY/ERROR/TIMEOUT；封装时保留统一错误码与超时。
10. **SPI 收发**：STM32 HAL：`HAL: HAL_SPI_Transmit(&hspi, tx, len, timeout); HAL_SPI_Receive(); HAL_SPI_TransmitReceive()`；LL/寄存器：`LL/寄存器: SPI_CR1/CR2/SR/DR + 等待 TXE/RXNE；DMA`；差异/注意：CPOL/CPHA/位宽/NSS 配置；HAL 阻塞超时；SPI 时钟上限 ≤PCLK/2；片选手动控制时序。
11. **低功耗进入/唤醒** — STM32 HAL 写法：HAL: HAL_PWR_EnterSLEEPMode/STOPMode/STANDBYMode; HAL_SuspendTick；LL/寄存器写法：LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置；迁移边界：Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗；注意初始化顺序/时钟与错误返回。
12. **外部中断**：STM32 HAL → HAL: HAL_GPIO_EXTI_Callback(uint16_t pin) 中处理；HAL_NVIC_EnableIRQ；LL/寄存器 → LL/寄存器: 配置 SYSCFG_EXTICR + EXTI_IMR/RTSR/FTSR + NVIC；EXTIx_IRQHandler 清 PR；关键差异：EXTI 线按引脚编号共享（PA0/PB0 不能同时）；回调在 ISR 上下文，避免阻塞；共享变量 volatile；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（STM32 HAL） | API B（LL/寄存器） | 差异/注意 |
| --- | --- | --- | --- |
| USB CDC/设备 | HAL: MX_USB_DEVICE_Init; CDC_Transmit_FS; CDC_Receive_FS 回调 | LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符 | 时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符 |
| UART DMA + 空闲中断 | HAL: HAL_UARTEx_ReceiveToIdle_DMA(&huart, buf, size)（新系列/F4+） | LL/寄存器: 配置 DMA + USART IDLE 中断；清 IDLE 标志 | F1 HAL 可能无 ReceiveToIdle API，需自己处理 IDLE；DMA 循环/普通模式；缓冲生命周期 |
| FreeRTOS/RTOS 集成 | CMSIS-RTOS v2 / FreeRTOS: osThreadNew; osDelay; 队列/信号量 | 裸机: 状态机 + 中断 + 主循环；或寄存器级调度 | 中断优先级与 RTOS 配置（configMAX_SYSCALL_INTERRUPT_PRIORITY）；HAL 阻塞 API 不适合 RTOS 任务长阻塞；栈大小 |
| RTC 时间/闹钟 | HAL: HAL_RTC_SetTime/SetDate; HAL_RTC_SetAlarm_IT; HAL_RTC_GetTime/Date | LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域 | 备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电 |
| 定时器中断/延时 | HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms) | LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置 | HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级 |
| DMA 配置 | HAL: HAL_DMA_Start_IT/HAL_xxx_Transmit_DMA；HAL_DMA_Abort | LL/寄存器: DMA_CCR/CNDTR/CPAR/CMAR/ISR/IFCR；F4+ Stream；H7 DMAMUX+Cache | 通道/请求映射按系列不同；Cache 一致性；传输完成/错误中断；缓冲区地址对齐 |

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
    // 备注：USB CDC/设备；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32MP1 的「USB CDC/设备」往往牵涉时钟、复用与电平三处约束，STM32MP157DAA1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符。
- 边界条件：F1 HAL 可能无 ReceiveToIdle API，需自己处理 IDLE；DMA 循环/普通模式；缓冲生命周期。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「USB CDC/设备」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB CDC/设备」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-stm32-mp1-api-002](./r01-stm32-mp1-api-002.md)

---

**上一篇**：[STM32L5 模块接线速查表：L298N / TB6612 电机驱动（Nucleo-L552Z](./r01-stm32-l5-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 API 对照速查表：GPIO 初始化/输出（STM32MP135F-DK](./r01-stm32-mp1-api-002.md)
