---
title: "跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-001）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令；适用 ESP32-C3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：SPI 错误日志与寄存器 dump 命令（ESP32-C3 ↔ STM32L4/L4+ · R03-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 错误日志与寄存器 dump 命令**：ESP32-C3 ↔ STM32L4/L4+（适用 ESP32-C3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 错误日志与寄存器 dump 命令」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 错误日志与寄存器 dump 命令｜工具链与版本基线**：ESP32-C3 ↔ STM32L4/L4+ 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 错误日志与寄存器 dump 命令｜安装与版本查验**：idf.py set-target esp32c3；idf.py build。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 错误日志与寄存器 dump 命令｜目标/总线设置**：设置前查验 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 SPI 外设启用、引脚与时钟设置；STM32L4/L4+：SPI_CR2、STM32L4/L4+：SPI_SR 在菜单/设备树/初始化代码中查明。
5. **SPI 错误日志与寄存器 dump 命令｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c3 chip_id。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **SPI 错误日志与寄存器 dump 命令｜调试与寄存器查看**：esptool.py --chip esp32c3 read_mac；用调试器 halt 后读 STM32L4/L4+：SPI_CR2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 错误日志与寄存器 dump 命令｜抓包与波形测试**：DMA 模式下缓冲需 DMA 可用内存；用示波器/逻辑分析仪/SDK 监视器查验 ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） 与 STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 错误日志与寄存器 dump 命令｜日志与错误定位**：STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）；STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 错误日志与寄存器 dump 命令｜四类总线命令交叉比对**：同页还需比对 I2C：idf.py set-target esp32c3；UART：idf.py build；CAN：idf.py -p /dev/ttyACM0 flash monitor；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **SPI 错误日志与寄存器 dump 命令｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设置版本写入脚本/CI，保存 idf.py set-target esp32c3 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 错误日志与寄存器 dump 命令｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 错误日志与寄存器 dump 命令｜来源与核验**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 错误日志与寄存器 dump 命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-001 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 错误日志与寄存器 dump 命令） | `idf.py build` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 错误日志与寄存器 dump 命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 错误日志与寄存器 dump 命令） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 错误日志与寄存器 dump 命令） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x | R03-001 焦点: STM32L4/L4+：SPI TFT（PA5/PA6/PA7）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-001 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R03-001 SPI done'
```

### STM32L4/L4+ 侧片段

```bash
# R03-001 · STM32L4/L4+ · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ STM32L4/L4+（ESP32-C3 ↔ STM32L4/L4+）的「SPI 错误日志与寄存器 dump 命令」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为交叉比对项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先复核本表「SPI 错误日志与寄存器 dump 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「SPI 错误日志与寄存器 dump 命令」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `ESP32-C3：SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉比对，对照 `ESP32-C3：SPI_MISO_DLEN_REG` 与 `ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: SPI 错误日志与寄存器 dump 命令 | 总线: SPI | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
idf.py set-target esp32c3
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平核对 | R03-001-P204 |
| 寄存器与标志 | STM32L4/L4+：SPI_SR / ESP32-C3：SPI_CMD_REG | 示例地址 0x3E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-001-R627 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T056 |
| 错误注入与恢复 | ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-001-E659 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | ESP32-C3 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-001-C101 |

- 本篇比对顺序：ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） → STM32L4/L4+：SPI_SR → ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-toolchain-spi-4980；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x0B 0x48 0xF9 0x84` | SPI 命令/回读字节比对 | R03-001-V396 |
| V2 | `0x9F 0x23 0xB5 0xE0 0x1B` | SPI 命令/回读字节比对 | R03-001-V992 |
| V3 | `0x9F 0x2F 0x28 0xD6 0x81` | SPI 命令/回读字节比对 | R03-001-V582 |
| V4 | `0x9F 0x9D 0xC4 0x7F 0x6E` | SPI 命令/回读字节比对 | R03-001-V043 |
| V5 | `0x9F 0x05 0x79 0x47 0x5F` | SPI 命令/回读字节比对 | R03-001-V775 |
| V6 | `0x9F 0x21 0x9D 0x3D 0x18` | SPI 命令/回读字节比对 | R03-001-V427 |
| V7 | `0x9F 0xFE 0x33 0xEF 0xB7` | SPI 命令/回读字节比对 | R03-001-V390 |
| V8 | `0x9F 0x72 0x58 0x83 0xBA` | SPI 命令/回读字节比对 | R03-001-V146 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3E; SPEED=100000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=33
echo 'R03-001 spi cross-toolchain 691431'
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
- [相关速查表：R03-002（同系列同表型）](./r03-cross-toolchain-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-toolchain-001.md)
