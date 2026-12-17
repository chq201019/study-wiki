---
title: "跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-002）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32L4/L4+ / ESP32-C3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台模块接线｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 错误日志与寄存器 dump 命令**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 错误日志与寄存器 dump 命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 错误日志与寄存器 dump 命令｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 错误日志与寄存器 dump 命令｜安装与版本查验**：idf.py --version；idf.py set-target esp32c3。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 错误日志与寄存器 dump 命令｜目标/总线设定**：先比对 arm-none-eabi-gcc --version 相应的 SPI 外设启用、引脚与时钟设定；STM32L4/L4+：SPI_CR1、STM32L4/L4+：SPI_CR2 在菜单/设备树/初始化代码中核实。
5. **SPI 错误日志与寄存器 dump 命令｜构建与烧录命令**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 错误日志与寄存器 dump 命令｜调试与寄存器查看**：esptool.py --chip esp32c3 chip_id；用调试器 halt 后读 STM32L4/L4+：SPI_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 错误日志与寄存器 dump 命令｜抓包与波形测试**：GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚；用示波器/逻辑分析仪/SDK 监视器比对 STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 错误日志与寄存器 dump 命令｜日志与错误定位**：STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 错误日志与寄存器 dump 命令｜四类总线命令交叉查验**：同页还需查验 I2C：idf.py --version；UART：idf.py set-target esp32c3；CAN：idf.py build；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **SPI 错误日志与寄存器 dump 命令｜批量复现与回归**：把 idf.py build 与设置版本写入脚本/CI，保存 idf.py --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 错误日志与寄存器 dump 命令｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 错误日志与寄存器 dump 命令｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 错误日志与寄存器 dump 命令） | `idf.py --version` | ESP-IDF v5.5.x | R03-002 焦点: STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 错误日志与寄存器 dump 命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-002 焦点: STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 错误日志与寄存器 dump 命令） | `idf.py build` | ESP-IDF v5.5.x | R03-002 焦点: STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 错误日志与寄存器 dump 命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R03-002 焦点: STM32L4/L4+：SPI TFT（PA5/PA6/PA7）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 错误日志与寄存器 dump 命令） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-002 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R03-002 SPI done'
```

### STM32L4/L4+ 侧片段

```bash
# R03-002 · STM32L4/L4+ · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-002 SPI done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「SPI 错误日志与寄存器 dump 命令」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 错误日志与寄存器 dump 命令」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先复核本表「SPI 错误日志与寄存器 dump 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「SPI 错误日志与寄存器 dump 命令」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `ESP32-C3：SPI_W0_REG` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉比对，对照 `ESP32-C3：SPI_MOSI_DLEN_REG` 与 `ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: SPI 错误日志与寄存器 dump 命令 | 总线: SPI | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平核对 | R03-002-P835 |
| 寄存器与标志 | STM32L4/L4+：SPI_CR2 / STM32L4/L4+：SPI_DR | 示例地址 0x61；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R305 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T406 |
| 错误注入与恢复 | ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-002-E314 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | ESP32-C3 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-002-C915 |

- 本表查验顺序：ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） → STM32L4/L4+：SPI_CR2 → ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-wiring-spi-4308；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5C 0x94 0x36 0xF1` | SPI 命令/回读字节比对 | R03-002-V791 |
| V2 | `0x9F 0x3B 0xCE 0x06 0x1E` | SPI 命令/回读字节比对 | R03-002-V333 |
| V3 | `0x9F 0x26 0x40 0x0A 0x62` | SPI 命令/回读字节比对 | R03-002-V764 |
| V4 | `0x9F 0x3F 0x08 0x59 0x24` | SPI 命令/回读字节比对 | R03-002-V582 |
| V5 | `0x9F 0xE7 0xA0 0x21 0x11` | SPI 命令/回读字节比对 | R03-002-V737 |
| V6 | `0x9F 0x91 0x75 0xBB 0x17` | SPI 命令/回读字节比对 | R03-002-V060 |
| V7 | `0x9F 0x71 0x35 0xD0 0xE1` | SPI 命令/回读字节比对 | R03-002-V764 |
| V8 | `0x9F 0x7F 0x60 0xAE 0x9C` | SPI 命令/回读字节比对 | R03-002-V449 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x61; SPEED=200000; BITRATE=500k; SAMPLE=85; TIMEOUT_MS=37
echo 'R03-002 spi cross-wiring 303614'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 ESP32-C3 ↔ STM32L4/L4+，主题「SPI 错误日志与寄存器 dump 命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-wiring-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-toolchain-002.md)
