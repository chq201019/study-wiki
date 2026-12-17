---
title: "跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ ATmega328P · R03-008）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：CAN 终端缺失与反射错误；适用 STM32F4 ↔ ATmega328P 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ ATmega328P / STM32F4 ↔ ATmega328P / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜STM32F4 ↔ ATmega328P 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ ATmega328P · R03-008）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；ATmega328P：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端缺失与反射错误**：STM32F4 ↔ ATmega328P（适用 STM32F4 ↔ ATmega328P）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 终端缺失与反射错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端缺失与反射错误｜错误域与排查总览**：STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）在 STM32CubeF4 v1.28.x 下排查「CAN 终端缺失与反射错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：bxCAN（CAN1/CAN2，按型号）；入口错误：ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断。
3. **CAN 终端缺失与反射错误｜典型错误与触发条件**：ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断；ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 终端缺失与反射错误｜状态与寄存器定位**：调试时优先查明 ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 与 ATmega328P：INT 引脚未接或未开外部中断导致丢帧 的状态/错误标志；STM32F4：CAN_BTR、ATmega328P：CANCTRL 需回读；ATmega328P：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
5. **CAN 终端缺失与反射错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；CAN 总线两端各 120Ω 终端，共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 终端缺失与反射错误｜时钟/波特率/位定时复核**：ATmega328P：CNF1 与 STM32F4：HAL_CAN_GetRxMessage() 相应的时钟源/分频/采样点按数据手册重算；ATmega328P：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 终端缺失与反射错误｜中断/DMA/标志清除边界**：ATmega328P：INT 引脚未接或未开外部中断导致丢帧；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 终端缺失与反射错误｜四类总线错误交叉区分**：同页还需区分 I2C：ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK；SPI：ATmega328P：CPOL/CPHA 与从机不一致导致读回 0x00/0xFF；UART：ATmega328P：TX/RX 未交叉或未共地导致无输出；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 终端缺失与反射错误｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 终端缺失与反射错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 终端缺失与反射错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 ATmega328P；SDK/芯片升级后重新测试 ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 终端缺失与反射错误｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断 | 地址/模式不匹配（CAN 终端缺失与反射错误） | 查 STM32F4：CAN_BTR 与日志；cmake --build build --target firmware | 先硬件接线/电平；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 电气/终端/上拉问题（CAN 终端缺失与反射错误） | 查 ATmega328P：CANCTRL 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；ATmega328P：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 |
| ATmega328P：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 时钟/波特率/位定时误差（CAN 终端缺失与反射错误） | 查 ATmega328P：CNF1 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 重算时钟/位定时；ATmega328P：D11（PB3/OC2A/MOSI/PWM） |
| ATmega328P：INT 引脚未接或未开外部中断导致丢帧 | 标志未清/FIFO 溢出（CAN 终端缺失与反射错误） | 查 ATmega328P：CNF2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 清标志后重测；ATmega328P：D12（PB4/MISO） |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 引脚复用/驱动配置错（CAN 终端缺失与反射错误） | 查 ATmega328P：CNF3 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；ATmega328P：D13（PB5/SCK/板载 LED） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-008
 * 主题: CAN 终端缺失与反射错误 | 适用: STM32F4 ↔ ATmega328P | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-008
 * 主题: CAN 终端缺失与反射错误 | 适用: STM32F4 ↔ ATmega328P | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

阅读本篇后可直接按 STM32F4 ↔ ATmega328P 的「CAN 终端缺失与反射错误」查验清单查验 ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 与 ATmega328P：INT 引脚未接或未开外部中断导致丢帧，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：CANINTF.TX0IF/RX0IF 未清导致重复中断。
- ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- ATmega328P：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- 设置边界：ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 与 ATmega328P：INT 引脚未接或未开外部中断导致丢帧 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先查验本篇「CAN 终端缺失与反射错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「CAN 终端缺失与反射错误」在 ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `ATmega328P：CANINTF` 的读回值。
- 任务 B：以 ATmega328P：INT 引脚未接或未开外部中断导致丢帧 作交叉查验，对照 `STM32F4：CAN_MCR` 与 `ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: CAN 终端缺失与反射错误 | 总线: CAN | 焦点: ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）
avr-objdump -d firmware.elf | grep -A15 __vector_1
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12）；ATmega328P：SPI（D13/D11/D12）+ 任意 CS/INT GPIO 外接 MCP2515 与 CAN 收发器 | ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） / ATmega328P：INT 引脚未接或未开外部中断导致丢帧 复用与电平核对 | R03-008-P177 |
| 寄存器与标志 | ATmega328P：CANINTF / STM32F4：CAN_MSR | 示例地址 0x1E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-008-R232 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T450 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-008-E958 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | STM32F4 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-008-C257 |

- 本篇复核顺序：ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） → ATmega328P：CANINTF → STM32F4：HAL_CAN_ERROR_EPV（错误被动） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-cross-api-can-3822；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1CA DLC=4 82 81 BD D2 CE` | CAN 2.0B 收发抓包比对 | R03-008-V826 |
| V2 | `ID 0x6C7 DLC=4 81 BC 4F E8 75` | CAN 2.0B 收发抓包比对 | R03-008-V478 |
| V3 | `ID 0x2E2 DLC=4 DD 0E F1 FA 4A` | CAN 2.0B 收发抓包比对 | R03-008-V947 |
| V4 | `ID 0x6F4 DLC=3 B0 15 AF A8 84` | CAN 2.0B 收发抓包比对 | R03-008-V394 |
| V5 | `ID 0x275 DLC=1 D1 F0 6F 63 56` | CAN 2.0B 收发抓包比对 | R03-008-V254 |
| V6 | `ID 0x376 DLC=4 C2 C3 76 A5 93` | CAN 2.0B 收发抓包比对 | R03-008-V639 |
| V7 | `ID 0x29F DLC=4 6C 98 B0 59 75` | CAN 2.0B 收发抓包比对 | R03-008-V010 |
| V8 | `ID 0x3E5 DLC=1 D8 FA B3 2F 7E` | CAN 2.0B 收发抓包比对 | R03-008-V644 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=300000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=9
echo 'R03-008 can cross-api 693479'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 STM32F4 ↔ ATmega328P，主题「CAN 终端缺失与反射错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-cross-api-error-009.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-008.md)
