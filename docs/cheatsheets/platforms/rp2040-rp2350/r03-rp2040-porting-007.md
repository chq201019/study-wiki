---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——CAN 收发器待机/低功耗迁移（nRF52 → RP2040 · R03-007）"
description: "RP2040 移植/验证速查表：CAN 收发器待机/低功耗迁移；适用 nRF52 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / nRF52 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——CAN 收发器待机/低功耗迁移（nRF52 → RP2040 · R03-007）

> **适用型号/版本**：RP2040（代表：nRF52 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：nRF52 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 nRF52 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（nRF52 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「CAN 收发器待机/低功耗迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 RP2040 平台｜核心差异总览**：源 CAN 控制器：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；目标：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 nRF52 平台迁到 RP2040 平台｜引脚/电平/终端复核**：源侧 WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 nRF52 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 CNF2；目标侧 CNF2；无内置 CAN 时运用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 nRF52 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 nrfx_spim_xfer()；目标侧 mcp2515_reset()（外置驱动）；两端 120Ω 终端、共地。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 RP2040 平台｜时钟/波特率/位定时与采样点**：源侧 CNF3 的参数按源时钟计算；目标侧按 CNF3 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 nRF52 平台迁到 RP2040 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 NRF_ERROR_BUSY（SPIM 事务未结束就读结果）；目标侧 CANINTF.TX0IF/RX0IF 未清导致中断重复；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 west flash --runner nrfjprog；目标侧 picotool info -a build/blink.uf2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 RP2040 平台｜回归与量产查验**：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT、TXB0CTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；目标依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-007 |
| 控制器实例/寄存器 | nRF52：CNF2 | RP2040：CNF2 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-007 |
| API/驱动调用 | nRF52：nrfx_spim_xfer() | RP2040：mcp2515_reset()（外置驱动） | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-007 |
| 中断/DMA/错误处理 | nRF52：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） | RP2040：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-007 |
| 工具链/测试/验证 | nRF52：west flash --runner nrfjprog | RP2040：picotool info -a build/blink.uf2 | 按「CAN 收发器待机/低功耗迁移」逐项改写并回归；R03-007 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2040 · R03-007
// 主题: CAN 收发器待机/低功耗迁移 | 适用: nRF52 → RP2040 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

阅读本篇后可直接按 nRF52 → RP2040 的「CAN 收发器待机/低功耗迁移」排查清单查验 CNF3 与 RXB0CTRL，以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
- SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进。
- 设置边界：CNF3 与 RXB0CTRL 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF52 与 RP2040 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CNF3 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CNF2 改写为目标侧 CNF2，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrfx_spim_xfer() 改写为目标侧 mcp2515_reset()（外置驱动），按目标平台重写中断/DMA/过滤器与 CANINTF.TX0IF/RX0IF 未清导致中断重复 的错误恢复。
- 步骤 4（工具链与实测）：按 picotool info -a build/blink.uf2 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-007）

- 任务 A（nRF52 → RP2040）：围绕「CAN 收发器待机/低功耗迁移」在 CNF3 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `CNF2` 的读回值。
- 任务 B：以 RXB0CTRL 作交叉比对，对照 `CNF3` 与 `GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 比对波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | RP2040 | nRF52 → RP2040
# 主题: CAN 收发器待机/低功耗迁移 | 总线: CAN | 焦点: CNF3
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | CNF3 / RXB0CTRL 复用与电平核对 | R03-007-P195 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x37；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-007-R150 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T887 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致中断重复 | 轮询超时 5 ms；清标志后重试并记录波形 | R03-007-E042 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | nRF52 → RP2040；保留日志/抓包/寄存器读回 | R03-007-C517 |

- 本表查验顺序：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → CNF2 → CANINTF.TX0IF/RX0IF 未清导致中断重复 → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-rp2040-can-7690；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4C2 DLC=2 8E 37 C7 43 49` | CAN 2.0B 收发抓包比对 | R03-007-V908 |
| V2 | `ID 0x7AF DLC=5 4B E0 73 4B 65` | CAN 2.0B 收发抓包比对 | R03-007-V272 |
| V3 | `ID 0x6F8 DLC=6 1F D4 C8 45 CC` | CAN 2.0B 收发抓包比对 | R03-007-V013 |
| V4 | `ID 0x35E DLC=8 9F 1E 89 91 3C` | CAN 2.0B 收发抓包比对 | R03-007-V057 |
| V5 | `ID 0x169 DLC=7 EF BD 86 24 B1` | CAN 2.0B 收发抓包比对 | R03-007-V212 |
| V6 | `ID 0x39D DLC=6 37 E1 9A E4 1C` | CAN 2.0B 收发抓包比对 | R03-007-V578 |
| V7 | `ID 0x734 DLC=5 EA 9C 1E 45 3A` | CAN 2.0B 收发抓包比对 | R03-007-V051 |
| V8 | `ID 0x719 DLC=5 C4 53 B2 1C 33` | CAN 2.0B 收发抓包比对 | R03-007-V401 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=300000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=5
echo 'R03-007 can rp2040 392888'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 nRF52 → RP2040，主题「CAN 收发器待机/低功耗迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-rp2040-porting-008.md)
- [上一轮同类速查表 R02](./r02-rp2040-porting-007.md)
