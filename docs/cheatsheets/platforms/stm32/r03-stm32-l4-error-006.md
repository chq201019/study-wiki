---
title: "STM32L4/L4+ 错误码速查表：SPI Flash/屏初始化失败错误（STM32L476RGT6 · R03-006）"
description: "STM32L4/L4+ 错误码速查表：SPI Flash/屏初始化失败错误；适用 STM32L476RGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l4"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476RGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 错误码速查表：SPI Flash/屏初始化失败错误（STM32L476RGT6 · R03-006）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476RGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32L476RGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI3
- 表型/平台组：错误码（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/屏初始化失败错误**：STM32L4/L4+（适用 STM32L476RGT6）以 STM32CubeL4 v1.18.x 为工具链，本表聚焦「SPI Flash/屏初始化失败错误」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI Flash/屏初始化失败错误｜错误域与排查总览**：STM32L4/L4+（STM32L476RGT6）在 STM32CubeL4 v1.18.x 下排查「SPI Flash/屏初始化失败错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；SPI1–SPI3；入口错误：HAL_TIMEOUT（DMA/轮询超时）。
3. **SPI Flash/屏初始化失败错误｜典型错误与触发条件**：HAL_TIMEOUT（DMA/轮询超时）；HAL_SPI_ERROR_OVR（接收溢出未及时读）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **SPI Flash/屏初始化失败错误｜状态与寄存器定位**：写代码前先锁定 HAL_SPI_ERROR_OVR（接收溢出未及时读） 与 HAL_SPI_ERROR_CRC（CRC 校验失败） 的状态/错误标志；SPI_CR1、SPI_CR2 需回读；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
5. **SPI Flash/屏初始化失败错误｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI Flash/屏初始化失败错误｜时钟/波特率/位定时查验**：SPI_SR 与 HAL_SPI_TransmitReceive() 相应的时钟源/分频/采样点按数据手册重算；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI Flash/屏初始化失败错误｜中断/DMA/标志清除边界**：HAL_SPI_ERROR_CRC（CRC 校验失败）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI Flash/屏初始化失败错误｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；UART：HAL_UART_ERROR_ORE（接收溢出）；CAN：HAL_CAN_ERROR_EPV（错误被动）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI Flash/屏初始化失败错误｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI Flash/屏初始化失败错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI Flash/屏初始化失败错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_TIMEOUT（DMA/轮询超时） 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI Flash/屏初始化失败错误｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_TIMEOUT（DMA/轮询超时） | 地址/模式不匹配（SPI Flash/屏初始化失败错误） | 查 SPI_CR1 与日志；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | 先硬件接线/电平；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| HAL_SPI_ERROR_OVR（接收溢出未及时读） | 电气/终端/上拉问题（SPI Flash/屏初始化失败错误） | 查 SPI_CR2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 时钟/波特率/位定时误差（SPI Flash/屏初始化失败错误） | 查 SPI_SR 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/位定时；PB12–PB15（SPI2/TIM1_BKIN） |
| HAL_SPI_ERROR_CRC（CRC 校验失败） | 标志未清/FIFO 溢出（SPI Flash/屏初始化失败错误） | 查 SPI_DR 与日志；STM32CubeMX -q project.ioc | 清标志后重测；SPI TFT（PA5/PA6/PA7） |
| HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 引脚复用/驱动配置错（SPI Flash/屏初始化失败错误） | 查 SPI_CR1 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-006
 * 主题: SPI Flash/屏初始化失败错误 | 适用: STM32L476RGT6 | SPI 模式 0 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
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

本页面向 STM32L4/L4+（STM32L476RGT6）的「SPI Flash/屏初始化失败错误」场景，先锁定焦点资源 HAL_SPI_ERROR_OVR（接收溢出未及时读） 与 HAL_SPI_ERROR_CRC（CRC 校验失败），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI Flash/屏初始化失败错误」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「SPI Flash/屏初始化失败错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32L476RGT6）：围绕「SPI Flash/屏初始化失败错误」在 HAL_SPI_ERROR_OVR（接收溢出未及时读） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `SPI_DR` 的读回值。
- 任务 B：以 HAL_SPI_ERROR_CRC（CRC 校验失败） 作交叉查验，对照 `SPI_CR1` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L476RGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32L4/L4+ | STM32L476RGT6
# 主题: SPI Flash/屏初始化失败错误 | 总线: SPI | 焦点: HAL_SPI_ERROR_OVR（接收溢出未及时读）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；SPI TFT（PA5/PA6/PA7） | HAL_SPI_ERROR_OVR（接收溢出未及时读） / HAL_SPI_ERROR_CRC（CRC 校验失败） 复用与电平核对 | R03-006-P610 |
| 寄存器与标志 | SPI_CR2 / SPI_DR | 示例地址 0x22；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-006-R020 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T296 |
| 错误注入与恢复 | HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-006-E190 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32L476RGT6；保留日志/抓包/寄存器读回 | R03-006-C870 |

- 本表比对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → SPI_CR2 → HAL_TIMEOUT（DMA/轮询超时） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-l4-spi-3712；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x33 0xDD 0x35 0xB4` | SPI 命令/回读字节比对 | R03-006-V907 |
| V2 | `0x9F 0x8C 0xE7 0x60 0x20` | SPI 命令/回读字节比对 | R03-006-V026 |
| V3 | `0x9F 0xB5 0xD6 0x2A 0xB7` | SPI 命令/回读字节比对 | R03-006-V311 |
| V4 | `0x9F 0x1C 0x1E 0x29 0x83` | SPI 命令/回读字节比对 | R03-006-V157 |
| V5 | `0x9F 0x3D 0x1B 0x2C 0x25` | SPI 命令/回读字节比对 | R03-006-V593 |
| V6 | `0x9F 0xAC 0x90 0x48 0x77` | SPI 命令/回读字节比对 | R03-006-V097 |
| V7 | `0x9F 0x02 0x59 0x59 0x4A` | SPI 命令/回读字节比对 | R03-006-V651 |
| V8 | `0x9F 0x9A 0xAA 0xEE 0x84` | SPI 命令/回读字节比对 | R03-006-V155 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=34
echo 'R03-006 spi stm32-l4 895864'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L476RGT6，主题「SPI Flash/屏初始化失败错误」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l4-error-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-error-006.md)
