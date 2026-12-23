---
title: "STM32WB/WL API 对照速查表：GPIO 读取/上下拉（STM32WB55CGU6）"
description: "STM32WB/WL API 对照速查表：GPIO 读取/上下拉；适用 STM32WB55CGU6 与 STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55CGU6 / STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0"
sources:
  - "ST RM0434 STM32WB55xx Reference Manual Rev 9"
  - "ST RM0461 STM32WL55xx Reference Manual Rev 6"
  - "ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL"
  - "STM32WB/WL 官方 SDK API 参考与例程（2026-12 核验）"
---

# STM32WB/WL API 对照速查表：GPIO 读取/上下拉（STM32WB55CGU6）

> **适用型号/版本**：STM32WB/WL（代表型号：STM32WB55CGU6）｜ **SDK/工具链**：STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32WB55CGU6（STM32WB/WL）
- 芯片/内核：Cortex-M4F（应用）+ Cortex-M0+/M0（无线协议核）
- 存储/SDK 版本：256 KB–1 MB Flash，64–256 KB SRAM（双核共享）；STM32CubeWB v1.19.0 / STM32CubeWL v1.4.0
- 文档版本：ST RM0434 STM32WB55xx Reference Manual Rev 9
- 表型/平台组：API 对照（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 读取/上下拉**：STM32 HAL：`HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET`；LL/寄存器：`LL: LL_GPIO_IsInputPinSet(); 寄存器 GPIOx->IDR & pin`；差异/注意：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖。
2. **RCC 时钟配置** — STM32 HAL 写法：CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig；LL/寄存器写法：LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache；迁移边界：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU；注意初始化顺序/时钟与错误返回。
3. **I2C 读写**：STM32 HAL → HAL: HAL_I2C_Mem_Write/Mem_Read(&hi2c, addr, reg, I2C_MEMADD_SIZE_8BIT, buf, len, timeout)；HAL_I2C_IsDeviceReady；LL/寄存器 → LL/寄存器: 旧系列 I2C CR/DR/SR 或新系列 TIMINGR/ISR/RDR/TDR 手动状态机；软件模拟 I2C；关键差异：HAL I2C 需正确配置时序/上拉；F1/F4 旧 I2C 勘误多；错误返回 HAL_BUSY/ERROR/TIMEOUT；封装时保留统一错误码与超时。
4. **RTC 时间/闹钟**：STM32 HAL：`HAL: HAL_RTC_SetTime/SetDate(); HAL_RTC_SetAlarm_IT(); HAL_RTC_GetTime/Date()`；LL/寄存器：`LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域`；差异/注意：备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电。
5. **DMA 配置** — STM32 HAL 写法：HAL: HAL_DMA_Start_IT/HAL_xxx_Transmit_DMA；HAL_DMA_Abort；LL/寄存器写法：LL/寄存器: DMA_CCR/CNDTR/CPAR/CMAR/ISR/IFCR；F4+ Stream；H7 DMAMUX+Cache；迁移边界：通道/请求映射按系列不同；Cache 一致性；传输完成/错误中断；缓冲区地址对齐；注意初始化顺序/时钟与错误返回。
6. **UART DMA + 空闲中断**：STM32 HAL → HAL: HAL_UARTEx_ReceiveToIdle_DMA(&huart, buf, size)（新系列/F4+）；LL/寄存器 → LL/寄存器: 配置 DMA + USART IDLE 中断；清 IDLE 标志；关键差异：F1 HAL 可能无 ReceiveToIdle API，需自己处理 IDLE；DMA 循环/普通模式；缓冲生命周期；封装时保留统一错误码与超时。
7. **SPI 收发**：STM32 HAL：`HAL: HAL_SPI_Transmit(&hspi, tx, len, timeout); HAL_SPI_Receive(); HAL_SPI_TransmitReceive()`；LL/寄存器：`LL/寄存器: SPI_CR1/CR2/SR/DR + 等待 TXE/RXNE；DMA`；差异/注意：CPOL/CPHA/位宽/NSS 配置；HAL 阻塞超时；SPI 时钟上限 ≤PCLK/2；片选手动控制时序。
8. **USB CDC/设备** — STM32 HAL 写法：HAL: MX_USB_DEVICE_Init; CDC_Transmit_FS; CDC_Receive_FS 回调；LL/寄存器写法：LL/寄存器/自定义 USB 栈: USB 外设寄存器 + 端点/描述符；迁移边界：时钟 48MHz 精度；D+/D- 走线；VBUS 检测；不同系列 USB 外设差异；驱动/描述符；注意初始化顺序/时钟与错误返回。
9. **低功耗进入/唤醒**：STM32 HAL → HAL: HAL_PWR_EnterSLEEPMode/STOPMode/STANDBYMode; HAL_SuspendTick；LL/寄存器 → LL/寄存器: PWR_CR/CSR 配置；WFI/WFE；RTC 唤醒配置；关键差异：Stop/Standby 时钟/内存保持不同；唤醒后时钟/外设需重配；调试器连接影响功耗；封装时保留统一错误码与超时。
10. **ADC 采样**：STM32 HAL：`HAL: HAL_ADC_Start(&hadc); HAL_ADC_PollForConversion(); HAL_ADC_GetValue()；DMA 多通道`；LL/寄存器：`LL/寄存器: 配置 ADC_CR/SQR/SMPR；启动转换等 EOC；读 DR`；差异/注意：校准/参考电压/采样时间；ADC 时钟限制；DMA 缓冲；不同系列寄存器（F1/F4/H7）差异。
11. **STM32duino/Arduino 兼容** — STM32 HAL 写法：Arduino: pinMode/digitalWrite/analogRead/Serial/Wire/SPI（STM32duino 核心）；LL/寄存器写法：HAL/LL: 直接 HAL/LL 或寄存器；STM32duino 底层调用 HAL；迁移边界：STM32duino 板型/核心版本差异；引脚编号映射（PA0 = digital pin，映射按板卡核对）；定时器/库占用资源；注意初始化顺序/时钟与错误返回。
12. **GPIO 初始化/输出**：STM32 HAL → HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；LL/寄存器 → LL/寄存器: LL_GPIO_SetPinMode/gpio MODER; GPIOx->BSRR = pin; GPIOx->ODR ^= pin；关键差异：HAL 带参数检查/句柄开销；LL/寄存器更快更小；现代系列复位默认模拟模式；F1 与 F4+ 复用配置不同；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（STM32 HAL） | API B（LL/寄存器） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 读取/上下拉 | HAL: HAL_GPIO_ReadPin(GPIOx, pin) == GPIO_PIN_SET | LL: LL_GPIO_IsInputPinSet; 寄存器 GPIOx->IDR & pin | 确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖 |
| RCC 时钟配置 | CubeMX 图形化时钟树生成 SystemClock_Config；HAL_RCC_OscConfig/ClockConfig | LL/寄存器: RCC_CR/PLLCFGR/CFGR/xxxENR；Flash latency 与 Cache | HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU |
| I2C 读写 | HAL: HAL_I2C_Mem_Write/Mem_Read(&hi2c, addr, reg, I2C_MEMADD_SIZE_8BIT, buf, len, timeout)；HAL_I2C_IsDeviceReady | LL/寄存器: 旧系列 I2C CR/DR/SR 或新系列 TIMINGR/ISR/RDR/TDR 手动状态机；软件模拟 I2C | HAL I2C 需正确配置时序/上拉；F1/F4 旧 I2C 勘误多；错误返回 HAL_BUSY/ERROR/TIMEOUT |
| RTC 时间/闹钟 | HAL: HAL_RTC_SetTime/SetDate; HAL_RTC_SetAlarm_IT; HAL_RTC_GetTime/Date | LL/寄存器: RTC_TR/DR/CR/PRER/ISR；RCC_BDCR 使能 LSE；解锁备份域 | 备份域写保护 DBP；LSE 起振；HAL RTC 读时间/日期顺序要求；VBAT 供电 |
| DMA 配置 | HAL: HAL_DMA_Start_IT/HAL_xxx_Transmit_DMA；HAL_DMA_Abort | LL/寄存器: DMA_CCR/CNDTR/CPAR/CMAR/ISR/IFCR；F4+ Stream；H7 DMAMUX+Cache | 通道/请求映射按系列不同；Cache 一致性；传输完成/错误中断；缓冲区地址对齐 |
| UART DMA + 空闲中断 | HAL: HAL_UARTEx_ReceiveToIdle_DMA(&huart, buf, size)（新系列/F4+） | LL/寄存器: 配置 DMA + USART IDLE 中断；清 IDLE 标志 | F1 HAL 可能无 ReceiveToIdle API，需自己处理 IDLE；DMA 循环/普通模式；缓冲生命周期 |

## 命令 / 代码片段

```c
/* STM32WB/WL GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：GPIO 读取/上下拉；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32WB55CGU6 上落实「GPIO 读取/上下拉」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：确认已配置输入/上拉；FT 引脚 5V 容忍不等于 ADC 引脚；机械按键消抖。
- 边界条件：HSE 起振/负载电容；PLL 配置与目标主频；外设时钟使能；F7/H7 Cache/MPU。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32WB/WL 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 读取/上下拉」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 读取/上下拉」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0434 STM32WB55xx Reference Manual Rev 9
- ST RM0461 STM32WL55xx Reference Manual Rev 6
- ST AN5289 Building wireless applications with STM32WB / AN5401 STM32WL
- STM32WB/WL 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-stm32-wb-wl-api-002](./r01-stm32-wb-wl-api-002.md)

---

**上一篇**：[STM32U0/U5 模块接线速查表：WS2812B 灯带（STM32U599NJH6 · R0](./r01-stm32-u0-u5-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL API 对照速查表：RTC 时间/闹钟（STM32WB5MMG](./r01-stm32-wb-wl-api-002.md)
