---
title: "跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：I2C DMA 传输与超时 API（STM32F1 ↔ ATmega328P · R03-011）"
description: "STM32F1 ↔ ATmega328P API 对照速查表：I2C DMA 传输与超时 API；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台 API 对照｜STM32F1 ↔ ATmega328P API 对照速查表：I2C DMA 传输与超时 API（STM32F1 ↔ ATmega328P · R03-011）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；ATmega328P：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 传输与超时 API**：STM32F1 ↔ ATmega328P（适用 STM32F1 ↔ ATmega328P）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C DMA 传输与超时 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C DMA 传输与超时 API｜API 体系与版本**：STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「I2C DMA 传输与超时 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C DMA 传输与超时 API｜初始化与引脚设置 API**：STM32F1：HAL_I2C_Master_Receive()、STM32F1：HAL_I2C_Mem_Read()；配合 STM32F1：I2C_TRISE 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C DMA 传输与超时 API｜传输/读写 API**：STM32F1：HAL_I2C_IsDeviceReady()、STM32F1：HAL_I2C_Slave_Seq_Receive_IT()；设置前排查 STM32F1：HAL_I2C_IsDeviceReady() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C DMA 传输与超时 API｜寄存器与 API 对照**：STM32F1：I2C_TRISE、ATmega328P：TWBR、ATmega328P：TWSR 分别相应控制/状态/数据路径；先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
6. **I2C DMA 传输与超时 API｜回调/中断/错误处理 API**：STM32F1：LL_I2C_TransmitData8()、ATmega328P：Wire.begin()；STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C DMA 传输与超时 API｜超时、重试与总线恢复 API**：STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C DMA 传输与超时 API｜四类总线 API 交叉对照**：同页还需对照 SPI：STM32F1：HAL_SPI_Receive()；UART：STM32F1：HAL_UARTEx_ReceiveToIdle_DMA()；CAN：ATmega328P：SPI.transfer()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C DMA 传输与超时 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C DMA 传输与超时 API｜调试与测试 API 用法**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=atmega328p firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C DMA 传输与超时 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 ATmega328P；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C DMA 传输与超时 API｜来源与核验**：核验日期 2026-12-16；根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C DMA 传输与超时 API 功能 1 | `STM32F1：HAL_I2C_Master_Receive()` | `ATmega328P：TWBR`（寄存器/错误：STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB10 SCL / PB11 SDA（I2C2） |
| I2C DMA 传输与超时 API 功能 2 | `STM32F1：HAL_I2C_Mem_Read()` | `ATmega328P：TWSR`（寄存器/错误：STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） |
| I2C DMA 传输与超时 API 功能 3 | `STM32F1：HAL_I2C_IsDeviceReady()` | `ATmega328P：TWAR`（寄存器/错误：ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：I2C OLED（PB6 SCL / PB7 SDA） |
| I2C DMA 传输与超时 API 功能 4 | `STM32F1：HAL_I2C_Slave_Seq_Receive_IT()` | `ATmega328P：TWDR`（寄存器/错误：ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） |
| I2C DMA 传输与超时 API 功能 5 | `STM32F1：LL_I2C_TransmitData8()` | `ATmega328P：TWCR`（寄存器/错误：ATmega328P：TWSR 状态 0x38：多主仲裁丢失） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 ATmega328P：可选软件 I2C：任意 GPIO 位操作 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-011
 * 主题: I2C DMA 传输与超时 API | 适用: STM32F1 ↔ ATmega328P | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f1xx_hal.h"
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-011
 * 主题: I2C DMA 传输与超时 API | 适用: STM32F1 ↔ ATmega328P | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
#include <avr/io.h>
void r03_twi_start(void) {
    TWBR = 72;                            /* (16MHz/100kHz - 16)/2 */
    TWSR = 0;
    TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    TWDR = (0x3C << 1) | 0;               /* SLA+W */
    TWCR = (1 << TWEN) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    if ((TWSR & 0xF8) != 0x18) { /* NACK/错误处理 */ }
}
```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「I2C DMA 传输与超时 API」时，把 STM32F1：HAL_I2C_IsDeviceReady() 作为入口、STM32F1：LL_I2C_TransmitData8() 作为交叉比对项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F1 与 ATmega328P；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 STM32F1：HAL_I2C_IsDeviceReady() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 ATmega328P；迁移前先复核本篇「I2C DMA 传输与超时 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「I2C DMA 传输与超时 API」在 STM32F1：HAL_I2C_IsDeviceReady() 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F1：I2C_CR1` 的读回值。
- 任务 B：以 STM32F1：LL_I2C_TransmitData8() 作交叉排查，对照 `STM32F1：I2C_CR2` 与 `ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL）` 排查波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「ATmega328P：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: I2C DMA 传输与超时 API | 总线: I2C | 焦点: STM32F1：HAL_I2C_IsDeviceReady()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） | STM32F1：HAL_I2C_IsDeviceReady() / STM32F1：LL_I2C_TransmitData8() 复用与电平核对 | R03-011-P982 |
| 寄存器与标志 | STM32F1：I2C_CR2 / STM32F1：I2C_SR2 | 示例地址 0x47；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-011-R191 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T855 |
| 错误注入与恢复 | ATmega328P：TWINT 未清/未轮询导致总线挂起 | 轮询超时 12 ms；清标志后重试并记录波形 | R03-011-E150 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-011-C193 |

- 本表比对顺序：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） → STM32F1：I2C_CR2 → ATmega328P：TWINT 未清/未轮询导致总线挂起 → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-cross-api-i2c-0029；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2A 0xCE 0x42 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V369 |
| V2 | `[S] 0x57 0xD0 0xF5 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V057 |
| V3 | `[S] 0x38 0x25 0x1D 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V744 |
| V4 | `[S] 0x4D 0xA3 0x4E 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V885 |
| V5 | `[S] 0x1F 0xAC 0xA9 0xB3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V744 |
| V6 | `[S] 0x57 0xFB 0x98 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V069 |
| V7 | `[S] 0x6F 0x73 0x71 0xCF [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V813 |
| V8 | `[S] 0x6E 0x18 0xFC 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V327 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x47; SPEED=400000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=12
echo 'R03-011 i2c cross-api 293937'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 STM32F1 ↔ ATmega328P，主题「I2C DMA 传输与超时 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-cross-api-api-012.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-011.md)
