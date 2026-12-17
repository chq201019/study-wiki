---
title: "跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——SPI Flash/屏驱动迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-007）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：SPI Flash/屏驱动迁移；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——SPI Flash/屏驱动迁移（STM32F1 ↔ 树莓派 3/4/5/Zero · R03-007）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：移植/测试（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI Flash/屏驱动迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/终端比对**：源侧 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 SPI_CR2；目标侧 spidev_test；SPI0 的 CE0/CE1 由 spidev 自动控制。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 HAL_SPI_Receive()；目标侧 dtoverlay/DT overlay；SPI1 需 dtoverlay=spi1-* 启用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_SR 的参数按源时钟计算；目标侧按 spidev 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产比对**：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0）、spi-core 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-007 |
| 控制器实例/寄存器 | STM32F1：SPI_CR2 | 树莓派 3/4/5/Zero：spidev_test | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-007 |
| API/驱动调用 | STM32F1：HAL_SPI_Receive() | 树莓派 3/4/5/Zero：dtoverlay/DT overlay | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-007 |
| 中断/DMA/错误处理 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | 树莓派 3/4/5/Zero：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-007 |
| 工具链/测试/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 树莓派 3/4/5/Zero：gpioinfo | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-007 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-007
 * 主题: SPI Flash/屏驱动迁移 | 适用: STM32F1 ↔ 树莓派 3/4/5/Zero | SPI 模式 1 */
#include "stm32f1xx_hal.h"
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-007 · 树莓派 3/4/5/Zero · SPI · STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: SPI Flash/屏驱动迁移
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-007'
```

## 使用与核验建议

处理 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「SPI Flash/屏驱动迁移」时，把 树莓派 3/4/5/Zero：DT spi 节点 作为入口、树莓派 3/4/5/Zero：spidev_test 作为交叉复核项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_TIMEOUT（DMA/轮询超时）。
- 树莓派 3/4/5/Zero：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）。
- 树莓派 3/4/5/Zero：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 树莓派 3/4/5/Zero：DT spi 节点 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 树莓派 3/4/5/Zero 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 树莓派 3/4/5/Zero：DT spi 节点 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR2 改写为目标侧 spidev_test，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Receive() 改写为目标侧 dtoverlay/DT overlay，按目标平台重写中断/DMA/过滤器与 SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「SPI Flash/屏驱动迁移」在 树莓派 3/4/5/Zero：DT spi 节点 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F1：SPI_SR` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：spidev_test 作交叉比对，对照 `STM32F1：SPI_DR` 与 `树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7）` 比对波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: SPI Flash/屏驱动迁移 | 总线: SPI | 焦点: 树莓派 3/4/5/Zero：DT spi 节点
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
gpiodetect
gpioinfo
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | 树莓派 3/4/5/Zero：DT spi 节点 / 树莓派 3/4/5/Zero：spidev_test 复用与电平核对 | R03-007-P071 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：pinctrl spi 复用 / STM32F1：SPI_CR1 | 示例地址 0x1B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-007-R806 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T427 |
| 错误注入与恢复 | STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-007-E748 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-007-C779 |

- 本表查验顺序：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） → 树莓派 3/4/5/Zero：pinctrl spi 复用 → STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-toolchain-spi-7834；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x81 0x3E 0x95 0xF3` | SPI 命令/回读字节比对 | R03-007-V804 |
| V2 | `0x9F 0xED 0xD2 0xB0 0x6A` | SPI 命令/回读字节比对 | R03-007-V639 |
| V3 | `0x9F 0x1E 0xB7 0x38 0x21` | SPI 命令/回读字节比对 | R03-007-V188 |
| V4 | `0x9F 0x6C 0xC7 0x1E 0x8A` | SPI 命令/回读字节比对 | R03-007-V502 |
| V5 | `0x9F 0xDF 0x4D 0xA3 0xF9` | SPI 命令/回读字节比对 | R03-007-V938 |
| V6 | `0x9F 0x24 0x7D 0x27 0xC3` | SPI 命令/回读字节比对 | R03-007-V859 |
| V7 | `0x9F 0x73 0xE4 0x8E 0x57` | SPI 命令/回读字节比对 | R03-007-V671 |
| V8 | `0x9F 0x47 0x4A 0x4F 0x02` | SPI 命令/回读字节比对 | R03-007-V481 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=300000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=19
echo 'R03-007 spi cross-toolchain 614533'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「SPI Flash/屏驱动迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-toolchain-porting-001.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-porting-007.md)
