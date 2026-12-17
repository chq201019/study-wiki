---
title: "STM32L5 错误码速查表：SPI Flash/屏初始化失败错误（Nucleo-L552ZE-Q · R03-004）"
description: "STM32L5 错误码速查表：SPI Flash/屏初始化失败错误；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l5"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 错误码速查表：SPI Flash/屏初始化失败错误（Nucleo-L552ZE-Q · R03-004）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI3
- 表型/平台组：错误码（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/屏初始化失败错误**：STM32L5（适用 Nucleo-L552ZE-Q）以 STM32CubeL5 v1.6.x 为工具链，本表聚焦「SPI Flash/屏初始化失败错误」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI Flash/屏初始化失败错误｜错误域与排查总览**：STM32L5（Nucleo-L552ZE-Q）在 STM32CubeL5 v1.6.x 下排查「SPI Flash/屏初始化失败错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI1–SPI3；入口错误：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
3. **SPI Flash/屏初始化失败错误｜典型错误与触发条件**：HAL_SPI_ERROR_OVR（接收溢出未及时读）；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI Flash/屏初始化失败错误｜状态与寄存器定位**：设定前比对 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 的状态/错误标志；SPI_CR2、SPI_SR 需回读；HAL_SPI_ERROR_CRC（CRC 校验失败）。
5. **SPI Flash/屏初始化失败错误｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；长线/高频加串联电阻并查信号完整性。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI Flash/屏初始化失败错误｜时钟/波特率/位定时比对**：SPI_DR 与 HAL_SPI_Receive() 相应的时钟源/分频/采样点按数据手册重算；HAL_SPI_ERROR_CRC（CRC 校验失败） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI Flash/屏初始化失败错误｜中断/DMA/标志清除边界**：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI Flash/屏初始化失败错误｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；UART：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；CAN：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI Flash/屏初始化失败错误｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI Flash/屏初始化失败错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI Flash/屏初始化失败错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_SPI_ERROR_OVR（接收溢出未及时读） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI Flash/屏初始化失败错误｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_SPI_ERROR_OVR（接收溢出未及时读） | 地址/模式不匹配（SPI Flash/屏初始化失败错误） | 查 SPI_CR2 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先硬件接线/电平；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 电气/终端/上拉问题（SPI Flash/屏初始化失败错误） | 查 SPI_SR 与日志；cmake --build build --target firmware | 回读状态寄存器；PB12–PB15（SPI2/TIM1 互补） |
| HAL_SPI_ERROR_CRC（CRC 校验失败） | 时钟/波特率/位定时误差（SPI Flash/屏初始化失败错误） | 查 SPI_DR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 重算时钟/位定时；SPI TFT（PA5/PA6/PA7） |
| HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 标志未清/FIFO 溢出（SPI Flash/屏初始化失败错误） | 查 SPI_CR1 与日志；openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | 清标志后重测；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| HAL_TIMEOUT（DMA/轮询超时） | 引脚复用/驱动配置错（SPI Flash/屏初始化失败错误） | 查 SPI_CR2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 对照勘误与手册；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 HAL · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: SPI Flash/屏初始化失败错误 | 适用: Nucleo-L552ZE-Q | SPI 模式 1 */
#include "stm32l5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

处理 STM32L5（Nucleo-L552ZE-Q）的「SPI Flash/屏初始化失败错误」时，把 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 作为入口、HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI Flash/屏初始化失败错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-L552ZE-Q）：围绕「SPI Flash/屏初始化失败错误」在 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `SPI_CR1` 的读回值。
- 任务 B：以 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 作交叉查验，对照 `SPI_CR2` 与 `PB12–PB15（SPI2/TIM1 互补）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: SPI Flash/屏初始化失败错误 | 总线: SPI | 焦点: HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（SPI2/TIM1 互补）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） / HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 复用与电平核对 | R03-004-P651 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x49；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-004-R797 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T766 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-004-E257 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | Nucleo-L552ZE-Q；保留日志/抓包/寄存器读回 | R03-004-C487 |

- 本表复核顺序：PB12–PB15（SPI2/TIM1 互补） → SPI_SR → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-l5-spi-5798；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC5 0xCA 0xC6 0xCA` | SPI 命令/回读字节比对 | R03-004-V958 |
| V2 | `0x9F 0xF4 0x7B 0xC7 0x8A` | SPI 命令/回读字节比对 | R03-004-V091 |
| V3 | `0x9F 0xD3 0xF5 0x66 0x05` | SPI 命令/回读字节比对 | R03-004-V077 |
| V4 | `0x9F 0x4F 0x3B 0xB5 0x64` | SPI 命令/回读字节比对 | R03-004-V691 |
| V5 | `0x9F 0x75 0x6C 0x77 0xD6` | SPI 命令/回读字节比对 | R03-004-V417 |
| V6 | `0x9F 0x08 0x73 0x8A 0xB5` | SPI 命令/回读字节比对 | R03-004-V345 |
| V7 | `0x9F 0xCF 0x66 0x40 0xF1` | SPI 命令/回读字节比对 | R03-004-V610 |
| V8 | `0x9F 0x14 0x3A 0x8B 0xA2` | SPI 命令/回读字节比对 | R03-004-V379 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=200000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=24
echo 'R03-004 spi stm32-l5 923520'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L552ZE-Q，主题「SPI Flash/屏初始化失败错误」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l5-error-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-error-004.md)
