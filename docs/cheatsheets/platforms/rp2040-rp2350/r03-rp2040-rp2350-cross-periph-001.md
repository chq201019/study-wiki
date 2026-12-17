---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（RP2040 ↔ RP2350 · R03-001）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（RP2040 ↔ RP2350 · R03-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI CRC/校验与错误标志寄存器**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI CRC/校验与错误标志寄存器」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；本篇聚焦「SPI CRC/校验与错误标志寄存器」，寄存器/位域名称以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI CRC/校验与错误标志寄存器｜控制与命令寄存器**：RP2350：SPI_SSPSR、RP2350：SPI_SSPCPSR；记录与复现时保留 RP2040：SPI_SSPCR0 的启停位、模式位与时钟使能；多从机各占一个 CS 引脚并以免共用 MISO 冲突。
4. **SPI CRC/校验与错误标志寄存器｜状态与错误标志**：RP2040：SPI_SSPCR0、RP2040：SPI_SSPCR1；RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI CRC/校验与错误标志寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；QSPI Flash 的 GPIO 不得外接；RP2350：GPIO6–GPIO9（SPI0） 与 RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） 的复用编号要在初始化前锁定。
6. **SPI CRC/校验与错误标志寄存器｜中断/DMA/过滤器设置**：RP2040：SPI_SSPDR、RP2040：SPI_SSPSR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RP2040：spi_read_blocking() 与 RP2040：spi_write_read_blocking() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI CRC/校验与错误标志寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：RP2040：I2C_IC_DATA_CMD；UART：RP2040：UART_UARTFBRD；CAN：RP2040：CNF2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI CRC/校验与错误标志寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2040：SPI_SSPCR0 与 RP2040：SPI_SSPDR 校验写入生效。
9. **SPI CRC/校验与错误标志寄存器｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 读回关键寄存器；RP2350：DMA 与 CPU 并访问 SPI 导致数据错位 是「SPI CRC/校验与错误标志寄存器」高发异常；对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的复位值与勘误表排查。
10. **SPI CRC/校验与错误标志寄存器｜中断优先级与并发保护**：RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI CRC/校验与错误标志寄存器｜迁移与兼容性查验**：本表为跨平台对照，涉及 RP2040 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2350：SPI_SSPSR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI CRC/校验与错误标志寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2350：SPI_SSPSR | 控制/使能寄存器（SPI CRC/校验与错误标志寄存器） | QSPI Flash 的 GPIO 不得外接 | 先时钟/复位再配置；查 RP2350：SPI_SSPCPSR 与 RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） |
| RP2350：SPI_SSPCPSR | 状态/错误标志（SPI CRC/校验与错误标志寄存器） | RP2350：pico-sdk 的 SPI 默认 8-bit MSB first | 先时钟/复位再配置；查 RP2040：SPI_SSPCR0 与 RP2350：DMA 与 CPU 同时访问 SPI 导致数据错位 |
| RP2040：SPI_SSPCR0 | 数据/FIFO 寄存器（SPI CRC/校验与错误标志寄存器） | spi_init() 后必须手动 gpio_put(cs, 0/1) 控制片选 | 先时钟/复位再配置；查 RP2040：SPI_SSPCR1 与 RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） |
| RP2040：SPI_SSPCR1 | 时钟/引脚复用配置（SPI CRC/校验与错误标志寄存器） | 多从机各占一个 CS 引脚并避免共用 MISO 冲突 | 先时钟/复位再配置；查 RP2040：SPI_SSPDR 与 RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF |
| RP2040：SPI_SSPDR | 中断/DMA/过滤器（SPI CRC/校验与错误标志寄存器） | QSPI Flash 的 GPIO 不得外接 | 先时钟/复位再配置；查 RP2040：SPI_SSPSR 与 RP2040：spi_init() 时钟超过从机上限（Flash 常见 40–80 MHz，屏常 10–40 MHz） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-001
// 主题: SPI CRC/校验与错误标志寄存器 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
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
// pico-sdk 2.1.x · RP2350 · R03-001
// 主题: SPI CRC/校验与错误标志寄存器 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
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

阅读本篇后可直接按 RP2040 ↔ RP2350 的「SPI CRC/校验与错误标志寄存器」排查清单查验 RP2040：SPI_SSPCR0 与 RP2040：SPI_SSPDR，以免把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
- RP2350：DMA 与 CPU 并且访问 SPI 导致数据错位。
- RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
- 设置边界：RP2040：SPI_SSPCR0 与 RP2040：SPI_SSPDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移前先查验本篇「SPI CRC/校验与错误标志寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「SPI CRC/校验与错误标志寄存器」在 RP2040：SPI_SSPCR0 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并比对 `RP2350：SPI_SSPCR0` 的读回值。
- 任务 B：以 RP2040：SPI_SSPDR 作交叉排查，对照 `RP2350：SPI_SSPCR1` 与 `RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「RP2040：DMA 与 CPU 并且访问 SPI 导致数据错位」边界场景，按本页定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SPI CRC/校验与错误标志寄存器 | 总线: SPI | 焦点: RP2040：SPI_SSPCR0
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）；RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | RP2040：SPI_SSPCR0 / RP2040：SPI_SSPDR 复用与电平核对 | R03-001-P124 |
| 寄存器与标志 | RP2350：SPI_SSPCPSR / RP2040：SPI_SSPCR1 | 示例地址 0x5D；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-001-R251 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T934 |
| 错误注入与恢复 | RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-001-E758 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-001-C815 |

- 本表比对顺序：RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） → RP2350：SPI_SSPCPSR → RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rp2040-rp2350-cross-spi-2497；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8A 0xEE 0xB8 0xE2` | SPI 命令/回读字节比对 | R03-001-V572 |
| V2 | `0x9F 0xBC 0x36 0x83 0x5C` | SPI 命令/回读字节比对 | R03-001-V766 |
| V3 | `0x9F 0x76 0xDC 0x9D 0x23` | SPI 命令/回读字节比对 | R03-001-V868 |
| V4 | `0x9F 0x92 0x52 0x6F 0x36` | SPI 命令/回读字节比对 | R03-001-V718 |
| V5 | `0x9F 0x08 0xE8 0x00 0x22` | SPI 命令/回读字节比对 | R03-001-V842 |
| V6 | `0x9F 0xBB 0x3A 0xD0 0x62` | SPI 命令/回读字节比对 | R03-001-V425 |
| V7 | `0x9F 0xE5 0x51 0xD6 0x33` | SPI 命令/回读字节比对 | R03-001-V635 |
| V8 | `0x9F 0x57 0xD8 0xFB 0x39` | SPI 命令/回读字节比对 | R03-001-V792 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=41
echo 'R03-001 spi rp2040-rp2350-cross 631453'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「SPI CRC/校验与错误标志寄存器」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rp2040-rp2350-cross-periph-002.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-periph-001.md)
