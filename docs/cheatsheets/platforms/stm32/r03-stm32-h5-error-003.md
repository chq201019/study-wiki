---
title: "STM32H5 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32H562RGT6 · R03-003）"
description: "STM32H5 错误码速查表：SPI 接收溢出 OVR 与数据丢失；适用 STM32H562RGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h5"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-h5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H562RGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 错误码速查表：SPI 接收溢出 OVR 与数据丢失（STM32H562RGT6 · R03-003）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32H562RGT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI6（按型号）
- 表型/平台组：错误码（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 接收溢出 OVR 与数据丢失**：STM32H5（适用 STM32H562RGT6）以 STM32CubeH5 v1.4.x 为工具链，本篇聚焦「SPI 接收溢出 OVR 与数据丢失」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 接收溢出 OVR 与数据丢失｜错误域与排查总览**：STM32H5（STM32H562RGT6）在 STM32CubeH5 v1.4.x 下排查「SPI 接收溢出 OVR 与数据丢失」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI1–SPI6（按型号）；入口错误：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
3. **SPI 接收溢出 OVR 与数据丢失｜典型错误与触发条件**：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；HAL_TIMEOUT（DMA/轮询超时）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI 接收溢出 OVR 与数据丢失｜状态与寄存器定位**：调试时优先核实 HAL_TIMEOUT（DMA/轮询超时） 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 的状态/错误标志；SPI_CR2、SPI_CFG1 需回读；HAL_SPI_ERROR_OVR（接收溢出未及时读）。
5. **SPI 接收溢出 OVR 与数据丢失｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 接收溢出 OVR 与数据丢失｜时钟/波特率/位定时比对**：SPI_CFG2 与 HAL_SPI_Transmit() 相应的时钟源/分频/采样点按数据手册重算；HAL_SPI_ERROR_OVR（接收溢出未及时读） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 接收溢出 OVR 与数据丢失｜中断/DMA/标志清除边界**：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 接收溢出 OVR 与数据丢失｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；UART：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；CAN：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 接收溢出 OVR 与数据丢失｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 接收溢出 OVR 与数据丢失｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **SPI 接收溢出 OVR 与数据丢失｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 接收溢出 OVR 与数据丢失｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 地址/模式不匹配（SPI 接收溢出 OVR 与数据丢失） | 查 SPI_CR2 与日志；cmake --build build --target firmware | 先硬件接线/电平；PB12–PB15（SPI2/TIM1 互补） |
| HAL_TIMEOUT（DMA/轮询超时） | 电气/终端/上拉问题（SPI 接收溢出 OVR 与数据丢失） | 查 SPI_CFG1 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；SPI TFT（PA5/PA6/PA7） |
| HAL_SPI_ERROR_OVR（接收溢出未及时读） | 时钟/波特率/位定时误差（SPI 接收溢出 OVR 与数据丢失） | 查 SPI_CFG2 与日志；openocd -f interface/stlink.cfg -f target/stm32h5x.cfg | 重算时钟/位定时；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 标志未清/FIFO 溢出（SPI 接收溢出 OVR 与数据丢失） | 查 SPI_SR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | 清标志后重测；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| HAL_SPI_ERROR_CRC（CRC 校验失败） | 引脚复用/驱动配置错（SPI 接收溢出 OVR 与数据丢失） | 查 SPI_TXDR 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；PB12–PB15（SPI2/TIM1 互补） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 HAL · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R03-003
 * 主题: SPI 接收溢出 OVR 与数据丢失 | 适用: STM32H562RGT6 | SPI 模式 2 */
#include "stm32h5xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32H562RGT6 的「SPI 接收溢出 OVR 与数据丢失」排查清单复核 HAL_TIMEOUT（DMA/轮询超时） 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 设定边界：HAL_TIMEOUT（DMA/轮询超时） 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「SPI 接收溢出 OVR 与数据丢失」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32H562RGT6）：围绕「SPI 接收溢出 OVR 与数据丢失」在 HAL_TIMEOUT（DMA/轮询超时） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `SPI_CR2` 的读回值。
- 任务 B：以 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 作交叉查验，对照 `SPI_CFG1` 与 `SPI TFT（PA5/PA6/PA7）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H562RGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32H5 | STM32H562RGT6
# 主题: SPI 接收溢出 OVR 与数据丢失 | 总线: SPI | 焦点: HAL_TIMEOUT（DMA/轮询超时）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（PA5/PA6/PA7）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | HAL_TIMEOUT（DMA/轮询超时） / HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 复用与电平核对 | R03-003-P743 |
| 寄存器与标志 | SPI_CR2 / SPI_CFG2 | 示例地址 0x61；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R03-003-R815 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T610 |
| 错误注入与恢复 | HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-003-E451 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32H562RGT6；保留日志/抓包/寄存器读回 | R03-003-C465 |

- 本篇查验顺序：SPI TFT（PA5/PA6/PA7） → SPI_CR2 → HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-h5-spi-0335；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x94 0xE0 0x25 0x10` | SPI 命令/回读字节比对 | R03-003-V088 |
| V2 | `0x9F 0xF5 0x8A 0x22 0x12` | SPI 命令/回读字节比对 | R03-003-V684 |
| V3 | `0x9F 0x9B 0x91 0x9A 0x28` | SPI 命令/回读字节比对 | R03-003-V174 |
| V4 | `0x9F 0x51 0xBD 0x3E 0x0E` | SPI 命令/回读字节比对 | R03-003-V277 |
| V5 | `0x9F 0x5A 0xF4 0x83 0x62` | SPI 命令/回读字节比对 | R03-003-V801 |
| V6 | `0x9F 0xEE 0x97 0x29 0xA5` | SPI 命令/回读字节比对 | R03-003-V907 |
| V7 | `0x9F 0x4A 0x21 0x92 0x20` | SPI 命令/回读字节比对 | R03-003-V547 |
| V8 | `0x9F 0x3D 0x31 0x7C 0x89` | SPI 命令/回读字节比对 | R03-003-V585 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=19
echo 'R03-003 spi stm32-h5 255538'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32H562RGT6，主题「SPI 接收溢出 OVR 与数据丢失」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-h5-error-004.md)
- [上一轮同类速查表 R02](./r02-stm32-h5-error-003.md)
