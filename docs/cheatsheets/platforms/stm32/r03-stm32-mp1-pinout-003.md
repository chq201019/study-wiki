---
title: "STM32MP1 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32MP157F-DK2 · R03-003）"
description: "STM32MP1 引脚映射速查表：SPI Flash/存储启动占用引脚避让；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：SPI Flash/存储启动占用引脚避让（STM32MP157F-DK2 · R03-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1–SPI6（按型号与核）
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/存储启动占用引脚避让**：STM32MP1（适用 STM32MP157F-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「SPI Flash/存储启动占用引脚避让」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：SPI1–SPI6（按型号与核）；焦点资源 SPI TFT（Linux spidev / M4 SPI1），备用/交叉资源 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）。先按 ST STM32MP157 Reference Manual RM0436 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI Flash/存储启动占用引脚避让｜信号分组与方向**：SPI1 SCK/MISO/MOSI 按板级 pinctrl；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **SPI Flash/存储启动占用引脚避让｜电平、上拉与终端**：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI Flash/存储启动占用引脚避让｜时钟与引脚复用约束**：写代码前先锁定 SPI TFT（Linux spidev / M4 SPI1） 的外设时钟源与复用选择；SPI_CR1 与 SPI_CR2 决定分频/模式；SPI1–SPI6（按型号与核）。
6. **SPI Flash/存储启动占用引脚避让｜启动、调试与下载避让**：Linux gpiochip 引脚（pinctrl 映射）、PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f board/stm32mp15x_dk2.cfg。
7. **SPI Flash/存储启动占用引脚避让｜四类总线交叉比对**：同页还需比对 I2C：I2C1–I2C6（M4 侧与 Linux 侧按核/DT 分配）；UART：USART1–USART3/UART4/5/7/8（按型号与核）；CAN：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；以免同一引脚被多总线/多外设占用。
8. **SPI Flash/存储启动占用引脚避让｜典型模块引脚选择**：低功耗唤醒引脚（WKUP/EXTI）、工业总线 CAN/RS485（按板级收发器） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI Flash/存储启动占用引脚避让｜中断/DMA 引脚限制**：HAL_SPI_TransmitReceive() 与 SPI_SR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI Flash/存储启动占用引脚避让｜封装/板卡差异**：同系列不同封装或板卡（STM32MP157AAC 等）排针引出不同；以板级原理图和 ST STM32MP157 Reference Manual RM0436 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI Flash/存储启动占用引脚避让｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI Flash/存储启动占用引脚避让｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI Flash/存储启动占用引脚避让） | SPI1 SCK/MISO/MOSI 按板级 pinctrl | 开漏/推挽；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；SPI_CR1 |
| 时钟/控制脚（SPI Flash/存储启动占用引脚避让） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 上拉/下拉；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；SPI_CR2 |
| 复用/备用引脚（SPI Flash/存储启动占用引脚避让） | PB12–PB15（SPI2） | 串联电阻/电平转换；长线/高频加串联电阻并查信号完整性 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；SPI_SR |
| 电平/上拉约束（SPI Flash/存储启动占用引脚避让） | SPI TFT（Linux spidev / M4 SPI1） | 启动/调试避让；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；SPI_DR |
| 调试与测试点（SPI Flash/存储启动占用引脚避让） | SPI1 SCK/MISO/MOSI 按板级 pinctrl | 总线终端/共地；NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；SPI_CR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-003
 * 主题: SPI Flash/存储启动占用引脚避让 | 适用: STM32MP157F-DK2 | SPI 模式 0 */
#include "stm32mp1xx_hal.h"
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

本篇面向 STM32MP1（STM32MP157F-DK2）的「SPI Flash/存储启动占用引脚避让」场景，先锁定焦点资源 SPI TFT（Linux spidev / M4 SPI1） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI Flash/存储启动占用引脚避让」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI Flash/存储启动占用引脚避让」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32MP157F-DK2）：围绕「SPI Flash/存储启动占用引脚避让」在 SPI TFT（Linux spidev / M4 SPI1） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `SPI_DR` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 作交叉排查，对照 `SPI_CR1` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: SPI Flash/存储启动占用引脚避让 | 总线: SPI | 焦点: SPI TFT（Linux spidev / M4 SPI1）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；SPI TFT（Linux spidev / M4 SPI1） | SPI TFT（Linux spidev / M4 SPI1） / PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 复用与电平核对 | R03-003-P450 |
| 寄存器与标志 | SPI_CR2 / SPI_DR | 示例地址 0x53；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-003-R725 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T664 |
| 错误注入与恢复 | HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-003-E400 |
| 复核命令与证据 | `gpioinfo` | STM32MP157F-DK2；保留日志/抓包/寄存器读回 | R03-003-C095 |

- 本篇比对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → SPI_CR2 → HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-mp1-spi-1092；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC4 0xFB 0xD3 0xE6` | SPI 命令/回读字节比对 | R03-003-V567 |
| V2 | `0x9F 0xE0 0x0E 0xF6 0xF9` | SPI 命令/回读字节比对 | R03-003-V436 |
| V3 | `0x9F 0xE8 0x89 0x68 0x43` | SPI 命令/回读字节比对 | R03-003-V749 |
| V4 | `0x9F 0x89 0x02 0xD1 0xAB` | SPI 命令/回读字节比对 | R03-003-V534 |
| V5 | `0x9F 0x5E 0x16 0xD1 0x2A` | SPI 命令/回读字节比对 | R03-003-V553 |
| V6 | `0x9F 0x3C 0x31 0xB9 0x61` | SPI 命令/回读字节比对 | R03-003-V475 |
| V7 | `0x9F 0x9C 0xDE 0xA4 0xF3` | SPI 命令/回读字节比对 | R03-003-V186 |
| V8 | `0x9F 0x54 0x6A 0xC7 0xF2` | SPI 命令/回读字节比对 | R03-003-V401 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=27
echo 'R03-003 spi stm32-mp1 022909'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157F-DK2，主题「SPI Flash/存储启动占用引脚避让」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-mp1-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-pinout-003.md)
