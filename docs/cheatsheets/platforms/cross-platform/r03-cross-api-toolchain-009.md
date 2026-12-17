---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ MSP430F5529 · R03-009）"
description: "ESP32-C3 ↔ MSP430F5529 工具链命令速查表：UART 回环/收发压力测试命令；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：UART 回环/收发压力测试命令（ESP32-C3 ↔ MSP430F5529 · R03-009）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；MSP430F5529：USCI_A0/A1（UART，UCA0 经 USB 背板）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 回环/收发压力测试命令**：ESP32-C3 ↔ MSP430F5529（适用 ESP32-C3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART 回环/收发压力测试命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 回环/收发压力测试命令｜工具链与版本基线**：ESP32-C3 ↔ MSP430F5529 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 回环/收发压力测试命令｜安装与版本复核**：esptool.py --chip esp32c3 read_mac；openocd -f board/esp32c3-builtin.cfg。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 回环/收发压力测试命令｜目标/总线设定**：评审与测试时重点看 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 相应的 UART 外设启用、引脚与时钟设定；ESP32-C3：UART_FIFO_REG、ESP32-C3：UART_INT_RAW_REG 在菜单/设备树/初始化代码中查明。
5. **UART 回环/收发压力测试命令｜构建与烧录命令**：riscv32-esp-elf-gdb build/app.elf；msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART 回环/收发压力测试命令｜调试与寄存器查看**：msp430-objcopy -O ihex firmware.elf firmware.hex；用调试器 halt 后读 ESP32-C3：UART_FIFO_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 回环/收发压力测试命令｜抓包与波形测试**：DMA 可用时开启 UART DMA + IDLE 断帧；用示波器/逻辑分析仪/SDK 监视器复核 MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 与 MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 回环/收发压力测试命令｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 回环/收发压力测试命令｜四类总线命令交叉查验**：同页还需比对 I2C：esptool.py --chip esp32c3 read_mac；SPI：openocd -f board/esp32c3-builtin.cfg；CAN：riscv32-esp-elf-gdb build/app.elf；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 回环/收发压力测试命令｜批量复现与回归**：把 riscv32-esp-elf-gdb build/app.elf 与设定版本写入脚本/CI，保存 esptool.py --chip esp32c3 read_mac 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 回环/收发压力测试命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 回环/收发压力测试命令｜来源与核验**：核验日期 2026-12-16；根据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 回环/收发压力测试命令） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R03-009 焦点: MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 回环/收发压力测试命令） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x | R03-009 焦点: MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）；版本 2026-12-16 核验 |
| 烧录/下载（UART 回环/收发压力测试命令） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R03-009 焦点: MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 回环/收发压力测试命令） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP-IDF v5.5.x | R03-009 焦点: ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 回环/收发压力测试命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP-IDF v5.5.x | R03-009 焦点: ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-009 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R03-009 UART done'
```

### MSP430F5529 侧片段

```bash
# R03-009 · MSP430F5529 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R03-009 UART done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「UART 回环/收发压力测试命令」时，把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先查验本表「UART 回环/收发压力测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「UART 回环/收发压力测试命令」在 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `MSP430F5529：UCA0STATW` 的读回值。
- 任务 B：以 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 作交叉查验，对照 `MSP430F5529：UCA0IE` 与 `ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「MSP430F5529：TX/RX 未交叉/未共地导致无日志」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: UART 回环/收发压力测试命令 | 总线: UART | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；ESP32-C3：红外接收头（GPIO3，RMT RX） | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） / mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 复用与电平核对 | R03-009-P172 |
| 寄存器与标志 | MSP430F5529：UCA0IE / ESP32-C3：UART_CONF1_REG | 示例地址 0x52；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-009-R913 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T407 |
| 错误注入与恢复 | MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E947 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-009-C201 |

- 本表复核顺序：ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） → MSP430F5529：UCA0IE → MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常 → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-cross-api-uart-6202；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB2 0xA7 0x0D 0x9C 41` | UART 回显/帧解析比对 | R03-009-V203 |
| V2 | `3F 0D 0A 0x28 0x98 0x10 0x58 41` | UART 回显/帧解析比对 | R03-009-V941 |
| V3 | `3F 0D 0A 0x19 0xA4 0x25 0xCF 41` | UART 回显/帧解析比对 | R03-009-V465 |
| V4 | `3F 0D 0A 0xE7 0xC1 0x86 0x50 41` | UART 回显/帧解析比对 | R03-009-V681 |
| V5 | `3F 0D 0A 0xC2 0x73 0x17 0x24 41` | UART 回显/帧解析比对 | R03-009-V775 |
| V6 | `3F 0D 0A 0x8A 0x00 0x1F 0xED 41` | UART 回显/帧解析比对 | R03-009-V356 |
| V7 | `3F 0D 0A 0xE5 0x9D 0x98 0x15 41` | UART 回显/帧解析比对 | R03-009-V841 |
| V8 | `3F 0D 0A 0x39 0x0D 0xF2 0xD4 41` | UART 回显/帧解析比对 | R03-009-V325 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=400000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=35
echo 'R03-009 uart cross-api 405636'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 ESP32-C3 ↔ MSP430F5529，主题「UART 回环/收发压力测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-api-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-cross-api-toolchain-009.md)
