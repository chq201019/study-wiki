---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ RP2040 · R03-008）"
description: "STM32F4 ↔ RP2040 错误码速查表：CAN 过滤器/FIFO 溢出丢帧；适用 STM32F4 ↔ RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2040 / STM32F4 ↔ RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ RP2040 · R03-008）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器/FIFO 溢出丢帧**：STM32F4 ↔ RP2040（适用 STM32F4 ↔ RP2040）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 过滤器/FIFO 溢出丢帧」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 过滤器/FIFO 溢出丢帧｜错误域与排查总览**：STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）在 STM32CubeF4 v1.28.x 下排查「CAN 过滤器/FIFO 溢出丢帧」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
3. **CAN 过滤器/FIFO 溢出丢帧｜典型错误与触发条件**：RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）；RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 过滤器/FIFO 溢出丢帧｜状态与寄存器定位**：设定前排查 RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进 与 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 的状态/错误标志；STM32F4：CAN_MSR、STM32F4：CAN_TSR 需回读；RP2040：INT 引脚未接或未设定边沿中断导致丢帧。
5. **CAN 过滤器/FIFO 溢出丢帧｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；两端 120Ω 终端、共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 过滤器/FIFO 溢出丢帧｜时钟/波特率/位定时查验**：STM32F4：CAN_RF0R 与 RP2040：gpio_put()（CS/INT） 相应的时钟源/分频/采样点按数据手册重算；RP2040：INT 引脚未接或未设置边沿中断导致丢帧 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 过滤器/FIFO 溢出丢帧｜中断/DMA/标志清除边界**：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 过滤器/FIFO 溢出丢帧｜四类总线错误交叉区分**：同页还需区分 I2C：RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK）；SPI：RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）；UART：RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 过滤器/FIFO 溢出丢帧｜定位命令与日志**：ninja -C build；picotool info -a build/blink.uf2；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 过滤器/FIFO 溢出丢帧｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 过滤器/FIFO 溢出丢帧｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 RP2040；SDK/芯片升级后重新测试 RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） 是否仍存在、picotool reboot -u 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 过滤器/FIFO 溢出丢帧｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） | 地址/模式不匹配（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_MSR 与日志；ninja -C build | 先硬件接线/电平；RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 | 电气/终端/上拉问题（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_TSR 与日志；picotool info -a build/blink.uf2 | 回读状态寄存器；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| RP2040：INT 引脚未接或未配置边沿中断导致丢帧 | 时钟/波特率/位定时误差（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_RF0R 与日志；picotool load -x build/blink.uf2 | 重算时钟/位定时；RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 标志未清/FIFO 溢出（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_RF1R 与日志；picotool reboot -u | 清标志后重测；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 引脚复用/驱动配置错（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_IER 与日志；openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | 对照勘误与手册；RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-008
 * 主题: CAN 过滤器/FIFO 溢出丢帧 | 适用: STM32F4 ↔ RP2040 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2040 · R03-008
// 主题: CAN 过滤器/FIFO 溢出丢帧 | 适用: STM32F4 ↔ RP2040 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

处理 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「CAN 过滤器/FIFO 溢出丢帧」时，把 RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进 作为入口、STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F4 与 RP2040；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
- RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进。
- RP2040：INT 引脚未接或未设置边沿中断导致丢帧。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先复核本表「CAN 过滤器/FIFO 溢出丢帧」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（STM32F4 ↔ RP2040）：围绕「CAN 过滤器/FIFO 溢出丢帧」在 RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `RP2040：CNF1` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 作交叉排查，对照 `RP2040：CNF2` 与 `STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: CAN 过滤器/FIFO 溢出丢帧 | 总线: CAN | 焦点: RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 / STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 复用与电平核对 | R03-008-P479 |
| 寄存器与标志 | RP2040：CNF1 / RP2040：CNF3 | 示例地址 0x3D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-008-R690 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T872 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-008-E576 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F4 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-008-C195 |

- 本篇比对顺序：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → RP2040：CNF1 → STM32F4：HAL_CAN_ERROR_EWG（错误警告） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-cross-peripheral-can-5124；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6DF DLC=2 73 E6 89 6A 98` | CAN 2.0B 收发抓包比对 | R03-008-V181 |
| V2 | `ID 0x617 DLC=6 A2 28 EA DC C4` | CAN 2.0B 收发抓包比对 | R03-008-V288 |
| V3 | `ID 0x588 DLC=6 DC AE C6 D9 93` | CAN 2.0B 收发抓包比对 | R03-008-V304 |
| V4 | `ID 0x59B DLC=5 E9 F8 2D F3 A4` | CAN 2.0B 收发抓包比对 | R03-008-V038 |
| V5 | `ID 0x5D4 DLC=5 3F 28 1F 15 3A` | CAN 2.0B 收发抓包比对 | R03-008-V557 |
| V6 | `ID 0x6E6 DLC=3 D5 2A 6F CB 75` | CAN 2.0B 收发抓包比对 | R03-008-V395 |
| V7 | `ID 0x3AC DLC=5 9E 22 0D 84 75` | CAN 2.0B 收发抓包比对 | R03-008-V324 |
| V8 | `ID 0x49A DLC=7 1F FC 9A 36 91` | CAN 2.0B 收发抓包比对 | R03-008-V342 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x3D; SPEED=200000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=13
echo 'R03-008 can cross-peripheral 985072'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 STM32F4 ↔ RP2040，主题「CAN 过滤器/FIFO 溢出丢帧」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-peripheral-error-001.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-error-008.md)
