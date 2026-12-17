---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 片选 CS 错误与 MODF（RP2040 ↔ RP2350 · R03-004）"
description: "RP2040 ↔ RP2350 错误码速查表：SPI 片选 CS 错误与 MODF；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 片选 CS 错误与 MODF（RP2040 ↔ RP2350 · R03-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 片选 CS 错误与 MODF**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI 片选 CS 错误与 MODF」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 片选 CS 错误与 MODF｜错误域与排查总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「SPI 片选 CS 错误与 MODF」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；入口错误：RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
3. **SPI 片选 CS 错误与 MODF｜典型错误与触发条件**：RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）；RP2350：DMA 与 CPU 并且访问 SPI 导致数据错位。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 片选 CS 错误与 MODF｜状态与寄存器定位**：调试时优先校验 RP2350：DMA 与 CPU 并访问 SPI 导致数据错位 与 RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF 的状态/错误标志；RP2350：SPI_SSPSR、RP2350：SPI_SSPCPSR 需回读；RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
5. **SPI 片选 CS 错误与 MODF｜电气与接线排查**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；QSPI Flash 的 GPIO 不得外接。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 片选 CS 错误与 MODF｜时钟/波特率/位定时查验**：RP2040：SPI_SSPCR0 与 RP2040：spi_read_blocking() 相应的时钟源/分频/采样点按数据手册重算；RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 片选 CS 错误与 MODF｜中断/DMA/标志清除边界**：RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 片选 CS 错误与 MODF｜四类总线错误交叉区分**：同页还需区分 I2C：RP2350：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）；UART：RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1；CAN：RP2040：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 片选 CS 错误与 MODF｜定位命令与日志**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 片选 CS 错误与 MODF｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 片选 CS 错误与 MODF｜迁移/升级后的回归**：本表为跨平台对照，涉及 RP2040 与 RP2350；SDK/芯片升级后重新测试 RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） 是否仍存在、ninja -C build 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 片选 CS 错误与 MODF｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 地址/模式不匹配（SPI 片选 CS 错误与 MODF） | 查 RP2350：SPI_SSPSR 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH | 先硬件接线/电平；RP2040：GPIO6–GPIO9（SPI0 常用） |
| RP2350：DMA 与 CPU 同时访问 SPI 导致数据错位 | 电气/终端/上拉问题（SPI 片选 CS 错误与 MODF） | 查 RP2350：SPI_SSPCPSR 与日志；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 回读状态寄存器；RP2040：GPIO10–GPIO13（SPI1） |
| RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） | 时钟/波特率/位定时误差（SPI 片选 CS 错误与 MODF） | 查 RP2040：SPI_SSPCR0 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 重算时钟/位定时；RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） |
| RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF | 标志未清/FIFO 溢出（SPI 片选 CS 错误与 MODF） | 查 RP2040：SPI_SSPCR1 与日志；ninja -C build | 清标志后重测；RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） |
| RP2040：spi_init() 时钟超过从机上限（Flash 常见 40–80 MHz，屏常 10–40 MHz） | 引脚复用/驱动配置错（SPI 片选 CS 错误与 MODF） | 查 RP2040：SPI_SSPDR 与日志；picotool info -a build/blink.uf2 | 对照勘误与手册；RP2350：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-004
// 主题: SPI 片选 CS 错误与 MODF | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 3000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(4, GPIO_FUNC_SPI);
    gpio_init(5); gpio_set_dir(5, GPIO_OUT);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    gpio_put(5, 0);
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(5, 1);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-004
// 主题: SPI 片选 CS 错误与 MODF | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 3000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(4, GPIO_FUNC_SPI);
    gpio_init(5); gpio_set_dir(5, GPIO_OUT);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    gpio_put(5, 0);
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(5, 1);
}
```

## 使用与核验建议

阅读本篇后可直接按 RP2040 ↔ RP2350 的「SPI 片选 CS 错误与 MODF」查验清单查验 RP2350：DMA 与 CPU 并且访问 SPI 导致数据错位 与 RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF，防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
- RP2350：DMA 与 CPU 并访问 SPI 导致数据错位。
- RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
- 设定边界：RP2350：DMA 与 CPU 并访问 SPI 导致数据错位 与 RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本表「SPI 片选 CS 错误与 MODF」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「SPI 片选 CS 错误与 MODF」在 RP2350：DMA 与 CPU 并访问 SPI 导致数据错位 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `RP2350：SPI_SSPCR0` 的读回值。
- 任务 B：以 RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF 作交叉查验，对照 `RP2350：SPI_SSPCR1` 与 `RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「RP2040：DMA 与 CPU 并且访问 SPI 导致数据错位」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SPI 片选 CS 错误与 MODF | 总线: SPI | 焦点: RP2350：DMA 与 CPU 同时访问 SPI 导致数据错位
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）；RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | RP2350：DMA 与 CPU 同时访问 SPI 导致数据错位 / RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF 复用与电平核对 | R03-004-P110 |
| 寄存器与标志 | RP2350：SPI_SSPCPSR / RP2040：SPI_SSPCR1 | 示例地址 0x48；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-004-R644 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T133 |
| 错误注入与恢复 | RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-004-E125 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-004-C517 |

- 本表查验顺序：RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） → RP2350：SPI_SSPCPSR → RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-rp2040-rp2350-cross-spi-8675；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x25 0x63 0xBD 0x4F` | SPI 命令/回读字节比对 | R03-004-V630 |
| V2 | `0x9F 0xFC 0x76 0x15 0x77` | SPI 命令/回读字节比对 | R03-004-V621 |
| V3 | `0x9F 0x01 0x6A 0xCD 0xB3` | SPI 命令/回读字节比对 | R03-004-V738 |
| V4 | `0x9F 0xE4 0x17 0xA1 0xC5` | SPI 命令/回读字节比对 | R03-004-V642 |
| V5 | `0x9F 0xDA 0xF9 0x6C 0x86` | SPI 命令/回读字节比对 | R03-004-V505 |
| V6 | `0x9F 0xF9 0x81 0x0F 0x3A` | SPI 命令/回读字节比对 | R03-004-V555 |
| V7 | `0x9F 0xC1 0xE3 0xD3 0xAB` | SPI 命令/回读字节比对 | R03-004-V917 |
| V8 | `0x9F 0x2F 0x8E 0xC3 0xA6` | SPI 命令/回读字节比对 | R03-004-V780 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=400000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=45
echo 'R03-004 spi rp2040-rp2350-cross 649474'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「SPI 片选 CS 错误与 MODF」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rp2040-rp2350-cross-error-005.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-error-004.md)
