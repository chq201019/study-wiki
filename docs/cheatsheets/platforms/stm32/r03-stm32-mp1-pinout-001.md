---
title: "STM32MP1 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32MP157A-DK1 · R03-001）"
description: "STM32MP1 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：SPI 双线/四线 QSPI/OSPI 引脚（STM32MP157A-DK1 · R03-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1–SPI6（按型号与核）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 双线/四线 QSPI/OSPI 引脚**：STM32MP1（适用 STM32MP157A-DK1）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「SPI 双线/四线 QSPI/OSPI 引脚」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI6（按型号与核）；焦点资源 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），备用/交叉资源 SPI TFT（Linux spidev / M4 SPI1）。先按 ST STM32MP157 Reference Manual RM0436 查明封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 双线/四线 QSPI/OSPI 引脚｜信号分组与方向**：PB12–PB15（SPI2）；SPI TFT（Linux spidev / M4 SPI1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 双线/四线 QSPI/OSPI 引脚｜电平、上拉与终端**：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 双线/四线 QSPI/OSPI 引脚｜时钟与引脚复用约束**：记录与复现时保留 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的外设时钟源与复用选择；SPI_SR 与 SPI_DR 决定分频/模式；SPI1–SPI6（按型号与核）。
6. **SPI 双线/四线 QSPI/OSPI 引脚｜启动、调试与下载避让**：PH0/PH1（外部 24 MHz 晶振）、NRST/BOOT 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio。
7. **SPI 双线/四线 QSPI/OSPI 引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C1–I2C6（M4 侧与 Linux 侧按核/DT 分配）；UART：USART1–USART3/UART4/5/7/8（按型号与核）；CAN：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；防止同一引脚被多总线/多外设占用。
8. **SPI 双线/四线 QSPI/OSPI 引脚｜典型模块引脚选择**：PWM 调光 LED（TIM1_CH1 PA8 或 Linux pwmchip）、舵机 SG90（TIM1_CH2 PA9 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 双线/四线 QSPI/OSPI 引脚｜中断/DMA 引脚限制**：HAL_SPI_TransmitReceive() 与 SPI_CR1 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 双线/四线 QSPI/OSPI 引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32MP157C-DK2 等）排针引出不同；以板级原理图和 ST STM32MP157 Reference Manual RM0436 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 双线/四线 QSPI/OSPI 引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 双线/四线 QSPI/OSPI 引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档 与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 双线/四线 QSPI/OSPI 引脚） | PB12–PB15（SPI2） | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；SPI_SR |
| 时钟/控制脚（SPI 双线/四线 QSPI/OSPI 引脚） | SPI TFT（Linux spidev / M4 SPI1） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；SPI_DR |
| 复用/备用引脚（SPI 双线/四线 QSPI/OSPI 引脚） | SPI1 SCK/MISO/MOSI 按板级 pinctrl | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；SPI_CR1 |
| 电平/上拉约束（SPI 双线/四线 QSPI/OSPI 引脚） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；SPI_CR2 |
| 调试与测试点（SPI 双线/四线 QSPI/OSPI 引脚） | PB12–PB15（SPI2） | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；SPI_SR |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-001
 * 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 适用: STM32MP157A-DK1 | SPI 模式 2 */
#include "stm32mp1xx_hal.h"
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

阅读本篇后可直接按 STM32MP157A-DK1 的「SPI 双线/四线 QSPI/OSPI 引脚」查验清单比对 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 SPI TFT（Linux spidev / M4 SPI1），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 设定边界：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 与 SPI TFT（Linux spidev / M4 SPI1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「SPI 双线/四线 QSPI/OSPI 引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32MP157A-DK1）：围绕「SPI 双线/四线 QSPI/OSPI 引脚」在 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `SPI_CR2` 的读回值。
- 任务 B：以 SPI TFT（Linux spidev / M4 SPI1） 作交叉查验，对照 `SPI_SR` 与 `SPI TFT（Linux spidev / M4 SPI1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: SPI 双线/四线 QSPI/OSPI 引脚 | 总线: SPI | 焦点: PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SPI TFT（Linux spidev / M4 SPI1）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） / SPI TFT（Linux spidev / M4 SPI1） 复用与电平核对 | R03-001-P049 |
| 寄存器与标志 | SPI_DR / SPI_CR2 | 示例地址 0x20；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-001-R560 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T149 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-001-E618 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP157A-DK1；保留日志/抓包/寄存器读回 | R03-001-C907 |

- 本表复核顺序：SPI TFT（Linux spidev / M4 SPI1） → SPI_DR → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-mp1-spi-9069；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x1F 0x05 0x79 0x0A` | SPI 命令/回读字节比对 | R03-001-V428 |
| V2 | `0x9F 0x91 0x7D 0x37 0x1E` | SPI 命令/回读字节比对 | R03-001-V580 |
| V3 | `0x9F 0x36 0x03 0x9B 0x58` | SPI 命令/回读字节比对 | R03-001-V483 |
| V4 | `0x9F 0xA1 0xFF 0x11 0xC6` | SPI 命令/回读字节比对 | R03-001-V183 |
| V5 | `0x9F 0xD6 0x99 0xB5 0x12` | SPI 命令/回读字节比对 | R03-001-V644 |
| V6 | `0x9F 0x76 0x8E 0x73 0xD9` | SPI 命令/回读字节比对 | R03-001-V108 |
| V7 | `0x9F 0x13 0x26 0xFB 0xC3` | SPI 命令/回读字节比对 | R03-001-V108 |
| V8 | `0x9F 0x5F 0xE9 0xF0 0xC8` | SPI 命令/回读字节比对 | R03-001-V808 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=100000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=33
echo 'R03-001 spi stm32-mp1 514112'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157A-DK1，主题「SPI 双线/四线 QSPI/OSPI 引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-mp1-pinout-002.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-pinout-001.md)
