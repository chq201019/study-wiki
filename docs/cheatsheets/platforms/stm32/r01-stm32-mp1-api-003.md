---
title: "STM32MP1 API 对照速查表：IWDG 看门狗（STM32MP157C-DK2）"
description: "STM32MP1 API 对照速查表：IWDG 看门狗；适用 STM32MP157C-DK2 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "STM32MP1 官方 SDK API 参考与例程（2026-12 核验）"
---

# STM32MP1 API 对照速查表：IWDG 看门狗（STM32MP157C-DK2）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP157C-DK2）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157C-DK2（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：API 对照（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IWDG 看门狗**：STM32 HAL：`HAL: HAL_IWDG_Init(&hiwdg); HAL_IWDG_Refresh(&hiwdg)`；LL/寄存器：`LL/寄存器: IWDG_KR=0xCCCC 启动，PR/RLR 配置，KR=0xAAAA 喂狗`；差异/注意：IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗。
2. **GPIO 读取/上下拉** — STM32 HAL 写法：HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET；LL/寄存器写法：LL: LL_GPIO_IsInputPinSet; 寄存器 GPIOx->IDR & pin；迁移边界：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖；注意初始化顺序/时钟与错误返回。
3. **SPI 收发**：STM32 HAL → HAL: HAL_SPI_Transmit(&hspi, tx, len, timeout); HAL_SPI_Receive; HAL_SPI_TransmitReceive；LL/寄存器 → LL/寄存器: SPI_CR1/CR2/SR/DR + 等待 TXE/RXNE；DMA；关键差异：CPOL/CPHA/位宽/NSS 配置；HAL 阻塞超时；SPI 时钟上限 ≤PCLK/2；片选手动控制时序；封装时保留统一错误码与超时。
4. **UART 初始化发送**：STM32 HAL：`HAL: HAL_UART_Init(&huart); HAL_UART_Transmit(&huart, buf, len, timeout); HAL_UART_Receive_IT()`；LL/寄存器：`LL/寄存器: LL_USART_Init(); LL_USART_Enable(); 写 TDR/读 RDR；DMA 通道配置`；差异/注意：HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同。
5. **RCC 时钟配置** — STM32 HAL 写法：CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig；LL/寄存器写法：LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache；迁移边界：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU；注意初始化顺序/时钟与错误返回。
6. **低功耗进入/唤醒**：STM32 HAL → HAL: HAL_PWR_EnterSLEEPMode/STOPMode/STANDBYMode; HAL_SuspendTick；LL/寄存器 → LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置；关键差异：Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗；封装时保留统一错误码与超时。
7. **I2C 读写**：STM32 HAL：`HAL: HAL_I2C_Mem_Write/Mem_Read(&hi2c, addr, reg, I2C_MEMADD_SIZE_8BIT, buf, len, timeout)；HAL_I2C_IsDeviceReady()`；LL/寄存器：`LL/寄存器: 旧系列 I2C CR/DR/SR 或新系列 TIMINGR/ISR/RDR/TDR 手动状态机；软件模拟 I2C`；差异/注意：HAL I2C 需正确配置时序/上拉；F1/F4 旧 I2C 勘误多；错误返回 HAL_BUSY/ERROR/TIMEOUT。
8. **UART DMA + 空闲中断** — STM32 HAL 写法：HAL: HAL_UARTEx_ReceiveToIdle_DMA(&huart, buf, size)（新系列/F4+）；LL/寄存器写法：LL/寄存器: 配置 DMA + USART IDLE 中断；清 IDLE 标志；迁移边界：F1 HAL 可能无 ReceiveToIdle API，需自己处理 IDLE；DMA 循环/普通模式；缓冲生命周期；注意初始化顺序/时钟与错误返回。
9. **USB CDC/设备**：STM32 HAL → HAL: MX_USB_DEVICE_Init; CDC_Transmit_FS; CDC_Receive_FS 回调；LL/寄存器 → LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符；关键差异：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符；封装时保留统一错误码与超时。
10. **Flash 读写/选项字节**：STM32 HAL：`HAL: HAL_FLASH_Unlock(); HAL_FLASHEx_Erase(); HAL_FLASH_Program(); HAL_FLASH_Lock()`；LL/寄存器：`LL/寄存器: FLASH_KEYR/CR/SR；HAL_FLASH_OB_Program() 选项字节`；差异/注意：页/扇区大小随系列；写保护/读保护 RDP 风险；写期间中断/看门狗；断电保护。
11. **STM32duino/Arduino 兼容** — STM32 HAL 写法：Arduino: pinMode/digitalWrite/analogRead/Serial/Wire/SPI（STM32duino 核心）；LL/寄存器写法：HAL/LL: 直接 HAL/LL 或寄存器；STM32duino 底层调用 HAL；迁移边界：STM32duino 板型/核心版本差异；引脚编号映射（PA0 = digital pin，映射按板卡核对）；定时器/库占用资源；注意初始化顺序/时钟与错误返回。
12. **定时器中断/延时**：STM32 HAL → HAL: HAL_TIM_Base_Start_IT(&htim); HAL_TIM_PeriodElapsedCallback；HAL_Delay(ms)；LL/寄存器 → LL/寄存器: TIMx_PSC/ARR/DIER + NVIC；SysTick 直接配置；关键差异：HAL_Delay 依赖 SysTick/中断；RTOS 中用 osDelay；回调中避免阻塞；优先级；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（STM32 HAL） | API B（LL/寄存器） | 差异/注意 |
| --- | --- | --- | --- |
| IWDG 看门狗 | HAL: HAL_IWDG_Init(&hiwdg); HAL_IWDG_Refresh(&hiwdg) | LL/寄存器: IWDG_KR=0xCCCC 启动，PR/RLR 配置，KR=0xAAAA 喂狗 | IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗 |
| GPIO 读取/上下拉 | HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET | LL: LL_GPIO_IsInputPinSet; 寄存器 GPIOx->IDR & pin | 确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖 |
| SPI 收发 | HAL: HAL_SPI_Transmit(&hspi, tx, len, timeout); HAL_SPI_Receive; HAL_SPI_TransmitReceive | LL/寄存器: SPI_CR1/CR2/SR/DR + 等待 TXE/RXNE；DMA | CPOL/CPHA/位宽/NSS 配置；HAL 阻塞超时；SPI 时钟上限 ≤PCLK/2；片选手动控制时序 |
| UART 初始化发送 | HAL: HAL_UART_Init(&huart); HAL_UART_Transmit(&huart, buf, len, timeout); HAL_UART_Receive_IT | LL/寄存器: LL_USART_Init; LL_USART_Enable; 写 TDR/读 RDR；DMA 通道配置 | HAL 阻塞超时/中断/DMA 模式；错误回调清 ORE/FE/NE；波特率依赖时钟源；F1/F4 寄存器名不同 |
| RCC 时钟配置 | CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig | LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache | HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU |
| 低功耗进入/唤醒 | HAL: HAL_PWR_EnterSLEEPMode/STOPMode/STANDBYMode; HAL_SuspendTick | LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置 | Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗 |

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
    // 备注：IWDG 看门狗；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32MP1 的「IWDG 看门狗」检查单：硬件上先查 STM32MP157C-DK2 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：IWDG 启动后不可关闭；LSI 频率偏差；调试暂停冻结需 DBGMCU；不要只在中断喂狗。
- 边界条件：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F1 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「IWDG 看门狗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「IWDG 看门狗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[STM32MP1 API 对照速查表：GPIO 初始化/输出（STM32MP135F-DK](./r01-stm32-mp1-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 错误码速查表：STM32 HAL_Delay 卡死 / SysTick 不工作](./r01-stm32-mp1-error-001.md)
