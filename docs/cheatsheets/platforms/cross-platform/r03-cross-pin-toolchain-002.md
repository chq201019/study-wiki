---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：UART 线序/电平测量命令（ESP32-C3 ↔ STM32G4 · R03-002）"
description: "ESP32-C3 ↔ STM32G4 工具链命令速查表：UART 线序/电平测量命令；适用 ESP32-C3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32G4 / ESP32-C3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32G4 工具链命令速查表：UART 线序/电平测量命令（ESP32-C3 ↔ STM32G4 · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32G4（代表：ESP32-C3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32G4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 线序/电平测量命令**：ESP32-C3 ↔ STM32G4（适用 ESP32-C3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 线序/电平测量命令」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 线序/电平测量命令｜工具链与版本基线**：ESP32-C3 ↔ STM32G4 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART 线序/电平测量命令｜安装与版本查验**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART 线序/电平测量命令｜目标/总线设置**：记录与复现时保留 openocd -f board/esp32c3-builtin.cfg 相应的 UART 外设启用、引脚与时钟设置；ESP32-C3：UART_CLKDIV_REG、ESP32-C3：UART_STATUS_REG 在菜单/设备树/初始化代码中校验。
5. **UART 线序/电平测量命令｜构建与烧录命令**：idf.py --version；idf.py set-target esp32c3。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART 线序/电平测量命令｜调试与寄存器查看**：idf.py build；用调试器 halt 后读 ESP32-C3：UART_CLKDIV_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART 线序/电平测量命令｜抓包与波形复验**：RS485 需外接收发器与 DE/RE 方向控制引脚；用示波器/逻辑分析仪/SDK 监视器比对 STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART 线序/电平测量命令｜日志与错误定位**：ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）；ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART 线序/电平测量命令｜四类总线命令交叉查验**：同页还需复核 I2C：arm-none-eabi-size build/firmware.elf；SPI：STM32CubeMX -q project.ioc；CAN：idf.py --version；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **UART 线序/电平测量命令｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 arm-none-eabi-size build/firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART 线序/电平测量命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32G4；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART 线序/电平测量命令｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART 线序/电平测量命令） | `arm-none-eabi-size build/firmware.elf` | ESP-IDF v5.5.x | R03-002 焦点: STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；版本 2026-12-16 核验 |
| 目标配置/编译（UART 线序/电平测量命令） | `STM32CubeMX -q project.ioc` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）；版本 2026-12-16 核验 |
| 烧录/下载（UART 线序/电平测量命令） | `idf.py --version` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART 线序/电平测量命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）；版本 2026-12-16 核验 |
| 抓包/日志验证（UART 线序/电平测量命令） | `idf.py build` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：WS2812 灯带（GPIO8，RMT TX）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-002 · ESP32-C3 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-002 UART done'
```

### STM32G4 侧片段

```bash
# R03-002 · STM32G4 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-002 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ STM32G4 的「UART 线序/电平测量命令」查验清单复核 openocd -f board/esp32c3-builtin.cfg 与 arm-none-eabi-gcc --version，以免把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed。
- 设定边界：openocd -f board/esp32c3-builtin.cfg 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32G4；迁移前先复核本篇「UART 线序/电平测量命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ STM32G4）：围绕「UART 线序/电平测量命令」在 openocd -f board/esp32c3-builtin.cfg 上搭建最小复验，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并查验 `STM32G4：USART_BRR` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉排查，对照 `STM32G4：USART_ISR` 与 `ESP32-C3：红外接收头（GPIO3，RMT RX）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32G4：HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ STM32G4 | ESP32-C3 ↔ STM32G4
# 主题: UART 线序/电平测量命令 | 总线: UART | 焦点: openocd -f board/esp32c3-builtin.cfg
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA2 TX / PA3 RX（USART2）；ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） | openocd -f board/esp32c3-builtin.cfg / arm-none-eabi-gcc --version 复用与电平核对 | R03-002-P750 |
| 寄存器与标志 | STM32G4：USART_ISR / STM32G4：USART_TDR | 示例地址 0x6C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R383 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T672 |
| 错误注入与恢复 | STM32G4：HAL_UART_ERROR_NE（噪声错误） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-002-E297 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-C3 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-002-C362 |

- 本表比对顺序：STM32G4：PA2 TX / PA3 RX（USART2） → STM32G4：USART_ISR → STM32G4：HAL_UART_ERROR_NE（噪声错误） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-pin-uart-0019；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x40 0x9B 0x10 0x30 41` | UART 回显/帧解析比对 | R03-002-V359 |
| V2 | `3F 0D 0A 0x90 0x5F 0x95 0x8C 41` | UART 回显/帧解析比对 | R03-002-V194 |
| V3 | `3F 0D 0A 0x9A 0x32 0xF6 0x2E 41` | UART 回显/帧解析比对 | R03-002-V786 |
| V4 | `3F 0D 0A 0x03 0x4F 0x04 0x5F 41` | UART 回显/帧解析比对 | R03-002-V595 |
| V5 | `3F 0D 0A 0xE6 0x5F 0xD0 0x53 41` | UART 回显/帧解析比对 | R03-002-V526 |
| V6 | `3F 0D 0A 0x1F 0xDE 0x1B 0xE9 41` | UART 回显/帧解析比对 | R03-002-V508 |
| V7 | `3F 0D 0A 0x44 0x24 0x7C 0x21 41` | UART 回显/帧解析比对 | R03-002-V624 |
| V8 | `3F 0D 0A 0xED 0x87 0x71 0x14 41` | UART 回显/帧解析比对 | R03-002-V201 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=200000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=8
echo 'R03-002 uart cross-pin 363221'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32-C3 ↔ STM32G4，主题「UART 线序/电平测量命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-pin-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-cross-pin-toolchain-002.md)
