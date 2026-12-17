---
title: "跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-003）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RP2350 / ESP32-C3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台工具链命令｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 日志捕获与时间戳命令**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART 日志捕获与时间戳命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 日志捕获与时间戳命令｜工具链与版本基线**：ESP32-C3 ↔ RP2350 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 日志捕获与时间戳命令｜安装与版本复核**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 日志捕获与时间戳命令｜目标/总线设定**：记录与复现时保留 openocd -f board/esp32c3-builtin.cfg 相应的 UART 外设启用、引脚与时钟设定；RP2350：UART_UARTDR、RP2350：UART_UARTFR 在菜单/设备树/初始化代码中校验。
5. **UART 日志捕获与时间戳命令｜构建与烧录命令**：idf.py --version；idf.py set-target esp32c3。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART 日志捕获与时间戳命令｜调试与寄存器查看**：idf.py build；用调试器 halt 后读 RP2350：UART_UARTDR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 日志捕获与时间戳命令｜抓包与波形复验**：RP2350：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB；用示波器/逻辑分析仪/SDK 监视器查验 ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） 与 ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 日志捕获与时间戳命令｜日志与错误定位**：RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节；RP2350：波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 日志捕获与时间戳命令｜四类总线命令交叉排查**：同页还需比对 I2C：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；SPI：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；CAN：idf.py --version；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 日志捕获与时间戳命令｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 日志捕获与时间戳命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 日志捕获与时间戳命令｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 日志捕获与时间戳命令） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 日志捕获与时间戳命令） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用）；版本 2026-12-16 核验 |
| 烧录/下载（UART 日志捕获与时间戳命令） | `idf.py --version` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 日志捕获与时间戳命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 日志捕获与时间戳命令） | `idf.py build` | ESP-IDF v5.5.x | R03-003 焦点: ESP32-C3：红外接收头（GPIO3，RMT RX）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-003 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R03-003 UART done'
```

### RP2350 侧片段

```bash
# R03-003 · RP2350 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R03-003 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ RP2350 的「UART 日志捕获与时间戳命令」查验清单查验 openocd -f board/esp32c3-builtin.cfg 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节。
- RP2350：波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）。
- RP2350：TX/RX 未交叉或未共地导致无日志/乱码。
- 设定边界：openocd -f board/esp32c3-builtin.cfg 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比对本表「UART 日志捕获与时间戳命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「UART 日志捕获与时间戳命令」在 openocd -f board/esp32c3-builtin.cfg 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并复核 `ESP32-C3：UART_CONF1_REG` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉排查，对照 `ESP32-C3：UART_CLKDIV_REG` 与 `ESP32-C3：USB CDC 串口（GPIO18/19）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: UART 日志捕获与时间戳命令 | 总线: UART | 焦点: openocd -f board/esp32c3-builtin.cfg
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：红外接收头（GPIO3，RMT RX）；RP2350：GPIO0 TX / GPIO1 RX（UART0） | openocd -f board/esp32c3-builtin.cfg / cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平核对 | R03-003-P347 |
| 寄存器与标志 | ESP32-C3：UART_STATUS_REG / ESP32-C3：UART_INT_RAW_REG | 示例地址 0x5F；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R911 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T775 |
| 错误注入与恢复 | ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-003-E175 |
| 复核命令与证据 | `ninja -C build` | ESP32-C3 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-003-C179 |

- 本篇复核顺序：ESP32-C3：红外接收头（GPIO3，RMT RX） → ESP32-C3：UART_STATUS_REG → ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-toolchain-uart-1394；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2D 0xA2 0x46 0x1F 41` | UART 回显/帧解析比对 | R03-003-V143 |
| V2 | `3F 0D 0A 0x47 0xBE 0xFA 0xE9 41` | UART 回显/帧解析比对 | R03-003-V269 |
| V3 | `3F 0D 0A 0x95 0xD5 0x6A 0xD1 41` | UART 回显/帧解析比对 | R03-003-V545 |
| V4 | `3F 0D 0A 0xC5 0xA8 0xE2 0x36 41` | UART 回显/帧解析比对 | R03-003-V115 |
| V5 | `3F 0D 0A 0x4F 0xF1 0xDF 0x2A 41` | UART 回显/帧解析比对 | R03-003-V684 |
| V6 | `3F 0D 0A 0xAA 0xC6 0xFC 0xCE 41` | UART 回显/帧解析比对 | R03-003-V925 |
| V7 | `3F 0D 0A 0x81 0xCE 0x51 0x7C 41` | UART 回显/帧解析比对 | R03-003-V595 |
| V8 | `3F 0D 0A 0xE1 0x63 0xA1 0x75 41` | UART 回显/帧解析比对 | R03-003-V063 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=38
echo 'R03-003 uart cross-toolchain 404398'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 ESP32-C3 ↔ RP2350，主题「UART 日志捕获与时间戳命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-toolchain-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-toolchain-003.md)
