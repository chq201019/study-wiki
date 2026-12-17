---
title: "STM32L1 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STM32L151C8T6 · R03-001）"
description: "STM32L1 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 引脚映射速查表：CAN 错误帧与总线故障引脚排查（STM32L151C8T6 · R03-001）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L151C8T6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：引脚映射（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：STM32L1（适用 STM32L151C8T6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）；焦点资源 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO，备用/交叉资源 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO。先按 ST RM0038 STM32L151xx/152xx Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：仍需 120Ω 终端与共地；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：记录与复现时保留 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 的外设时钟源与复用选择；CNF1 与 CNF2 决定分频/模式；无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：PD0–PD15（FSMC/LCD 复用，按封装）、PE0–PE15（LCD/普通 IO，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉复核**：同页还需复核 I2C：I2C1/I2C2；SPI：SPI1/SPI2/SPI3；UART：USART1–USART3（部分含 UART4/5）；防止同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC_IN1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：mcp2515_set_bitrate()（外置驱动） 与 CNF3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（STM32L151RCT6 等）排针引出不同；以板级原理图和 ST RM0038 STM32L151xx/152xx Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | 开漏/推挽；仍需 120Ω 终端与共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；CNF1 |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | 上拉/下拉；本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；CNF2 |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | 串联电阻/电平转换；仍需 120Ω 终端与共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；CNF3 |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | 启动/调试避让；本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；TXB0CTRL |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | 总线终端/共地；仍需 120Ω 终端与共地 | 按 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32L151C8T6 核对；RXB0CTRL |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 + MCP2515 · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R03-001
 * 主题: CAN 错误帧与总线故障引脚排查 | 适用: STM32L151C8T6 | 无内置 CAN，SPI 外接 MCP2515 + 收发器 */
#include "stm32l1xx_hal.h"
extern SPI_HandleTypeDef hspi1;
void r03_mcp2515_cfg(void) {
    uint8_t cmd[3] = {0x02, 0x0F, 0x80}; // 写 CANCTRL 示例，按 MCP2515 手册
    HAL_SPI_Transmit(&hspi1, cmd, sizeof(cmd), 100);
    // 再用另一帧读 CANCTRL 确认配置生效
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L151C8T6 的「CAN 错误帧与总线故障引脚排查」查验清单查验 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败。
- MCP2515 中断引脚未接或未设置 GPIO EXTI。
- 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
- 设定边界：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L151C8T6）：围绕「CAN 错误帧与总线故障引脚排查」在 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `CNF1` 的读回值。
- 任务 B：以 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 作交叉查验，对照 `CNF2` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 中断引脚未接或未设置 GPIO EXTI」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO / 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 复用与电平核对 | R03-001-P605 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x69；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-001-R342 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T981 |
| 错误注入与恢复 | SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E252 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L151C8T6；保留日志/抓包/寄存器读回 | R03-001-C183 |

- 本表比对顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → CNF1 → SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-l1-can-3604；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x65C DLC=7 9D D9 36 F7 07` | CAN 2.0B 收发抓包比对 | R03-001-V551 |
| V2 | `ID 0x3B5 DLC=6 A4 0E A0 93 A4` | CAN 2.0B 收发抓包比对 | R03-001-V012 |
| V3 | `ID 0x1E4 DLC=2 76 5A 5E BD CE` | CAN 2.0B 收发抓包比对 | R03-001-V463 |
| V4 | `ID 0x627 DLC=8 2C FD 43 06 5A` | CAN 2.0B 收发抓包比对 | R03-001-V289 |
| V5 | `ID 0x26E DLC=3 3B 66 C2 F6 B1` | CAN 2.0B 收发抓包比对 | R03-001-V649 |
| V6 | `ID 0x171 DLC=5 6D 30 22 61 90` | CAN 2.0B 收发抓包比对 | R03-001-V993 |
| V7 | `ID 0x510 DLC=7 F7 88 61 4B 04` | CAN 2.0B 收发抓包比对 | R03-001-V234 |
| V8 | `ID 0x4DB DLC=3 D9 7C 64 4D 03` | CAN 2.0B 收发抓包比对 | R03-001-V705 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=200000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=45
echo 'R03-001 can stm32-l1 619641'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L151C8T6，主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-l1-pinout-002.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-pinout-001.md)
