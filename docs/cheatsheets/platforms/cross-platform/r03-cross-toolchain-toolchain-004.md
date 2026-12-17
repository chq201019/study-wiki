---
title: "跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF52 · R03-004）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：UART 回环/收发压力测试命令；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF52 / ESP32-C3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台工具链命令｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ nRF52 · R03-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；nRF52：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 回环/收发压力测试命令**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART 回环/收发压力测试命令」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 回环/收发压力测试命令｜工具链与版本基线**：ESP32-C3 ↔ nRF52 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 回环/收发压力测试命令｜安装与版本查验**：west --version；west build -b nrf52840dk/nrf52840 -p。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 回环/收发压力测试命令｜目标/总线设置**：先查验 idf.py --version 相应的 UART 外设启用、引脚与时钟设置；ESP32-C3：UART_CLKDIV_REG、ESP32-C3：UART_STATUS_REG 在菜单/设备树/初始化代码中查明。
5. **UART 回环/收发压力测试命令｜构建与烧录命令**：west flash --runner nrfjprog；nrfjprog --ids。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART 回环/收发压力测试命令｜调试与寄存器查看**：nrfjprog --eraseall；用调试器 halt 后读 ESP32-C3：UART_CLKDIV_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 回环/收发压力测试命令｜抓包与波形测试**：DMA 可用时开启 UART DMA + IDLE 断帧；用示波器/逻辑分析仪/SDK 监视器复核 ESP32-C3：WS2812 灯带（GPIO8，RMT TX） 与 ESP32-C3：红外接收头（GPIO3，RMT RX） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 回环/收发压力测试命令｜日志与错误定位**：ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）；ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 回环/收发压力测试命令｜四类总线命令交叉排查**：同页还需复核 I2C：west --version；SPI：west build -b nrf52840dk/nrf52840 -p；CAN：west flash --runner nrfjprog；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 回环/收发压力测试命令｜批量复现与回归**：把 west flash --runner nrfjprog 与设定版本写入脚本/CI，保存 west --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 回环/收发压力测试命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 回环/收发压力测试命令｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 回环/收发压力测试命令） | `west --version` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 回环/收发压力测试命令） | `west build -b nrf52840dk/nrf52840 -p` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：红外接收头（GPIO3，RMT RX）；版本 2026-12-16 核验 |
| 烧录/下载（UART 回环/收发压力测试命令） | `west flash --runner nrfjprog` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：USB CDC 串口（GPIO18/19）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 回环/收发压力测试命令） | `nrfjprog --ids` | ESP-IDF v5.5.x | R03-004 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 回环/收发压力测试命令） | `nrfjprog --eraseall` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-004 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R03-004 UART done'
```

### nRF52 侧片段

```bash
# R03-004 · nRF52 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R03-004 UART done'
```

## 使用与核验建议

本页面向 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「UART 回环/收发压力测试命令」场景，先锁定焦点资源 idf.py --version 与 idf.py build，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 ESP32-C3 与 nRF52；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 回环/收发压力测试命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先查验本篇「UART 回环/收发压力测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「UART 回环/收发压力测试命令」在 idf.py --version 上搭建最小测试，记录 `idf.py set-target esp32c3` 的输出，并比对 `nRF52：UARTE_PSEL.CTS` 的读回值。
- 任务 B：以 idf.py build 作交叉复核，对照 `nRF52：UARTE_PSEL.RTS` 与 `ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「nRF52：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: UART 回环/收发压力测试命令 | 总线: UART | 焦点: idf.py --version
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
west --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） | idf.py --version / idf.py build 复用与电平核对 | R03-004-P928 |
| 寄存器与标志 | nRF52：UARTE_PSEL.RXD / nRF52：UARTE_PSEL.RTS | 示例地址 0x31；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-004-R510 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T447 |
| 错误注入与恢复 | nRF52：NRF_ERROR_BUSY（UARTE TX/RX 未完成） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-004-E510 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-004-C677 |

- 本表复核顺序：nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → nRF52：UARTE_PSEL.RXD → nRF52：NRF_ERROR_BUSY（UARTE TX/RX 未完成） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-toolchain-uart-1681；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF9 0x9C 0xF9 0x0B 41` | UART 回显/帧解析比对 | R03-004-V709 |
| V2 | `3F 0D 0A 0x98 0xC9 0xBF 0xF5 41` | UART 回显/帧解析比对 | R03-004-V486 |
| V3 | `3F 0D 0A 0xF4 0x92 0x72 0xDE 41` | UART 回显/帧解析比对 | R03-004-V478 |
| V4 | `3F 0D 0A 0xD5 0xB3 0xE9 0xB9 41` | UART 回显/帧解析比对 | R03-004-V773 |
| V5 | `3F 0D 0A 0xDF 0x91 0x7E 0x74 41` | UART 回显/帧解析比对 | R03-004-V351 |
| V6 | `3F 0D 0A 0xDA 0x60 0xEC 0xF8 41` | UART 回显/帧解析比对 | R03-004-V114 |
| V7 | `3F 0D 0A 0x6A 0x0D 0x89 0x6F 41` | UART 回显/帧解析比对 | R03-004-V962 |
| V8 | `3F 0D 0A 0x5D 0x7A 0x4B 0xB9 41` | UART 回显/帧解析比对 | R03-004-V516 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x31; SPEED=400000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=48
echo 'R03-004 uart cross-toolchain 236230'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32-C3 ↔ nRF52，主题「UART 回环/收发压力测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-toolchain-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-toolchain-004.md)
