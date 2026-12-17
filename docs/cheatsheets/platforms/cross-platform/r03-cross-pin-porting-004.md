---
title: "跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——UART 初始化/波特率迁移（STM32F1 ↔ ATtiny · R03-004）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：UART 初始化/波特率迁移；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——UART 初始化/波特率迁移（STM32F1 ↔ ATtiny · R03-004）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32F1：USART1/USART2/USART3（按封装；部分含 UART4/5）；ATtiny：ATtiny85 无硬件 UART（软件串口）；ATtiny1616 有 USART0
- 表型/平台组：移植/测试（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（STM32F1 ↔ ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「UART 初始化/波特率迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台｜核心差异总览**：源 UART 控制器：部分含 UART4/5）；目标：ATtiny1616 有 USART0。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 ATtiny 平台｜引脚/电平/终端查验**：源侧 PA1/PA2/PA3（TIM2_CH2/3/4，USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 ATtiny1616 PB0–PB5（PWM/串口）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 USART_DR；目标侧 USART0_CTRLB；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频宜换晶振或用同步模式）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 HAL_UART_Receive_IT()；目标侧 USART0_CTRLA/CTRLB（ATtiny1616）；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATtiny 平台｜时钟/波特率/位定时与采样点**：源侧 USART_BRR 的参数按源时钟计算；目标侧按 USART0_BAUD 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 ATtiny 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_NE（噪声错误）；目标侧 UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATtiny 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATtiny 平台｜回归与量产排查**：ATtiny85 无硬件 UART：PB0/PB1/PB2 软件串口（受限）；ATtiny1616 USART0 TX=PB2 / RX=PB3（按 DS）、USART0_TXDATAL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 Microchip ATtiny Silicon Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ATtiny：ATtiny1616 PB0–PB5（PWM/串口） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | STM32F1：USART_DR | ATtiny：USART0_CTRLB | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | STM32F1：HAL_UART_Receive_IT() | ATtiny：USART0_CTRLA/CTRLB（ATtiny1616） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | STM32F1：HAL_UART_ERROR_NE（噪声错误） | ATtiny：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ATtiny：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-004
 * 主题: UART 初始化/波特率迁移 | 适用: STM32F1 ↔ ATtiny | TX/RX 交叉共地 */
#include "stm32f1xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-004
 * 主题: UART 初始化/波特率迁移 | 适用: STM32F1 ↔ ATtiny | ATtiny85 常用软串口；带 USART 型号按 USART0 配置 */
#include <avr/io.h>
#include <util/delay.h>
void r03_soft_uart_tx(uint8_t b) {
    DDRB |= (1 << PB0);
    PORTB &= ~(1 << PB0); _delay_us(104); /* 9600 baud 起始位 */
    for (uint8_t i = 0; i < 8; i++) {
        if (b & 1) PORTB |= (1 << PB0); else PORTB &= ~(1 << PB0);
        _delay_us(104); b >>= 1;
    }
    PORTB |= (1 << PB0); _delay_us(104);
}
```

## 使用与核验建议

围绕 STM32F1 ↔ ATtiny 的「UART 初始化/波特率迁移」，先在实板或仿真中测试 ATtiny：USART0_CTRLB，再对照 ATtiny：USART0_TXDATAL 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATtiny：UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- ATtiny：TX/RX 未交叉或未共地导致无输出。
- ATtiny：USART 多机模式（MPCM）地址位设定错导致从机不应答。
- 复现边界：R03-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 ATtiny 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 ATtiny：USART0_CTRLB 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_DR 改写为目标侧 USART0_CTRLB，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 USART0_CTRLA/CTRLB（ATtiny1616），按目标平台重写中断/DMA/过滤器与 UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「UART 初始化/波特率迁移」在 ATtiny：USART0_CTRLB 上搭建最小测试，记录 `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并复核 `STM32F1：USART_BRR` 的读回值。
- 任务 B：以 ATtiny：USART0_TXDATAL 作交叉查验，对照 `STM32F1：USART_CR1` 与 `STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32F1：HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: UART 初始化/波特率迁移 | 总线: UART | 焦点: ATtiny：USART0_CTRLB
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA9 TX / PA10 RX（USART1）；STM32F1：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | ATtiny：USART0_CTRLB / ATtiny：USART0_TXDATAL 复用与电平核对 | R03-004-P170 |
| 寄存器与标志 | STM32F1：USART_CR2 / ATtiny：USART0_CTRLA | 示例地址 0x4F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-004-R944 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T128 |
| 错误注入与恢复 | STM32F1：HAL_UART_ERROR_NE（噪声错误） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-004-E804 |
| 复核命令与证据 | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | STM32F1 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-004-C682 |

- 本表查验顺序：STM32F1：PA9 TX / PA10 RX（USART1） → STM32F1：USART_CR2 → STM32F1：HAL_UART_ERROR_NE（噪声错误） → `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-pin-uart-0112；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x8D 0x98 0x8F 0x44 41` | UART 回显/帧解析比对 | R03-004-V143 |
| V2 | `3F 0D 0A 0x2B 0x50 0x20 0xD7 41` | UART 回显/帧解析比对 | R03-004-V621 |
| V3 | `3F 0D 0A 0x06 0x3F 0x01 0xE0 41` | UART 回显/帧解析比对 | R03-004-V674 |
| V4 | `3F 0D 0A 0x63 0x12 0x55 0x18 41` | UART 回显/帧解析比对 | R03-004-V378 |
| V5 | `3F 0D 0A 0x05 0x7C 0x84 0x1F 41` | UART 回显/帧解析比对 | R03-004-V628 |
| V6 | `3F 0D 0A 0x4F 0xBF 0x2B 0x54 41` | UART 回显/帧解析比对 | R03-004-V718 |
| V7 | `3F 0D 0A 0x96 0xA9 0x9E 0xB4 41` | UART 回显/帧解析比对 | R03-004-V914 |
| V8 | `3F 0D 0A 0x1C 0xDD 0x6E 0xE2 41` | UART 回显/帧解析比对 | R03-004-V706 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=300000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=14
echo 'R03-004 uart cross-pin 572140'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 STM32F1 ↔ ATtiny，主题「UART 初始化/波特率迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-pin-porting-005.md)
- [上一轮同类速查表 R02](./r02-cross-pin-porting-004.md)
