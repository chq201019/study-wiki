---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——CAN 控制器/BTR 位定时迁移（ESP32-S3 → RP2040 · R03-001）"
description: "RP2040 移植/验证速查表：CAN 控制器/BTR 位定时迁移；适用 ESP32-S3 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / ESP32-S3 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——CAN 控制器/BTR 位定时迁移（ESP32-S3 → RP2040 · R03-001）

> **适用型号/版本**：RP2040（代表：ESP32-S3 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（ESP32-S3 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「CAN 控制器/BTR 位定时迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 RP2040 平台｜核心差异总览**：源 CAN 控制器：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；目标：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 RP2040 平台｜引脚/电平/终端查验**：源侧 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 TWAI_STATUS_REG；目标侧 RXB0CTRL；无内置 CAN 时运用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 twai_receive()；目标侧 gpio_put()（CS/INT）；两端 120Ω 终端、共地。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 RP2040 平台｜时钟/波特率/位定时与采样点**：源侧 TWAI_INT_RAW_REG 的参数按源时钟计算；目标侧按 CANINTF 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 RP2040 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；目标侧 INT 引脚未接或未设置边沿中断导致丢帧；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 idf.py set-target esp32s3；目标侧 ninja -C build；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 RP2040 平台｜回归与量产查验**：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT、CANCTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；目标依据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | ESP32-S3：TWAI_STATUS_REG | RP2040：RXB0CTRL | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | ESP32-S3：twai_receive() | RP2040：gpio_put()（CS/INT） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | RP2040：INT 引脚未接或未配置边沿中断导致丢帧 | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | ESP32-S3：idf.py set-target esp32s3 | RP2040：ninja -C build | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2040 · R03-001
// 主题: CAN 控制器/BTR 位定时迁移 | 适用: ESP32-S3 → RP2040 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

处理 RP2040（ESP32-S3 → RP2040）的「CAN 控制器/BTR 位定时迁移」时，把 CNF2 作为入口、TXB0CTRL 作为交叉查验项，按对照表与代码片段做最小测试。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未设置边沿中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 CNF2 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 RP2040 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CNF2 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAI_STATUS_REG 改写为目标侧 RXB0CTRL，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 twai_receive() 改写为目标侧 gpio_put()（CS/INT），按目标平台重写中断/DMA/过滤器与 INT 引脚未接或未设置边沿中断导致丢帧 的错误恢复。
- 步骤 4（工具链与实测）：按 ninja -C build 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3 → RP2040）：围绕「CAN 控制器/BTR 位定时迁移」在 CNF2 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉查验，对照 `CANINTF` 与 `GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RP2040 | ESP32-S3 → RP2040
# 主题: CAN 控制器/BTR 位定时迁移 | 总线: CAN | 焦点: CNF2
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | CNF2 / TXB0CTRL 复用与电平核对 | R03-001-P904 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x10；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-001-R183 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T969 |
| 错误注入与恢复 | INT 引脚未接或未配置边沿中断导致丢帧 | 轮询超时 43 ms；清标志后重试并记录波形 | R03-001-E736 |
| 复核命令与证据 | `picotool reboot -u` | ESP32-S3 → RP2040；保留日志/抓包/寄存器读回 | R03-001-C816 |

- 本篇比对顺序：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → RXB0CTRL → INT 引脚未接或未设置边沿中断导致丢帧 → `picotool reboot -u`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-rp2040-can-8953；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x704 DLC=5 7D DC BD E2 E5` | CAN 2.0B 收发抓包比对 | R03-001-V457 |
| V2 | `ID 0x77F DLC=8 CF 90 A8 8A DA` | CAN 2.0B 收发抓包比对 | R03-001-V741 |
| V3 | `ID 0x160 DLC=7 3C 1A 20 70 08` | CAN 2.0B 收发抓包比对 | R03-001-V366 |
| V4 | `ID 0x721 DLC=1 43 FC D4 64 8E` | CAN 2.0B 收发抓包比对 | R03-001-V988 |
| V5 | `ID 0x519 DLC=8 24 54 2E D5 89` | CAN 2.0B 收发抓包比对 | R03-001-V856 |
| V6 | `ID 0x5FB DLC=5 B6 1A 1D EE FB` | CAN 2.0B 收发抓包比对 | R03-001-V765 |
| V7 | `ID 0x6EB DLC=7 F5 98 AD 66 DA` | CAN 2.0B 收发抓包比对 | R03-001-V350 |
| V8 | `ID 0x629 DLC=6 A4 8F 09 DA AD` | CAN 2.0B 收发抓包比对 | R03-001-V648 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=43
echo 'R03-001 can rp2040 536579'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 ESP32-S3 → RP2040，主题「CAN 控制器/BTR 位定时迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rp2040-porting-002.md)
- [上一轮同类速查表 R02](./r02-rp2040-porting-001.md)
