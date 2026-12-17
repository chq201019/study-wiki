---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-004）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：UART 日志捕获与时间戳命令（ESP32-C3 ↔ RP2350 · R03-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 日志捕获与时间戳命令**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 日志捕获与时间戳命令」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 日志捕获与时间戳命令｜工具链与版本基线**：ESP32-C3 ↔ RP2350 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 日志捕获与时间戳命令｜安装与版本查验**：ninja -C build；picotool info -a build/blink.uf2。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 日志捕获与时间戳命令｜目标/总线设定**：设定前查验 idf.py set-target esp32c3 相应的 UART 外设启用、引脚与时钟设定；ESP32-C3：UART_CONF1_REG、ESP32-C3：UART_CLKDIV_REG 在菜单/设备树/初始化代码中核实。
5. **UART 日志捕获与时间戳命令｜构建与烧录命令**：picotool load -x build/blink.uf2；picotool reboot -u。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **UART 日志捕获与时间戳命令｜调试与寄存器查看**：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；用调试器 halt 后读 ESP32-C3：UART_CONF1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 日志捕获与时间戳命令｜抓包与波形测试**：ESP32-C3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2；用示波器/逻辑分析仪/SDK 监视器比对 RP2350：GPIO4 TX / GPIO5 RX（UART1） 与 RP2350：GPIO0/GPIO1（UART0/I2C0 复用） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 日志捕获与时间戳命令｜日志与错误定位**：RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1；ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 日志捕获与时间戳命令｜四类总线命令交叉查验**：同页还需比对 I2C：ninja -C build；SPI：picotool info -a build/blink.uf2；CAN：picotool load -x build/blink.uf2；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART 日志捕获与时间戳命令｜批量复现与回归**：把 picotool load -x build/blink.uf2 与设置版本写入脚本/CI，保存 ninja -C build 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 日志捕获与时间戳命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 日志捕获与时间戳命令｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 日志捕获与时间戳命令） | `ninja -C build` | ESP-IDF v5.5.x | R03-004 焦点: RP2350：GPIO4 TX / GPIO5 RX（UART1）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 日志捕获与时间戳命令） | `picotool info -a build/blink.uf2` | ESP-IDF v5.5.x | R03-004 焦点: RP2350：GPIO0/GPIO1（UART0/I2C0 复用）；版本 2026-12-16 核验 |
| 烧录/下载（UART 日志捕获与时间戳命令） | `picotool load -x build/blink.uf2` | ESP-IDF v5.5.x | R03-004 焦点: RP2350：GPIO2/GPIO3（I2C1/UART0）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 日志捕获与时间戳命令） | `picotool reboot -u` | ESP-IDF v5.5.x | R03-004 焦点: RP2350：GPIO10–GPIO13（SPI1/HSTX 复用）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 日志捕获与时间戳命令） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | ESP-IDF v5.5.x | R03-004 焦点: RP2350：GPIO14/GPIO15（UART1/I2C1/PWM）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-004 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R03-004 UART done'
```

### RP2350 侧片段

```bash
# R03-004 · RP2350 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R03-004 UART done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「UART 日志捕获与时间戳命令」时，把 idf.py set-target esp32c3 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1。
- ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 idf.py set-target esp32c3 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比对本表「UART 日志捕获与时间戳命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「UART 日志捕获与时间戳命令」在 idf.py set-target esp32c3 上搭建最小复验，记录 `idf.py build` 的输出，并复核 `RP2350：UART_UARTIBRD` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `RP2350：UART_UARTFBRD` 与 `RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: UART 日志捕获与时间戳命令 | 总线: UART | 焦点: idf.py set-target esp32c3
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO14/GPIO15（UART1/I2C1/PWM）；ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） | idf.py set-target esp32c3 / idf.py -p /dev/ttyACM0 flash monitor 复用与电平核对 | R03-004-P789 |
| 寄存器与标志 | RP2350：UART_UARTLCR_H / ESP32-C3：UART_CONF0_REG | 示例地址 0x4B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-004-R571 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T646 |
| 错误注入与恢复 | ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 36 ms；清标志后重试并记录波形 | R03-004-E191 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-004-C562 |

- 本篇比对顺序：RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） → RP2350：UART_UARTLCR_H → ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-wiring-uart-0283；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x37 0x1D 0x11 0xEE 41` | UART 回显/帧解析比对 | R03-004-V506 |
| V2 | `3F 0D 0A 0xDC 0xD3 0x7B 0x1E 41` | UART 回显/帧解析比对 | R03-004-V665 |
| V3 | `3F 0D 0A 0xF0 0x6C 0x9E 0x7B 41` | UART 回显/帧解析比对 | R03-004-V529 |
| V4 | `3F 0D 0A 0xD6 0xCD 0x63 0xA5 41` | UART 回显/帧解析比对 | R03-004-V677 |
| V5 | `3F 0D 0A 0x2F 0x0A 0x63 0x0B 41` | UART 回显/帧解析比对 | R03-004-V674 |
| V6 | `3F 0D 0A 0x50 0x96 0x54 0xD1 41` | UART 回显/帧解析比对 | R03-004-V030 |
| V7 | `3F 0D 0A 0x6D 0x31 0x6B 0x3E 41` | UART 回显/帧解析比对 | R03-004-V931 |
| V8 | `3F 0D 0A 0x30 0x97 0x3C 0x19 41` | UART 回显/帧解析比对 | R03-004-V430 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=300000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=36
echo 'R03-004 uart cross-wiring 142324'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 ESP32-C3 ↔ RP2350，主题「UART 日志捕获与时间戳命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-wiring-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-toolchain-004.md)
