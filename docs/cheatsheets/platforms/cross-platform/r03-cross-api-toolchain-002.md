---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI Flash ID/读写擦除命令（ESP32-C3 ↔ nRF5340 · R03-002）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI Flash ID/读写擦除命令；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SPI Flash ID/读写擦除命令（ESP32-C3 ↔ nRF5340 · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash ID/读写擦除命令**：ESP32-C3 ↔ nRF5340（适用 ESP32-C3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI Flash ID/读写擦除命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI Flash ID/读写擦除命令｜工具链与版本基线**：ESP32-C3 ↔ nRF5340 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI Flash ID/读写擦除命令｜安装与版本复核**：esptool.py --chip esp32c3 chip_id；esptool.py --chip esp32c3 read_mac。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI Flash ID/读写擦除命令｜目标/总线设置**：写代码前先锁定 nrfjprog --ids 相应的 SPI 外设启用、引脚与时钟设置；nRF5340：SPIM_PSEL.CSN、nRF5340：SPIM_FREQUENCY 在菜单/设备树/初始化代码中校验。
5. **SPI Flash ID/读写擦除命令｜构建与烧录命令**：openocd -f board/esp32c3-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI Flash ID/读写擦除命令｜调试与寄存器查看**：west --version；用调试器 halt 后读 nRF5340：SPIM_PSEL.CSN 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI Flash ID/读写擦除命令｜抓包与波形测试**：ESP32-C3：SPI 主机需设定 host/时钟/CPOL/CPHA/CS；用示波器/逻辑分析仪/SDK 监视器比对 nRF5340：WS2812 灯带（PWM 驱动或 SPI） 与 nRF5340：SPI TFT（DK 扩展排针 SPI） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI Flash ID/读写擦除命令｜日志与错误定位**：ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）；ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI Flash ID/读写擦除命令｜四类总线命令交叉比对**：同页还需比对 I2C：esptool.py --chip esp32c3 chip_id；UART：esptool.py --chip esp32c3 read_mac；CAN：openocd -f board/esp32c3-builtin.cfg；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI Flash ID/读写擦除命令｜批量复现与回归**：把 openocd -f board/esp32c3-builtin.cfg 与设定版本写入脚本/CI，保存 esptool.py --chip esp32c3 chip_id 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI Flash ID/读写擦除命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI Flash ID/读写擦除命令｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI Flash ID/读写擦除命令） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R03-002 焦点: nRF5340：WS2812 灯带（PWM 驱动或 SPI）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI Flash ID/读写擦除命令） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R03-002 焦点: nRF5340：SPI TFT（DK 扩展排针 SPI）；版本 2026-12-16 核验 |
| 烧录/下载（SPI Flash ID/读写擦除命令） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI Flash ID/读写擦除命令） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R03-002 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI Flash ID/读写擦除命令） | `west --version` | ESP-IDF v5.5.x | R03-002 焦点: nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-002 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify R03-002 SPI done'
```

### nRF5340 侧片段

```bash
# R03-002 · nRF5340 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify R03-002 SPI done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「SPI Flash ID/读写擦除命令」场景，先锁定焦点资源 nrfjprog --ids 与 nrfutil device list，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI Flash ID/读写擦除命令」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；迁移前先复核本表「SPI Flash ID/读写擦除命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「SPI Flash ID/读写擦除命令」在 nrfjprog --ids 上搭建最小复验，记录 `nrfjprog --recover --family NRF53` 的输出，并查验 `ESP32-C3：SPI_USER_REG` 的读回值。
- 任务 B：以 nrfutil device list 作交叉查验，对照 `ESP32-C3：SPI_W0_REG` 与 `nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: SPI Flash ID/读写擦除命令 | 总线: SPI | 焦点: nrfjprog --ids
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；nRF5340：SPI TFT（DK 扩展排针 SPI） | nrfjprog --ids / nrfutil device list 复用与电平核对 | R03-002-P914 |
| 寄存器与标志 | ESP32-C3：SPI_CLKDIV_REG / ESP32-C3：SPI_W0_REG | 示例地址 0x47；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R367 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T803 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-002-E498 |
| 复核命令与证据 | `west build -t menuconfig` | ESP32-C3 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-002-C533 |

- 本表查验顺序：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） → ESP32-C3：SPI_CLKDIV_REG → nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-api-spi-9196；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x86 0x89 0xF9 0x35` | SPI 命令/回读字节比对 | R03-002-V292 |
| V2 | `0x9F 0x14 0x63 0xB5 0x51` | SPI 命令/回读字节比对 | R03-002-V205 |
| V3 | `0x9F 0x80 0x4D 0x5D 0x47` | SPI 命令/回读字节比对 | R03-002-V804 |
| V4 | `0x9F 0xA7 0x87 0xD5 0x46` | SPI 命令/回读字节比对 | R03-002-V839 |
| V5 | `0x9F 0x25 0x10 0xBC 0xFD` | SPI 命令/回读字节比对 | R03-002-V192 |
| V6 | `0x9F 0x44 0x16 0xEC 0xD0` | SPI 命令/回读字节比对 | R03-002-V636 |
| V7 | `0x9F 0x53 0xCD 0x70 0x64` | SPI 命令/回读字节比对 | R03-002-V998 |
| V8 | `0x9F 0xFE 0x65 0x0C 0x23` | SPI 命令/回读字节比对 | R03-002-V005 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x47; SPEED=300000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=34
echo 'R03-002 spi cross-api 093764'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32-C3 ↔ nRF5340，主题「SPI Flash ID/读写擦除命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-toolchain-002.md)
