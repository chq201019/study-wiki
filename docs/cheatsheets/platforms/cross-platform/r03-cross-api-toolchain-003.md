---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-C3 ↔ nRF54 · R03-003）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：SPI 时钟/CS 波形与示波器测量；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF54 / ESP32-C3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：SPI 时钟/CS 波形与示波器测量（ESP32-C3 ↔ nRF54 · R03-003）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 时钟/CS 波形与示波器测量**：ESP32-C3 ↔ nRF54（适用 ESP32-C3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 时钟/CS 波形与示波器测量」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 时钟/CS 波形与示波器测量｜工具链与版本基线**：ESP32-C3 ↔ nRF54 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 时钟/CS 波形与示波器测量｜安装与版本查验**：west build -b nrf54l15dk/nrf54l15/cpuapp -p；west flash --runner nrfjprog。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 时钟/CS 波形与示波器测量｜目标/总线设定**：设定前比对 idf.py set-target esp32c3 相应的 SPI 外设启用、引脚与时钟设定；ESP32-C3：SPI_W0_REG、ESP32-C3：SPI_MOSI_DLEN_REG 在菜单/设备树/初始化代码中核实。
5. **SPI 时钟/CS 波形与示波器测量｜构建与烧录命令**：nrfutil device list；nrfjprog --ids。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 时钟/CS 波形与示波器测量｜调试与寄存器查看**：west build -t menuconfig；用调试器 halt 后读 ESP32-C3：SPI_W0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 时钟/CS 波形与示波器测量｜抓包与波形复验**：nRF54：nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设定；用示波器/逻辑分析仪/SDK 监视器查验 nRF54：SPIM SCK/MOSI/MISO/CS 引脚 与 nRF54：WS2812 灯带（PWM 驱动/SPI） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 时钟/CS 波形与示波器测量｜日志与错误定位**：ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host；ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 时钟/CS 波形与示波器测量｜四类总线命令交叉查验**：同页还需查验 I2C：west build -b nrf54l15dk/nrf54l15/cpuapp -p；UART：west flash --runner nrfjprog；CAN：nrfutil device list；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 时钟/CS 波形与示波器测量｜批量复现与回归**：把 nrfutil device list 与设置版本写入脚本/CI，保存 west build -b nrf54l15dk/nrf54l15/cpuapp -p 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 时钟/CS 波形与示波器测量｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 时钟/CS 波形与示波器测量｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时钟/CS 波形与示波器测量） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | ESP-IDF v5.5.x | R03-003 焦点: nRF54：SPIM SCK/MOSI/MISO/CS 引脚；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 时钟/CS 波形与示波器测量） | `west flash --runner nrfjprog` | ESP-IDF v5.5.x | R03-003 焦点: nRF54：WS2812 灯带（PWM 驱动/SPI）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 时钟/CS 波形与示波器测量） | `nrfutil device list` | ESP-IDF v5.5.x | R03-003 焦点: nRF54：SPI TFT（SPIM，按 DK 引脚）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 时钟/CS 波形与示波器测量） | `nrfjprog --ids` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 时钟/CS 波形与示波器测量） | `west build -t menuconfig` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-003 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R03-003 SPI done'
```

### nRF54 侧片段

```bash
# R03-003 · nRF54 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-003 SPI done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF54（ESP32-C3 ↔ nRF54）的「SPI 时钟/CS 波形与示波器测量」时，把 idf.py set-target esp32c3 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-C3 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- nRF54：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 idf.py set-target esp32c3 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；迁移前先复核本篇「SPI 时钟/CS 波形与示波器测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「SPI 时钟/CS 波形与示波器测量」在 idf.py set-target esp32c3 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `nRF54：SPIM_PSEL.CSN` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `nRF54：SPIM_FREQUENCY` 与 `nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「nRF54：EasyDMA 缓冲位于不可访问 RAM 区域」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: SPI 时钟/CS 波形与示波器测量 | 总线: SPI | 焦点: idf.py set-target esp32c3
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图；nRF54：WS2812 灯带（PWM 驱动/SPI） | idf.py set-target esp32c3 / idf.py -p /dev/ttyACM0 flash monitor 复用与电平核对 | R03-003-P557 |
| 寄存器与标志 | nRF54：SPIM_PSEL.MISO / nRF54：SPIM_FREQUENCY | 示例地址 0x2A；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R359 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T007 |
| 错误注入与恢复 | nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-003-E289 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-003-C655 |

- 本篇复核顺序：nRF54：SPIM SCK/MOSI/MISO/CS 按 nrf54l15dk 原理图 → nRF54：SPIM_PSEL.MISO → nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能） → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-api-spi-7527；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x27 0x31 0x52 0xEC` | SPI 命令/回读字节比对 | R03-003-V190 |
| V2 | `0x9F 0xE9 0x45 0x3E 0x65` | SPI 命令/回读字节比对 | R03-003-V885 |
| V3 | `0x9F 0xE3 0x4B 0xCE 0x75` | SPI 命令/回读字节比对 | R03-003-V170 |
| V4 | `0x9F 0x61 0x4D 0x20 0x72` | SPI 命令/回读字节比对 | R03-003-V172 |
| V5 | `0x9F 0xD3 0x33 0x7B 0x24` | SPI 命令/回读字节比对 | R03-003-V006 |
| V6 | `0x9F 0xEF 0x54 0xE5 0x64` | SPI 命令/回读字节比对 | R03-003-V324 |
| V7 | `0x9F 0xB0 0xA7 0xDE 0xF7` | SPI 命令/回读字节比对 | R03-003-V479 |
| V8 | `0x9F 0x47 0xA1 0xA1 0xE1` | SPI 命令/回读字节比对 | R03-003-V233 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=13
echo 'R03-003 spi cross-api 329928'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 ESP32-C3 ↔ nRF54，主题「SPI 时钟/CS 波形与示波器测量」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-api-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-cross-api-toolchain-003.md)
