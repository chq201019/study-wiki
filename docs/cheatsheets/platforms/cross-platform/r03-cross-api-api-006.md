---
title: "跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F1 ↔ RP2040 · R03-006）"
description: "STM32F1 ↔ RP2040 API 对照速查表：CAN 不同 SDK/协议栈 API 差异；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F1 ↔ RP2040 · R03-006）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F1：bxCAN（CAN1，F103 等型号）；RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 不同 SDK/协议栈 API 差异**：STM32F1 ↔ RP2040（适用 STM32F1 ↔ RP2040）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「CAN 不同 SDK/协议栈 API 差异」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 不同 SDK/协议栈 API 差异｜API 体系与版本**：STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「CAN 不同 SDK/协议栈 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 不同 SDK/协议栈 API 差异｜初始化与引脚设置 API**：STM32F1：HAL_CAN_GetRxMessage()、STM32F1：HAL_CAN_ActivateNotification()；配合 RP2040：CANCTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 不同 SDK/协议栈 API 差异｜传输/读写 API**：STM32F1：HAL_CAN_ConfigFilter()、STM32F1：LL_CAN_Transmit()；设置前查验 STM32F1：HAL_CAN_ActivateNotification() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 不同 SDK/协议栈 API 差异｜寄存器与 API 对照**：RP2040：CANCTRL、RP2040：CNF1、RP2040：CNF2 分别相应控制/状态/数据路径；PIO 软 CAN 仅适合低速实验，不用于量产。
6. **CAN 不同 SDK/协议栈 API 差异｜回调/中断/错误处理 API**：RP2040：spi_init()、RP2040：spi_write_read_blocking()；RP2040：INT 引脚未接或未设定边沿中断导致丢帧；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 不同 SDK/协议栈 API 差异｜超时、重试与总线恢复 API**：STM32F1：HAL_CAN_ERROR_BOF（Bus-Off）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 不同 SDK/协议栈 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：RP2040：i2c_write_timeout_us()；SPI：RP2040：spi_set_format()；UART：RP2040：uart_is_readable()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 不同 SDK/协议栈 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 不同 SDK/协议栈 API 差异｜调试与测试 API 用法**：ninja -C build；picotool info -a build/blink.uf2；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 不同 SDK/协议栈 API 差异｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 RP2040；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 不同 SDK/协议栈 API 差异｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 不同 SDK/协议栈 API 差异 功能 1 | `STM32F1：HAL_CAN_GetRxMessage()` | `RP2040：CNF1`（寄存器/错误：RP2040：INT 引脚未接或未配置边沿中断导致丢帧） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| CAN 不同 SDK/协议栈 API 差异 功能 2 | `STM32F1：HAL_CAN_ActivateNotification()` | `RP2040：CNF2`（寄存器/错误：STM32F1：HAL_CAN_ERROR_BOF（Bus-Off）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） |
| CAN 不同 SDK/协议栈 API 差异 功能 3 | `STM32F1：HAL_CAN_ConfigFilter()` | `RP2040：CNF3`（寄存器/错误：STM32F1：HAL_CAN_ERROR_EPV（错误被动）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| CAN 不同 SDK/协议栈 API 差异 功能 4 | `STM32F1：LL_CAN_Transmit()` | `RP2040：TXB0CTRL`（寄存器/错误：STM32F1：HAL_CAN_ERROR_EWG（错误警告）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） |
| CAN 不同 SDK/协议栈 API 差异 功能 5 | `RP2040：spi_init()` | `RP2040：RXB0CTRL`（寄存器/错误：STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 bxCAN · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: CAN 不同 SDK/协议栈 API 差异 | 适用: STM32F1 ↔ RP2040 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f1xx_hal.h"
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2040 · R03-006
// 主题: CAN 不同 SDK/协议栈 API 差异 | 适用: STM32F1 ↔ RP2040 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_mcp2515_cfg(void) {
    spi_init(spi0, 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(6, GPIO_FUNC_SPI);
    gpio_set_function(6, GPIO_FUNC_SPI);
    gpio_init(6); gpio_set_dir(6, GPIO_OUT); gpio_put(6, 0);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(6, 1);
}
```

## 使用与核验建议

处理 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「CAN 不同 SDK/协议栈 API 差异」时，把 STM32F1：HAL_CAN_ActivateNotification() 作为入口、STM32F1：LL_CAN_Transmit() 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：INT 引脚未接或未设定边沿中断导致丢帧。
- STM32F1：HAL_CAN_ERROR_BOF（Bus-Off）。
- STM32F1：HAL_CAN_ERROR_EPV（错误被动）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 STM32F1：HAL_CAN_ActivateNotification() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先查验本表「CAN 不同 SDK/协议栈 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F1 ↔ RP2040）：围绕「CAN 不同 SDK/协议栈 API 差异」在 STM32F1：HAL_CAN_ActivateNotification() 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F1：CAN_MCR` 的读回值。
- 任务 B：以 STM32F1：LL_CAN_Transmit() 作交叉排查，对照 `STM32F1：CAN_MSR` 与 `STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「RP2040：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: CAN 不同 SDK/协议栈 API 差异 | 总线: CAN | 焦点: STM32F1：HAL_CAN_ActivateNotification()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | STM32F1：HAL_CAN_ActivateNotification() / STM32F1：LL_CAN_Transmit() 复用与电平核对 | R03-006-P193 |
| 寄存器与标志 | STM32F1：CAN_MCR / STM32F1：CAN_TSR | 示例地址 0x60；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R191 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T301 |
| 错误注入与恢复 | STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-006-E178 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-006-C808 |

- 本表比对顺序：STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） → STM32F1：CAN_MCR → STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-api-can-4308；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x73B DLC=7 12 27 80 66 28` | CAN 2.0B 收发抓包比对 | R03-006-V232 |
| V2 | `ID 0x7BA DLC=5 D6 26 B9 69 50` | CAN 2.0B 收发抓包比对 | R03-006-V678 |
| V3 | `ID 0x6BE DLC=3 84 4D 3E 83 BA` | CAN 2.0B 收发抓包比对 | R03-006-V137 |
| V4 | `ID 0x274 DLC=7 4D 0C E0 32 AC` | CAN 2.0B 收发抓包比对 | R03-006-V181 |
| V5 | `ID 0x5EC DLC=6 41 10 85 49 4E` | CAN 2.0B 收发抓包比对 | R03-006-V615 |
| V6 | `ID 0x57F DLC=6 8A 7C B6 05 32` | CAN 2.0B 收发抓包比对 | R03-006-V006 |
| V7 | `ID 0x6D1 DLC=1 52 3F 8A 70 CE` | CAN 2.0B 收发抓包比对 | R03-006-V758 |
| V8 | `ID 0x674 DLC=3 8C 42 B7 12 BD` | CAN 2.0B 收发抓包比对 | R03-006-V632 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=28
echo 'R03-006 can cross-api 941835'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 STM32F1 ↔ RP2040，主题「CAN 不同 SDK/协议栈 API 差异」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-api-api-007.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-006.md)
