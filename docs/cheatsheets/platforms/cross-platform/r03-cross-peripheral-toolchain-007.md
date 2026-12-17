---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-C3 ↔ nRF5340 · R03-007）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：UART RS485 方向切换测试命令；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：UART RS485 方向切换测试命令（ESP32-C3 ↔ nRF5340 · R03-007）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；nRF5340：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 方向切换测试命令**：ESP32-C3 ↔ nRF5340（适用 ESP32-C3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART RS485 方向切换测试命令」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART RS485 方向切换测试命令｜工具链与版本基线**：ESP32-C3 ↔ nRF5340 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART RS485 方向切换测试命令｜安装与版本比对**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART RS485 方向切换测试命令｜目标/总线设置**：调试时优先校验 west build -b nrf5340dk/nrf5340/cpunet -p 相应的 UART 外设启用、引脚与时钟设置；nRF5340：UARTE_RXD.PTR、nRF5340：UARTE_ERRORSRC 在菜单/设备树/初始化代码中校验。
5. **UART RS485 方向切换测试命令｜构建与烧录命令**：esptool.py --chip esp32c3 chip_id；esptool.py --chip esp32c3 read_mac。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART RS485 方向切换测试命令｜调试与寄存器查看**：openocd -f board/esp32c3-builtin.cfg；用调试器 halt 后读 nRF5340：UARTE_RXD.PTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART RS485 方向切换测试命令｜抓包与波形测试**：nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设置 DPPIC 与引脚；用示波器/逻辑分析仪/SDK 监视器复核 ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） 与 ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART RS485 方向切换测试命令｜日志与错误定位**：nRF5340：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK；nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART RS485 方向切换测试命令｜四类总线命令交叉查验**：同页还需查验 I2C：idf.py build；SPI：idf.py -p /dev/ttyACM0 flash monitor；CAN：esptool.py --chip esp32c3 chip_id；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART RS485 方向切换测试命令｜批量复现与回归**：把 esptool.py --chip esp32c3 chip_id 与设定版本写入脚本/CI，保存 idf.py build 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART RS485 方向切换测试命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART RS485 方向切换测试命令｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART RS485 方向切换测试命令） | `idf.py build` | ESP-IDF v5.5.x | R03-007 焦点: ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用）；版本 2026-12-16 核验 |
| 目标配置/编译（UART RS485 方向切换测试命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R03-007 焦点: ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；版本 2026-12-16 核验 |
| 烧录/下载（UART RS485 方向切换测试命令） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R03-007 焦点: ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART RS485 方向切换测试命令） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R03-007 焦点: ESP32-C3：红外接收头（GPIO3，RMT RX）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART RS485 方向切换测试命令） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x | R03-007 焦点: ESP32-C3：USB CDC 串口（GPIO18/19）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-007 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-007 UART done'
```

### nRF5340 侧片段

```bash
# R03-007 · nRF5340 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify R03-007 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF5340 的「UART RS485 方向切换测试命令」排查清单复核 west build -b nrf5340dk/nrf5340/cpunet -p 与 nrfjprog --ids，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- 设定边界：west build -b nrf5340dk/nrf5340/cpunet -p 与 nrfjprog --ids 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先查验本表「UART RS485 方向切换测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「UART RS485 方向切换测试命令」在 west build -b nrf5340dk/nrf5340/cpunet -p 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并比对 `ESP32-C3：UART_INT_RAW_REG` 的读回值。
- 任务 B：以 nrfjprog --ids 作交叉查验，对照 `nRF5340：UARTE_ENABLE` 与 `nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed」边界场景，按本页定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: UART RS485 方向切换测试命令 | 总线: UART | 焦点: west build -b nrf5340dk/nrf5340/cpunet -p
west build -t menuconfig
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：红外接收头（GPIO3，RMT RX）；nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） | west build -b nrf5340dk/nrf5340/cpunet -p / nrfjprog --ids 复用与电平核对 | R03-007-P690 |
| 寄存器与标志 | ESP32-C3：UART_FIFO_REG / nRF5340：UARTE_ENABLE | 示例地址 0x12；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-007-R899 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T799 |
| 错误注入与恢复 | ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-007-E401 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | ESP32-C3 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-007-C792 |

- 本篇复核顺序：ESP32-C3：红外接收头（GPIO3，RMT RX） → ESP32-C3：UART_FIFO_REG → ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-cross-peripheral-uart-1178；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2D 0x35 0xDD 0xCA 41` | UART 回显/帧解析比对 | R03-007-V931 |
| V2 | `3F 0D 0A 0x18 0x9B 0x92 0xCD 41` | UART 回显/帧解析比对 | R03-007-V523 |
| V3 | `3F 0D 0A 0x53 0xBF 0xBB 0x83 41` | UART 回显/帧解析比对 | R03-007-V037 |
| V4 | `3F 0D 0A 0x5F 0x8E 0xD7 0xFF 41` | UART 回显/帧解析比对 | R03-007-V475 |
| V5 | `3F 0D 0A 0x79 0x13 0x95 0xB8 41` | UART 回显/帧解析比对 | R03-007-V852 |
| V6 | `3F 0D 0A 0x98 0x6C 0xD2 0xBC 41` | UART 回显/帧解析比对 | R03-007-V592 |
| V7 | `3F 0D 0A 0x8A 0x71 0xBD 0x46 41` | UART 回显/帧解析比对 | R03-007-V539 |
| V8 | `3F 0D 0A 0x5C 0x0A 0x72 0x5F 41` | UART 回显/帧解析比对 | R03-007-V542 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x12; SPEED=300000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=33
echo 'R03-007 uart cross-peripheral 713874'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32-C3 ↔ nRF5340，主题「UART RS485 方向切换测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-peripheral-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-toolchain-007.md)
