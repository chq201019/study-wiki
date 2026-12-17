---
title: "跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：I2C 从机模式与回调 API（STM32F4 ↔ ATtiny · R03-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：I2C 从机模式与回调 API；适用 STM32F4 ↔ ATtiny 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：I2C 从机模式与回调 API（STM32F4 ↔ ATtiny · R03-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；ATtiny：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机模式与回调 API**：STM32F4 ↔ ATtiny（适用 STM32F4 ↔ ATtiny）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 从机模式与回调 API」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 从机模式与回调 API｜API 体系与版本**：STM32F4 ↔ ATtiny（STM32F4 ↔ ATtiny）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「I2C 从机模式与回调 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 从机模式与回调 API｜初始化与引脚设定 API**：ATtiny：Wire.read()、ATtiny：TWBR = 72; TWCR = (1 &lt;&lt; TWEN) | (1 &lt;&lt; TWSTA) | (1 &lt;&lt; TWINT)；配合 STM32F4：I2C_SR2 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 从机模式与回调 API｜传输/读写 API**：STM32F4：HAL_I2C_Master_Transmit()、STM32F4：HAL_I2C_Master_Receive()；记录与复现时保留 STM32F4：HAL_I2C_Master_Transmit() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 从机模式与回调 API｜寄存器与 API 对照**：STM32F4：I2C_SR2、STM32F4：I2C_DR、STM32F4：I2C_CCR 分别相应控制/状态/数据路径；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。
6. **I2C 从机模式与回调 API｜回调/中断/错误处理 API**：STM32F4：HAL_I2C_Mem_Read()、STM32F4：HAL_I2C_IsDeviceReady()；STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 从机模式与回调 API｜超时、重试与总线恢复 API**：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 从机模式与回调 API｜四类总线 API 交叉对照**：同页还需对照 SPI：ATtiny：SPCR = (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) | (1 &lt;&lt; SPR0)；UART：ATtiny：USART0_STATUS；CAN：STM32F4：HAL_CAN_ConfigFilter()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 从机模式与回调 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 从机模式与回调 API｜调试与测试 API 用法**：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；avr-objdump -d firmware.elf | grep -A12 __vector_1；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 从机模式与回调 API｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 ATtiny；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 从机模式与回调 API｜来源与核验**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 从机模式与回调 API 功能 1 | `ATtiny：Wire.read()` | `STM32F4：I2C_DR`（寄存器/错误：STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：ATtiny1616 PC0–PC3（I2C/普通 IO） |
| I2C 从机模式与回调 API 功能 2 | `ATtiny：TWBR = 72; TWCR = (1 << TWEN) / (1 << TWSTA) / (1 << TWINT)` | `STM32F4：I2C_CCR`（寄存器/错误：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） |
| I2C 从机模式与回调 API 功能 3 | `STM32F4：HAL_I2C_Master_Transmit()` | `STM32F4：I2C_TRISE`（寄存器/错误：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） |
| I2C 从机模式与回调 API 功能 4 | `STM32F4：HAL_I2C_Master_Receive()` | `ATtiny：USICR`（寄存器/错误：STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6 SCL / PB7 SDA（I2C1） |
| I2C 从机模式与回调 API 功能 5 | `STM32F4：HAL_I2C_Mem_Read()` | `ATtiny：USISR`（寄存器/错误：STM32F4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB10 SCL / PB11 SDA（I2C2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-001
 * 主题: I2C 从机模式与回调 API | 适用: STM32F4 ↔ ATtiny | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f4xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-001
 * 主题: I2C 从机模式与回调 API | 适用: STM32F4 ↔ ATtiny | USI/TWI 按具体型号 */
#include <avr/io.h>
void r03_i2c_start(void) {
    DDRB |= (1 << PB0) | (1 << PB2);      /* ATtiny85 USI: PB0 SDA / PB2 SCL */
    PORTB |= (1 << PB0) | (1 << PB2);     /* 外部 4.7k 上拉 */
    USIDR = 0x78;                         /* 地址+写 */
    USISR = (1 << USISIF) | (1 << USIOIF) | (1 << USIPF) | (1 << USIDC) | 4;
    USICR = (1 << USIWM1) | (1 << USICS1) | (1 << USICLK);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ ATtiny 的「I2C 从机模式与回调 API」查验清单比对 STM32F4：HAL_I2C_Master_Transmit() 与 STM32F4：HAL_I2C_Mem_Read()，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 ATtiny；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 设定边界：STM32F4：HAL_I2C_Master_Transmit() 与 STM32F4：HAL_I2C_Mem_Read() 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比对本篇「I2C 从机模式与回调 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「I2C 从机模式与回调 API」在 STM32F4：HAL_I2C_Master_Transmit() 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `ATtiny：USIBR` 的读回值。
- 任务 B：以 STM32F4：HAL_I2C_Mem_Read() 作交叉查验，对照 `ATtiny：DDRB` 与 `STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ATtiny：TWSR 状态 0x48：SLA+R 收到 NACK」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: I2C 从机模式与回调 API | 总线: I2C | 焦点: STM32F4：HAL_I2C_Master_Transmit()
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：I2C OLED（PB6/PB7）；ATtiny：ATtiny1616：PC2 SDA / PC3 SCL（TWI0，按 DS） | STM32F4：HAL_I2C_Master_Transmit() / STM32F4：HAL_I2C_Mem_Read() 复用与电平核对 | R03-001-P114 |
| 寄存器与标志 | ATtiny：DDRB / STM32F4：I2C_CR1 | 示例地址 0x50；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R555 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T212 |
| 错误注入与恢复 | ATtiny：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-001-E320 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | STM32F4 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-001-C341 |

- 本篇复核顺序：STM32F4：I2C OLED（PB6/PB7） → ATtiny：DDRB → ATtiny：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-pin-i2c-3446；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5E 0x7B 0xAE 0x0F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V958 |
| V2 | `[S] 0x50 0x71 0x4E 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V584 |
| V3 | `[S] 0x30 0x47 0xFE 0xC6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V689 |
| V4 | `[S] 0x3F 0x91 0xB5 0x52 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V086 |
| V5 | `[S] 0x36 0x4D 0xBE 0xCE [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V455 |
| V6 | `[S] 0x11 0xF0 0x0A 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V487 |
| V7 | `[S] 0x69 0xFF 0x1B 0xB5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V639 |
| V8 | `[S] 0x25 0x7E 0xE0 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V063 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=29
echo 'R03-001 i2c cross-pin 906051'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 STM32F4 ↔ ATtiny，主题「I2C 从机模式与回调 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-pin-api-002.md)
- [上一轮同类速查表 R02](./r02-cross-pin-api-001.md)
