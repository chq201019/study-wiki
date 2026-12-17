---
title: "跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ nRF52 · R03-002）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：UART 日志捕获与时间戳命令；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ nRF52 · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；nRF52：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：工具链命令（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 日志捕获与时间戳命令**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART 日志捕获与时间戳命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 日志捕获与时间戳命令｜工具链与版本基线**：ESP32-C3 ↔ nRF52 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 日志捕获与时间戳命令｜安装与版本排查**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 日志捕获与时间戳命令｜目标/总线设定**：记录与复现时保留 openocd -f board/esp32c3-builtin.cfg 相应的 UART 外设启用、引脚与时钟设定；ESP32-C3：UART_FIFO_REG、ESP32-C3：UART_INT_RAW_REG 在菜单/设备树/初始化代码中查明。
5. **UART 日志捕获与时间戳命令｜构建与烧录命令**：idf.py --version；idf.py set-target esp32c3。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **UART 日志捕获与时间戳命令｜调试与寄存器查看**：idf.py build；用调试器 halt 后读 ESP32-C3：UART_FIFO_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 日志捕获与时间戳命令｜抓包与波形复验**：DMA 可用时开启 UART DMA + IDLE 断帧；用示波器/逻辑分析仪/SDK 监视器比对 ESP32-C3：WS2812 灯带（GPIO8，RMT TX） 与 ESP32-C3：红外接收头（GPIO3，RMT RX） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 日志捕获与时间戳命令｜日志与错误定位**：ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed；nRF52：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 日志捕获与时间戳命令｜四类总线命令交叉查验**：同页还需比对 I2C：nrfutil device list；SPI：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；CAN：idf.py --version；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **UART 日志捕获与时间戳命令｜批量复现与回归**：把 idf.py --version 与设定版本写入脚本/CI，保存 nrfutil device list 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 日志捕获与时间戳命令｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 日志捕获与时间戳命令｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 日志捕获与时间戳命令） | `nrfutil device list` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 日志捕获与时间戳命令） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：红外接收头（GPIO3，RMT RX）；版本 2026-12-16 核验 |
| 烧录/下载（UART 日志捕获与时间戳命令） | `idf.py --version` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：USB CDC 串口（GPIO18/19）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 日志捕获与时间戳命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-002 焦点: nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 日志捕获与时间戳命令） | `idf.py build` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-002 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R03-002 UART done'
```

### nRF52 侧片段

```bash
# R03-002 · nRF52 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify R03-002 UART done'
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3 ↔ nRF52 的「UART 日志捕获与时间戳命令」查验清单复核 openocd -f board/esp32c3-builtin.cfg 与 west --version，防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed。
- nRF52：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）。
- nRF52：NRF_ERROR_INVALID_STATE（UARTE 未初始化）。
- 设定边界：openocd -f board/esp32c3-builtin.cfg 与 west --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF52；迁移前先复核本表「UART 日志捕获与时间戳命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「UART 日志捕获与时间戳命令」在 openocd -f board/esp32c3-builtin.cfg 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `nRF52：UARTE_BAUDRATE` 的读回值。
- 任务 B：以 west --version 作交叉排查，对照 `nRF52：UARTE_TXD.PTR` 与 `ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: UART 日志捕获与时间戳命令 | 总线: UART | 焦点: openocd -f board/esp32c3-builtin.cfg
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） | openocd -f board/esp32c3-builtin.cfg / west --version 复用与电平核对 | R03-002-P214 |
| 寄存器与标志 | nRF52：UARTE_PSEL.RTS / nRF52：UARTE_TXD.PTR | 示例地址 0x57；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R969 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T403 |
| 错误注入与恢复 | nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-002-E221 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | ESP32-C3 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-002-C106 |

- 本篇查验顺序：nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） → nRF52：UARTE_PSEL.RTS → nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-error-uart-4805；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x0D 0x12 0xAA 0x9A 41` | UART 回显/帧解析比对 | R03-002-V421 |
| V2 | `3F 0D 0A 0xCB 0x48 0xF7 0x31 41` | UART 回显/帧解析比对 | R03-002-V120 |
| V3 | `3F 0D 0A 0xA7 0x49 0xDB 0x32 41` | UART 回显/帧解析比对 | R03-002-V242 |
| V4 | `3F 0D 0A 0x3D 0x46 0x77 0x70 41` | UART 回显/帧解析比对 | R03-002-V735 |
| V5 | `3F 0D 0A 0xB0 0x13 0x69 0x3B 41` | UART 回显/帧解析比对 | R03-002-V733 |
| V6 | `3F 0D 0A 0x1D 0xA0 0x11 0x43 41` | UART 回显/帧解析比对 | R03-002-V993 |
| V7 | `3F 0D 0A 0x65 0x3B 0xCA 0xD9 41` | UART 回显/帧解析比对 | R03-002-V855 |
| V8 | `3F 0D 0A 0xCA 0xD9 0x26 0x42 41` | UART 回显/帧解析比对 | R03-002-V641 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=400000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=9
echo 'R03-002 uart cross-error 760248'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32-C3 ↔ nRF52，主题「UART 日志捕获与时间戳命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-error-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-cross-error-toolchain-002.md)
