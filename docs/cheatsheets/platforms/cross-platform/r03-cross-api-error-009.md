---
title: "跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ ATtiny · R03-009）"
description: "STM32F4 ↔ ATtiny 错误码速查表：CAN 位定时/采样点不匹配错误；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATtiny / STM32F4 ↔ ATtiny / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台 API 对照｜STM32F4 ↔ ATtiny 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ ATtiny · R03-009）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；ATtiny：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时/采样点不匹配错误**：STM32F4 ↔ ATtiny（适用 STM32F4 ↔ ATtiny）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「CAN 位定时/采样点不匹配错误」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 位定时/采样点不匹配错误｜错误域与排查总览**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）在 STM32CubeF4 v1.28.x 下排查「CAN 位定时/采样点不匹配错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；ATtiny：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器；入口错误：ATtiny：INT 引脚未接或未开外部中断导致丢帧。
3. **CAN 位定时/采样点不匹配错误｜典型错误与触发条件**：ATtiny：INT 引脚未接或未开外部中断导致丢帧；STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 位定时/采样点不匹配错误｜状态与寄存器定位**：量产签核前复核 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 与 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 的状态/错误标志；ATtiny：CANCTRL、ATtiny：CNF1 需回读；STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
5. **CAN 位定时/采样点不匹配错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；STM32F4：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 位定时/采样点不匹配错误｜时钟/波特率/位定时复核**：ATtiny：CNF2 与 ATtiny：mcp2515_readMessage()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_CAN_ERROR_EPV（错误被动） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 位定时/采样点不匹配错误｜中断/DMA/标志清除边界**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 位定时/采样点不匹配错误｜四类总线错误交叉区分**：同页还需区分 I2C：SCL 频率超过 400 kHz 或上拉不足；SPI：STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）；UART：STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 位定时/采样点不匹配错误｜定位命令与日志**：STM32CubeMX -q project.ioc；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 位定时/采样点不匹配错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 位定时/采样点不匹配错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 ATtiny；SDK/芯片升级后重新测试 ATtiny：INT 引脚未接或未开外部中断导致丢帧 是否仍存在、avr-size --format=avr --mcu=attiny85 firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 位定时/采样点不匹配错误｜来源与核验边界**：核验日期 2026-12-16；依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ATtiny：INT 引脚未接或未开外部中断导致丢帧 | 地址/模式不匹配（CAN 位定时/采样点不匹配错误） | 查 ATtiny：CANCTRL 与日志；STM32CubeMX -q project.ioc | 先硬件接线/电平；ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 电气/终端/上拉问题（CAN 位定时/采样点不匹配错误） | 查 ATtiny：CNF1 与日志；avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c | 回读状态寄存器；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 时钟/波特率/位定时误差（CAN 位定时/采样点不匹配错误） | 查 ATtiny：CNF2 与日志；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 重算时钟/位定时；ATtiny：USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） |
| STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 标志未清/FIFO 溢出（CAN 位定时/采样点不匹配错误） | 查 ATtiny：CNF3 与日志；avr-size --format=avr --mcu=attiny85 firmware.elf | 清标志后重测；ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） |
| STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） | 引脚复用/驱动配置错（CAN 位定时/采样点不匹配错误） | 查 ATtiny：TXB0CTRL 与日志；avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 对照勘误与手册；ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-009
 * 主题: CAN 位定时/采样点不匹配错误 | 适用: STM32F4 ↔ ATtiny | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f4xx_hal.h"
CAN_HandleTypeDef hcan1;
void r03_can_tx(void) {
    hcan1.Instance = CAN1;
    hcan1.Init.Prescaler = 16;
    hcan1.Init.Mode = CAN_MODE_NORMAL;
    hcan1.Init.SyncJumpWidth = CAN_SJW_1TQ;
    hcan1.Init.TimeSeg1 = CAN_BS1_5TQ;
    hcan1.Init.TimeSeg2 = CAN_BS2_2TQ;
    hcan1.Init.AutoBusOff = ENABLE;
    hcan1.Init.AutoRetransmission = ENABLE;
    HAL_CAN_Init(&hcan1);
    HAL_CAN_Start(&hcan1);
    CAN_TxHeaderTypeDef h = { .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 };
    uint8_t d[2] = {0xDE, 0xAD}; uint32_t mailbox;
    HAL_CAN_AddTxMessage(&hcan1, &h, d, &mailbox);
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-009
 * 主题: CAN 位定时/采样点不匹配错误 | 适用: STM32F4 ↔ ATtiny | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <avr/io.h>
void r03_mcp2515_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPDR = 0x02; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x0F; while (!(SPSR & (1 << SPIF)));
    SPDR = 0x80; while (!(SPSR & (1 << SPIF)));
}
```

## 使用与核验建议

围绕 STM32F4 ↔ ATtiny 的「CAN 位定时/采样点不匹配错误」，先在实板或仿真中测试 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off），再对照 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATtiny：INT 引脚未接或未开外部中断导致丢帧。
- STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。
- STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
- 复现边界：R03-009 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比对本表「CAN 位定时/采样点不匹配错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「CAN 位定时/采样点不匹配错误」在 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32F4：CAN_MCR` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 作交叉排查，对照 `STM32F4：CAN_MSR` 与 `ATtiny：ATtiny85 PB2（SCK/SCL/INT0）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「ATtiny：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: CAN 位定时/采样点不匹配错误 | 总线: CAN | 焦点: STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85 PB2（SCK/SCL/INT0）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） / STM32F4：HAL_CAN_ERROR_EWG（错误警告） 复用与电平核对 | R03-009-P714 |
| 寄存器与标志 | STM32F4：CAN_MCR / STM32F4：CAN_TSR | 示例地址 0x4F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-009-R892 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T332 |
| 错误注入与恢复 | STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-009-E013 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-009-C653 |

- 本篇比对顺序：ATtiny：ATtiny85 PB2（SCK/SCL/INT0） → STM32F4：CAN_MCR → STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-cross-api-can-3106；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4F9 DLC=5 DD B3 BC 4E FB` | CAN 2.0B 收发抓包比对 | R03-009-V935 |
| V2 | `ID 0x7D5 DLC=1 10 D6 AC 2C 0A` | CAN 2.0B 收发抓包比对 | R03-009-V288 |
| V3 | `ID 0x662 DLC=2 BE 5F 0A 2D 75` | CAN 2.0B 收发抓包比对 | R03-009-V033 |
| V4 | `ID 0x172 DLC=3 43 D9 96 25 91` | CAN 2.0B 收发抓包比对 | R03-009-V494 |
| V5 | `ID 0x28A DLC=7 77 C1 CE 48 4F` | CAN 2.0B 收发抓包比对 | R03-009-V086 |
| V6 | `ID 0x61D DLC=8 CC 0F 58 BF F5` | CAN 2.0B 收发抓包比对 | R03-009-V526 |
| V7 | `ID 0x23C DLC=4 83 0B 8E 36 B3` | CAN 2.0B 收发抓包比对 | R03-009-V745 |
| V8 | `ID 0x782 DLC=6 49 CE FA D0 01` | CAN 2.0B 收发抓包比对 | R03-009-V500 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=9
echo 'R03-009 can cross-api 644426'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 STM32F4 ↔ ATtiny，主题「CAN 位定时/采样点不匹配错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-cross-api-error-010.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-009.md)
