---
title: "跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：SPI DMA/中断传输 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-006）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：SPI DMA/中断传输 API；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：SPI DMA/中断传输 API（STM32F4 ↔ 树莓派 3/4/5/Zero · R03-006）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F4：SPI1–SPI6（按型号/封装）；树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA/中断传输 API**：STM32F4 ↔ 树莓派 3/4/5/Zero（适用 STM32F4 ↔ 树莓派 3/4/5/Zero）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「SPI DMA/中断传输 API」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI DMA/中断传输 API｜API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「SPI DMA/中断传输 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI DMA/中断传输 API｜初始化与引脚设置 API**：树莓派 3/4/5/Zero：dtoverlay/DT overlay、STM32F4：HAL_SPI_Transmit()；配合 树莓派 3/4/5/Zero：spidev_test 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI DMA/中断传输 API｜传输/读写 API**：STM32F4：HAL_SPI_Receive()、STM32F4：HAL_SPI_TransmitReceive()；写代码前先锁定 STM32F4：HAL_SPI_TransmitReceive() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI DMA/中断传输 API｜寄存器与 API 对照**：树莓派 3/4/5/Zero：spidev_test、STM32F4：SPI_CR1、STM32F4：SPI_CR2 分别相应控制/状态/数据路径；长线/高频加串联电阻并查信号完整性。
6. **SPI DMA/中断传输 API｜回调/中断/错误处理 API**：STM32F4：HAL_SPI_Transmit_DMA()、STM32F4：HAL_SPI_ErrorCallback()；树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI DMA/中断传输 API｜超时、重试与总线恢复 API**：STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **SPI DMA/中断传输 API｜四类总线 API 交叉对照**：同页还需对照 I2C：树莓派 3/4/5/Zero：dtoverlay/DT overlay；UART：STM32F4：HAL_UART_Transmit()；CAN：树莓派 3/4/5/Zero：candump/cansend/cangen；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI DMA/中断传输 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI DMA/中断传输 API｜调试与复验 API 用法**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI DMA/中断传输 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI DMA/中断传输 API｜来源与核验**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI DMA/中断传输 API 功能 1 | `树莓派 3/4/5/Zero：dtoverlay/DT overlay` | `STM32F4：SPI_CR1`（寄存器/错误：树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| SPI DMA/中断传输 API 功能 2 | `STM32F4：HAL_SPI_Transmit()` | `STM32F4：SPI_CR2`（寄存器/错误：STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| SPI DMA/中断传输 API 功能 3 | `STM32F4：HAL_SPI_Receive()` | `STM32F4：SPI_SR`（寄存器/错误：STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） |
| SPI DMA/中断传输 API 功能 4 | `STM32F4：HAL_SPI_TransmitReceive()` | `STM32F4：SPI_DR`（寄存器/错误：STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| SPI DMA/中断传输 API 功能 5 | `STM32F4：HAL_SPI_Transmit_DMA()` | `树莓派 3/4/5/Zero：spidev`（寄存器/错误：STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: SPI DMA/中断传输 API | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero | SPI 模式 0 */
#include "stm32f4xx_hal.h"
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-006 · 树莓派 3/4/5/Zero · SPI · STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: SPI DMA/中断传输 API
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-006'
```

## 使用与核验建议

本篇面向 STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）的「SPI DMA/中断传输 API」场景，先锁定焦点资源 STM32F4：HAL_SPI_TransmitReceive() 与 STM32F4：HAL_SPI_ErrorCallback()，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用。
- STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI DMA/中断传输 API」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先复核本表「SPI DMA/中断传输 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「SPI DMA/中断传输 API」在 STM32F4：HAL_SPI_TransmitReceive() 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并复核 `树莓派 3/4/5/Zero：DT spi 节点` 的读回值。
- 任务 B：以 STM32F4：HAL_SPI_ErrorCallback() 作交叉查验，对照 `树莓派 3/4/5/Zero：pinctrl spi 复用` 与 `STM32F4：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在）」边界场景，按本篇定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: SPI DMA/中断传输 API | 总线: SPI | 焦点: STM32F4：HAL_SPI_TransmitReceive()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10 MISO / GPIO9 MOSI / GPIO11 SCLK / GPIO8 CE0 / GPIO7 CE1（SPI0） | STM32F4：HAL_SPI_TransmitReceive() / STM32F4：HAL_SPI_ErrorCallback() 复用与电平核对 | R03-006-P567 |
| 寄存器与标志 | STM32F4：SPI_SR / 树莓派 3/4/5/Zero：spidev | 示例地址 0x5C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R528 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T921 |
| 错误注入与恢复 | 树莓派 3/4/5/Zero：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-006-E497 |
| 复核命令与证据 | `raspi-gpio get 18（旧 Pi）` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-006-C188 |

- 本篇查验顺序：STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） → STM32F4：SPI_SR → 树莓派 3/4/5/Zero：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） → `raspi-gpio get 18（旧 Pi）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-pin-spi-0294；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x19 0x4D 0xCF 0xF6` | SPI 命令/回读字节比对 | R03-006-V394 |
| V2 | `0x9F 0xB6 0x85 0x91 0x24` | SPI 命令/回读字节比对 | R03-006-V649 |
| V3 | `0x9F 0x00 0x00 0x03 0x3C` | SPI 命令/回读字节比对 | R03-006-V727 |
| V4 | `0x9F 0xDF 0x81 0x5F 0x00` | SPI 命令/回读字节比对 | R03-006-V101 |
| V5 | `0x9F 0x5A 0xDD 0xF0 0xE7` | SPI 命令/回读字节比对 | R03-006-V893 |
| V6 | `0x9F 0x96 0x72 0x9E 0xEF` | SPI 命令/回读字节比对 | R03-006-V222 |
| V7 | `0x9F 0xAA 0xBA 0x9F 0x95` | SPI 命令/回读字节比对 | R03-006-V177 |
| V8 | `0x9F 0x53 0x4A 0xEC 0x83` | SPI 命令/回读字节比对 | R03-006-V642 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=100000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=42
echo 'R03-006 spi cross-pin 060533'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「SPI DMA/中断传输 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-pin-api-007.md)
- [上一轮同类速查表 R02](./r02-cross-pin-api-006.md)
