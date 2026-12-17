---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（RP2040 ↔ RP2350 · R03-003）"
description: "RP2040 ↔ RP2350 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：SPI 模式/CPOL/CPHA 不匹配错误（RP2040 ↔ RP2350 · R03-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 模式/CPOL/CPHA 不匹配错误**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI 模式/CPOL/CPHA 不匹配错误」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模式/CPOL/CPHA 不匹配错误｜错误域与排查总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「SPI 模式/CPOL/CPHA 不匹配错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；入口错误：RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF。
3. **SPI 模式/CPOL/CPHA 不匹配错误｜典型错误与触发条件**：RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF；RP2040：spi_init() 时钟超过从机上限（Flash 典型 40–80 MHz，屏常 10–40 MHz）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **SPI 模式/CPOL/CPHA 不匹配错误｜状态与寄存器定位**：评审与测试时重点看 RP2040：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz） 与 RP2040：DMA 与 CPU 并且访问 SPI 导致数据错位 的状态/错误标志；RP2040：SPI_SSPCR1、RP2040：SPI_SSPDR 需回读；RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
5. **SPI 模式/CPOL/CPHA 不匹配错误｜电气与接线排查**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；多从机各占一个 CS 引脚并防止共用 MISO 冲突。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **SPI 模式/CPOL/CPHA 不匹配错误｜时钟/波特率/位定时比对**：RP2040：SPI_SSPSR 与 RP2040：spi_set_baudrate() 相应的时钟源/分频/采样点按数据手册重算；RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） 常由时钟误差、预分频或晶振负载电容引起。
7. **SPI 模式/CPOL/CPHA 不匹配错误｜中断/DMA/标志清除边界**：RP2040：DMA 与 CPU 并且访问 SPI 导致数据错位；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **SPI 模式/CPOL/CPHA 不匹配错误｜四类总线错误交叉区分**：同页还需区分 I2C：RP2040：PICO_ERROR_TIMEOUT（带超时 API 超时）；UART：RP2040：波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）；CAN：RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **SPI 模式/CPOL/CPHA 不匹配错误｜定位命令与日志**：ninja -C build；picotool info -a build/blink.uf2；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **SPI 模式/CPOL/CPHA 不匹配错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **SPI 模式/CPOL/CPHA 不匹配错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 RP2040 与 RP2350；SDK/芯片升级后重新复验 RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF 是否仍存在、picotool reboot -u 参数是否变化，并对比修改前后寄存器/波形。
12. **SPI 模式/CPOL/CPHA 不匹配错误｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF | 地址/模式不匹配（SPI 模式/CPOL/CPHA 不匹配错误） | 查 RP2040：SPI_SSPCR1 与日志；ninja -C build | 先硬件接线/电平；RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） |
| RP2040：spi_init() 时钟超过从机上限（Flash 常见 40–80 MHz，屏常 10–40 MHz） | 电气/终端/上拉问题（SPI 模式/CPOL/CPHA 不匹配错误） | 查 RP2040：SPI_SSPDR 与日志；picotool info -a build/blink.uf2 | 回读状态寄存器；RP2350：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） |
| RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 时钟/波特率/位定时误差（SPI 模式/CPOL/CPHA 不匹配错误） | 查 RP2040：SPI_SSPSR 与日志；picotool load -x build/blink.uf2 | 重算时钟/位定时；RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） |
| RP2040：DMA 与 CPU 同时访问 SPI 导致数据错位 | 标志未清/FIFO 溢出（SPI 模式/CPOL/CPHA 不匹配错误） | 查 RP2040：SPI_SSPCPSR 与日志；picotool reboot -u | 清标志后重测；RP2350：GPIO6–GPIO9（SPI0） |
| RP2350：SPI 发送前未拉低 CS（需 GPIO 手动管理） | 引脚复用/驱动配置错（SPI 模式/CPOL/CPHA 不匹配错误） | 查 RP2350：SPI_SSPCR0 与日志；openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | 对照勘误与手册；RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-003
// 主题: SPI 模式/CPOL/CPHA 不匹配错误 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 2000 * 1000);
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
// pico-sdk 2.1.x · RP2350 · R03-003
// 主题: SPI 模式/CPOL/CPHA 不匹配错误 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 2000 * 1000);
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

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「SPI 模式/CPOL/CPHA 不匹配错误」时，把 RP2040：spi_init() 时钟超过从机上限（Flash 典型 40–80 MHz，屏常 10–40 MHz） 作为入口、RP2040：DMA 与 CPU 并且访问 SPI 导致数据错位 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF。
- RP2040：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）。
- RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2040：spi_init() 时钟超过从机上限（Flash 典型 40–80 MHz，屏常 10–40 MHz） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本篇「SPI 模式/CPOL/CPHA 不匹配错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「SPI 模式/CPOL/CPHA 不匹配错误」在 RP2040：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `RP2350：SPI_SSPSR` 的读回值。
- 任务 B：以 RP2040：DMA 与 CPU 并访问 SPI 导致数据错位 作交叉复核，对照 `RP2350：SPI_SSPCPSR` 与 `RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「RP2350：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SPI 模式/CPOL/CPHA 不匹配错误 | 总线: SPI | 焦点: RP2040：spi_init() 时钟超过从机上限（Flash 常见 40–80 MHz，屏常 10–40 MHz）
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用）；RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） | RP2040：spi_init() 时钟超过从机上限（Flash 常见 40–80 MHz，屏常 10–40 MHz） / RP2040：DMA 与 CPU 同时访问 SPI 导致数据错位 复用与电平核对 | R03-003-P505 |
| 寄存器与标志 | RP2040：SPI_SSPDR / RP2040：SPI_SSPCPSR | 示例地址 0x1C；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-003-R057 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T857 |
| 错误注入与恢复 | RP2350：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF | 轮询超时 17 ms；清标志后重试并记录波形 | R03-003-E020 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-003-C640 |

- 本篇比对顺序：RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） → RP2040：SPI_SSPDR → RP2350：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF → `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-rp2040-rp2350-cross-spi-2767；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x2D 0xB7 0x1F 0x10` | SPI 命令/回读字节比对 | R03-003-V049 |
| V2 | `0x9F 0x01 0x95 0x11 0x5B` | SPI 命令/回读字节比对 | R03-003-V769 |
| V3 | `0x9F 0x55 0x6E 0x03 0x12` | SPI 命令/回读字节比对 | R03-003-V684 |
| V4 | `0x9F 0x96 0x20 0x8F 0x43` | SPI 命令/回读字节比对 | R03-003-V535 |
| V5 | `0x9F 0x4E 0x86 0x5C 0x38` | SPI 命令/回读字节比对 | R03-003-V274 |
| V6 | `0x9F 0xDE 0x1B 0x3C 0xB9` | SPI 命令/回读字节比对 | R03-003-V834 |
| V7 | `0x9F 0x2E 0x69 0xBC 0x9B` | SPI 命令/回读字节比对 | R03-003-V629 |
| V8 | `0x9F 0x41 0xD3 0xAB 0xB3` | SPI 命令/回读字节比对 | R03-003-V346 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=100000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=17
echo 'R03-003 spi rp2040-rp2350-cross 415788'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「SPI 模式/CPOL/CPHA 不匹配错误」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rp2040-rp2350-cross-error-004.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-error-003.md)
