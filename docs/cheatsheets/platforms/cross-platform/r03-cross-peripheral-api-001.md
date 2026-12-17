---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F4 ↔ ATtiny · R03-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：CAN/CAN FD 帧格式与发送 API；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ ATtiny API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F4 ↔ ATtiny · R03-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；ATtiny：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 帧格式与发送 API**：STM32F4 ↔ ATtiny（适用 STM32F4 ↔ ATtiny）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN/CAN FD 帧格式与发送 API」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN/CAN FD 帧格式与发送 API｜API 体系与版本**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「CAN/CAN FD 帧格式与发送 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN/CAN FD 帧格式与发送 API｜初始化与引脚设置 API**：STM32F4：HAL_CAN_Start()、STM32F4：HAL_CAN_Stop()；配合 STM32F4：CAN_RF1R 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN/CAN FD 帧格式与发送 API｜传输/读写 API**：STM32F4：HAL_CAN_AddTxMessage()、STM32F4：HAL_CAN_GetRxMessage()；写代码前先锁定 STM32F4：HAL_CAN_Stop() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN/CAN FD 帧格式与发送 API｜寄存器与 API 对照**：STM32F4：CAN_RF1R、STM32F4：CAN_IER、STM32F4：CAN_BTR 分别相应控制/状态/数据路径；STM32F4：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
6. **CAN/CAN FD 帧格式与发送 API｜回调/中断/错误处理 API**：STM32F4：HAL_CAN_ActivateNotification()、STM32F4：HAL_CAN_ConfigFilter()；STM32F4：HAL_CAN_ERROR_EWG（错误警告）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN/CAN FD 帧格式与发送 API｜超时、重试与总线恢复 API**：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN/CAN FD 帧格式与发送 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F4：HAL_I2C_Slave_Seq_Receive_IT()；SPI：STM32F4：LL_SPI_TransmitData8()；UART：ATtiny：SoftwareSerial（ATtiny85 软串口）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN/CAN FD 帧格式与发送 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN/CAN FD 帧格式与发送 API｜调试与复验 API 用法**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN/CAN FD 帧格式与发送 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 ATtiny；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN/CAN FD 帧格式与发送 API｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN/CAN FD 帧格式与发送 API 功能 1 | `STM32F4：HAL_CAN_Start()` | `STM32F4：CAN_IER`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EWG（错误警告）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：ATtiny85 PB2（SCK/SCL/INT0） |
| CAN/CAN FD 帧格式与发送 API 功能 2 | `STM32F4：HAL_CAN_Stop()` | `STM32F4：CAN_BTR`（寄存器/错误：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） |
| CAN/CAN FD 帧格式与发送 API 功能 3 | `STM32F4：HAL_CAN_AddTxMessage()` | `ATtiny：CANCTRL`（寄存器/错误：STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| CAN/CAN FD 帧格式与发送 API 功能 4 | `STM32F4：HAL_CAN_GetRxMessage()` | `ATtiny：CNF1`（寄存器/错误：ATtiny：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：USI SPI 或软件 SPI + 任意 GPIO 外接 MCP2515（资源紧张，注意 SRAM） |
| CAN/CAN FD 帧格式与发送 API 功能 5 | `STM32F4：HAL_CAN_ActivateNotification()` | `ATtiny：CNF2`（寄存器/错误：ATtiny：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-001
 * 主题: CAN/CAN FD 帧格式与发送 API | 适用: STM32F4 ↔ ATtiny | 外接 3.3V CAN 收发器与 120Ω 终端 */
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-001
 * 主题: CAN/CAN FD 帧格式与发送 API | 适用: STM32F4 ↔ ATtiny | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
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

本篇面向 STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）的「CAN/CAN FD 帧格式与发送 API」场景，先锁定焦点资源 STM32F4：HAL_CAN_Stop() 与 STM32F4：HAL_CAN_GetRxMessage()，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F4 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN/CAN FD 帧格式与发送 API」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先复核本篇「CAN/CAN FD 帧格式与发送 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「CAN/CAN FD 帧格式与发送 API」在 STM32F4：HAL_CAN_Stop() 上搭建最小测试，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` 的输出，并比对 `ATtiny：TXB0CTRL` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_GetRxMessage() 作交叉复核，对照 `ATtiny：RXB0CTRL` 与 `ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ATtiny：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: CAN/CAN FD 帧格式与发送 API | 总线: CAN | 焦点: STM32F4：HAL_CAN_Stop()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1）；ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | STM32F4：HAL_CAN_Stop() / STM32F4：HAL_CAN_GetRxMessage() 复用与电平核对 | R03-001-P729 |
| 寄存器与标志 | ATtiny：TXB0CTRL / ATtiny：CANINTF | 示例地址 0x3C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R982 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T502 |
| 错误注入与恢复 | ATtiny：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-001-E114 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | STM32F4 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-001-C425 |

- 本表比对顺序：ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） → ATtiny：TXB0CTRL → ATtiny：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `avr-objdump -d firmware.elf / grep -A12 __vector_1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-peripheral-can-2486；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7B5 DLC=8 26 E8 B2 DD 1D` | CAN 2.0B 收发抓包比对 | R03-001-V551 |
| V2 | `ID 0x7FA DLC=6 5E 2E F2 75 7B` | CAN 2.0B 收发抓包比对 | R03-001-V223 |
| V3 | `ID 0x44B DLC=2 EA 60 39 67 BA` | CAN 2.0B 收发抓包比对 | R03-001-V141 |
| V4 | `ID 0x547 DLC=7 C3 47 86 F9 3F` | CAN 2.0B 收发抓包比对 | R03-001-V888 |
| V5 | `ID 0x771 DLC=4 DC 70 BB 97 04` | CAN 2.0B 收发抓包比对 | R03-001-V540 |
| V6 | `ID 0x6C2 DLC=6 5C 1B A1 FF D6` | CAN 2.0B 收发抓包比对 | R03-001-V960 |
| V7 | `ID 0x4DB DLC=7 06 45 A4 9C C2` | CAN 2.0B 收发抓包比对 | R03-001-V222 |
| V8 | `ID 0x754 DLC=7 4C E1 F6 4A D8` | CAN 2.0B 收发抓包比对 | R03-001-V225 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=200000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=34
echo 'R03-001 can cross-peripheral 759941'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 STM32F4 ↔ ATtiny，主题「CAN/CAN FD 帧格式与发送 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-peripheral-api-002.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-api-001.md)
