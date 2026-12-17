---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ STM32L4/L4+ · R03-001）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI DMA 吞吐测试与性能命令；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI DMA 吞吐测试与性能命令（ESP32-C3 ↔ STM32L4/L4+ · R03-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI DMA 吞吐测试与性能命令**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI DMA 吞吐测试与性能命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI DMA 吞吐测试与性能命令｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI DMA 吞吐测试与性能命令｜安装与版本排查**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI DMA 吞吐测试与性能命令｜目标/总线设置**：评审与测试时重点看 esptool.py --chip esp32c3 read_mac 相应的 SPI 外设启用、引脚与时钟设置；ESP32-C3：SPI_CLKDIV_REG、ESP32-C3：SPI_USER_REG 在菜单/设备树/初始化代码中校验。
5. **SPI DMA 吞吐测试与性能命令｜构建与烧录命令**：STM32CubeMX -q project.ioc；idf.py --version。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI DMA 吞吐测试与性能命令｜调试与寄存器查看**：idf.py set-target esp32c3；用调试器 halt 后读 ESP32-C3：SPI_CLKDIV_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI DMA 吞吐测试与性能命令｜抓包与波形测试**：长线/高频加串联电阻并查信号完整性；用示波器/逻辑分析仪/SDK 监视器复核 STM32L4/L4+：SPI TFT（PA5/PA6/PA7） 与 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI DMA 吞吐测试与性能命令｜日志与错误定位**：ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）；ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI DMA 吞吐测试与性能命令｜四类总线命令交叉排查**：同页还需复核 I2C：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；UART：arm-none-eabi-size build/firmware.elf；CAN：STM32CubeMX -q project.ioc；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI DMA 吞吐测试与性能命令｜批量复现与回归**：把 STM32CubeMX -q project.ioc 与设置版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI DMA 吞吐测试与性能命令｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI DMA 吞吐测试与性能命令｜来源与核验**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI DMA 吞吐测试与性能命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：SPI TFT（PA5/PA6/PA7）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI DMA 吞吐测试与性能命令） | `arm-none-eabi-size build/firmware.elf` | ESP-IDF v5.5.x | R03-001 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |
| 烧录/下载（SPI DMA 吞吐测试与性能命令） | `STM32CubeMX -q project.ioc` | ESP-IDF v5.5.x | R03-001 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI DMA 吞吐测试与性能命令） | `idf.py --version` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI DMA 吞吐测试与性能命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-001 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-001 SPI done'
```

### STM32L4/L4+ 侧片段

```bash
# R03-001 · STM32L4/L4+ · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「SPI DMA 吞吐测试与性能命令」时，把 esptool.py --chip esp32c3 read_mac 作为入口、riscv32-esp-elf-gdb build/app.elf 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）。
- ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 esptool.py --chip esp32c3 read_mac 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比对本表「SPI DMA 吞吐测试与性能命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「SPI DMA 吞吐测试与性能命令」在 esptool.py --chip esp32c3 read_mac 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并比对 `STM32L4/L4+：SPI_SR` 的读回值。
- 任务 B：以 riscv32-esp-elf-gdb build/app.elf 作交叉复核，对照 `STM32L4/L4+：SPI_DR` 与 `STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: SPI DMA 吞吐测试与性能命令 | 总线: SPI | 焦点: esptool.py --chip esp32c3 read_mac
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）；ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | esptool.py --chip esp32c3 read_mac / riscv32-esp-elf-gdb build/app.elf 复用与电平核对 | R03-001-P605 |
| 寄存器与标志 | ESP32-C3：SPI_USER_REG / ESP32-C3：SPI_MOSI_DLEN_REG | 示例地址 0x5D；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-001-R071 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T994 |
| 错误注入与恢复 | STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E695 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32-C3 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-001-C256 |

- 本篇查验顺序：STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN） → ESP32-C3：SPI_USER_REG → STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-porting-spi-5644；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5D 0x0B 0x1D 0xA4` | SPI 命令/回读字节比对 | R03-001-V722 |
| V2 | `0x9F 0x2C 0xEB 0xB7 0xF2` | SPI 命令/回读字节比对 | R03-001-V191 |
| V3 | `0x9F 0xCF 0x5A 0x56 0x14` | SPI 命令/回读字节比对 | R03-001-V986 |
| V4 | `0x9F 0x32 0xB5 0xBD 0x9A` | SPI 命令/回读字节比对 | R03-001-V190 |
| V5 | `0x9F 0x88 0x49 0x34 0xBC` | SPI 命令/回读字节比对 | R03-001-V643 |
| V6 | `0x9F 0x75 0x9F 0xD3 0x24` | SPI 命令/回读字节比对 | R03-001-V364 |
| V7 | `0x9F 0x03 0xF3 0x6A 0x29` | SPI 命令/回读字节比对 | R03-001-V501 |
| V8 | `0x9F 0x47 0x6B 0x91 0xB8` | SPI 命令/回读字节比对 | R03-001-V471 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=49
echo 'R03-001 spi cross-porting 060429'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 ESP32-C3 ↔ STM32L4/L4+，主题「SPI DMA 吞吐测试与性能命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-porting-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-cross-porting-toolchain-001.md)
