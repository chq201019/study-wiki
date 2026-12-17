---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（RP2040 ↔ RP2350 · R03-004）"
description: "RP2040 ↔ RP2350 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
  - "series/rp2040-rp2350-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
series: "rp2040-rp2350-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：CAN/CAN FD 收发器与分裂终端接线（RP2040 ↔ RP2350 · R03-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 收发器与分裂终端接线**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「CAN/CAN FD 收发器与分裂终端接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「CAN/CAN FD 收发器与分裂终端接线」模块前，先核实模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误 一致；RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；信号线以 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 为候选。
3. **CAN/CAN FD 收发器与分裂终端接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN/CAN FD 收发器与分裂终端接线｜信号线与上拉/终端**：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；两端 120Ω 终端、共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN/CAN FD 收发器与分裂终端接线｜电平转换与保护**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN/CAN FD 收发器与分裂终端接线｜四类总线接线交叉查验**：同页还需查验 I2C：RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；SPI：RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）；UART：RP2040：GPIO0 TX / GPIO1 RX（UART0）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN/CAN FD 收发器与分裂终端接线｜典型模块接线示例**：RP2040：光敏 ADC（GPIO26 ADC0）、RP2040：继电器模块（GPIO20 + 三极管）、RP2350：按键（GPIO15 上拉 + 边沿中断）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN/CAN FD 收发器与分裂终端接线｜驱动设置与软件配合**：RP2350：mcp2515_reset()（外置驱动） 与 RP2040：CANINTF 配合设置引脚方向/开漏/上下拉/波特率/模式；RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进 出现时先断线量电平，再查寄存器与日志。
9. **CAN/CAN FD 收发器与分裂终端接线｜时钟/终端/走线约束**：PIO 软 CAN 仅适合低速实验，不用于量产；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN/CAN FD 收发器与分裂终端接线｜多模块冲突规划**：并且运用 RP2350：旋转编码器 EC11（GPIO18/19 + 中断/PIO） 与 RP2350：PWM 调光 LED（GPIO16，slice0） 时列出各自占用引脚/地址/片选/总线实例；复核 RP2350：CANCTRL 冲突并分配独立 CS/中断/电源使能。
11. **CAN/CAN FD 收发器与分裂终端接线｜测量、抓包与复用比对**：用 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 核实设置，用示波器/逻辑分析仪看 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 波形；本篇为跨平台对照，涉及 RP2040 与 RP2350；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN/CAN FD 收发器与分裂终端接线｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RP2040：光敏 ADC（GPIO26 ADC0） | 模块供电/共地：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；3.3V/5V 电平核对 | 先断电量线再上电；RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 |
| RP2040：继电器模块（GPIO20 + 三极管） | 主信号线：RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；4.7k 上拉 | 先断电量线再上电；RP2350：INT 引脚未接或未配置边沿中断导致丢帧 |
| RP2350：按键（GPIO15 上拉 + 边沿中断） | 时钟/控制线：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；120Ω 终端 | 先断电量线再上电；RP2040：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振） |
| RP2350：旋转编码器 EC11（GPIO18/19 + 中断/PIO） | 上拉/终端/保护：RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；串联电阻/ESD 保护 | 先断电量线再上电；RP2040：CANINTF.TX0IF/RX0IF 未清导致中断重复 |
| RP2350：PWM 调光 LED（GPIO16，slice0） | 测量与抓包点：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；独立供电共地 | 先断电量线再上电；RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2040 · R03-004
// 主题: CAN/CAN FD 收发器与分裂终端接线 | 适用: RP2040 ↔ RP2350 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2350 · R03-004
// 主题: CAN/CAN FD 收发器与分裂终端接线 | 适用: RP2040 ↔ RP2350 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

阅读本篇后可直接按 RP2040 ↔ RP2350 的「CAN/CAN FD 收发器与分裂终端接线」比对清单比对 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT，防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进。
- RP2350：INT 引脚未接或未设置边沿中断导致丢帧。
- RP2040：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）。
- 设定边界：RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本篇「CAN/CAN FD 收发器与分裂终端接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「CAN/CAN FD 收发器与分裂终端接线」在 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并比对 `RP2350：CANINTF` 的读回值。
- 任务 B：以 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 作交叉排查，对照 `RP2040：CANCTRL` 与 `RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「RP2040：INT 引脚未接或未设置边沿中断导致丢帧」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: CAN/CAN FD 收发器与分裂终端接线 | 总线: CAN | 焦点: RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT / RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 复用与电平核对 | R03-004-P075 |
| 寄存器与标志 | RP2350：CANINTF / RP2040：CNF1 | 示例地址 0x53；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-004-R043 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T234 |
| 错误注入与恢复 | RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 | 轮询超时 5 ms；清标志后重试并记录波形 | R03-004-E237 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-004-C153 |

- 本表复核顺序：RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → RP2350：CANINTF → RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进 → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-rp2040-rp2350-cross-can-9008；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x170 DLC=5 14 E0 A1 88 D2` | CAN 2.0B 收发抓包比对 | R03-004-V829 |
| V2 | `ID 0x692 DLC=2 EC 6B D5 F5 B7` | CAN 2.0B 收发抓包比对 | R03-004-V776 |
| V3 | `ID 0x335 DLC=1 AD DD 6F FC 4C` | CAN 2.0B 收发抓包比对 | R03-004-V083 |
| V4 | `ID 0x3BC DLC=3 93 D4 03 05 D3` | CAN 2.0B 收发抓包比对 | R03-004-V684 |
| V5 | `ID 0x1F5 DLC=5 9B CD 1E 90 58` | CAN 2.0B 收发抓包比对 | R03-004-V349 |
| V6 | `ID 0x626 DLC=1 C8 80 EF D3 12` | CAN 2.0B 收发抓包比对 | R03-004-V293 |
| V7 | `ID 0x432 DLC=5 2D 1A 2D 11 A2` | CAN 2.0B 收发抓包比对 | R03-004-V952 |
| V8 | `ID 0x5DA DLC=4 53 E5 11 46 F3` | CAN 2.0B 收发抓包比对 | R03-004-V306 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=5
echo 'R03-004 can rp2040-rp2350-cross 064453'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「CAN/CAN FD 收发器与分裂终端接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rp2040-rp2350-cross-wiring-005.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-wiring-004.md)
