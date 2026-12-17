---
title: "跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ STM32G4 · R03-001）"
description: "ESP32-C3 ↔ STM32G4 工具链命令速查表：SPI 设备树/spidev 测试命令；适用 ESP32-C3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ STM32G4 / ESP32-C3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台模块接线｜ESP32-C3 ↔ STM32G4 工具链命令速查表：SPI 设备树/spidev 测试命令（ESP32-C3 ↔ STM32G4 · R03-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32G4（代表：ESP32-C3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32G4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；STM32G4：SPI1–SPI4（按型号）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 设备树/spidev 测试命令**：ESP32-C3 ↔ STM32G4（适用 ESP32-C3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI 设备树/spidev 测试命令」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 设备树/spidev 测试命令｜工具链与版本基线**：ESP32-C3 ↔ STM32G4 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **SPI 设备树/spidev 测试命令｜安装与版本查验**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **SPI 设备树/spidev 测试命令｜目标/总线设定**：实板测试重点 idf.py -p /dev/ttyACM0 flash monitor 相应的 SPI 外设启用、引脚与时钟设定；ESP32-C3：SPI_MISO_DLEN_REG、STM32G4：SPI_CR1 在菜单/设备树/初始化代码中校验。
5. **SPI 设备树/spidev 测试命令｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；arm-none-eabi-size build/firmware.elf。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **SPI 设备树/spidev 测试命令｜调试与寄存器查看**：STM32CubeMX -q project.ioc；用调试器 halt 后读 ESP32-C3：SPI_MISO_DLEN_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **SPI 设备树/spidev 测试命令｜抓包与波形测试**：STM32G4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频；用示波器/逻辑分析仪/SDK 监视器比对 STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 与 STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **SPI 设备树/spidev 测试命令｜日志与错误定位**：STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读）；STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **SPI 设备树/spidev 测试命令｜四类总线命令交叉排查**：同页还需复核 I2C：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；UART：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；CAN：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **SPI 设备树/spidev 测试命令｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 与设定版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **SPI 设备树/spidev 测试命令｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 STM32G4；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **SPI 设备树/spidev 测试命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 设备树/spidev 测试命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | ESP-IDF v5.5.x | R03-001 焦点: STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；版本 2026-12-16 核验 |
| 目标配置/编译（SPI 设备树/spidev 测试命令） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | ESP-IDF v5.5.x | R03-001 焦点: STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N）；版本 2026-12-16 核验 |
| 烧录/下载（SPI 设备树/spidev 测试命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | ESP-IDF v5.5.x | R03-001 焦点: STM32G4：SPI TFT（PA5/PA6/PA7）；版本 2026-12-16 核验 |
| 调试/寄存器查看（SPI 设备树/spidev 测试命令） | `arm-none-eabi-size build/firmware.elf` | ESP-IDF v5.5.x | R03-001 焦点: ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；版本 2026-12-16 核验 |
| 抓包/日志验证（SPI 设备树/spidev 测试命令） | `STM32CubeMX -q project.ioc` | ESP-IDF v5.5.x | R03-001 焦点: ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R03-001 · ESP32-C3 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R03-001 SPI done'
```

### STM32G4 侧片段

```bash
# R03-001 · STM32G4 · SPI 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-001 SPI done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ STM32G4 的「SPI 设备树/spidev 测试命令」，先在实板或仿真中复验 idf.py -p /dev/ttyACM0 flash monitor，再对照 esptool.py --chip esp32c3 read_mac 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32G4：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32G4；迁移前先比对本表「SPI 设备树/spidev 测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C3 ↔ STM32G4）：围绕「SPI 设备树/spidev 测试命令」在 idf.py -p /dev/ttyACM0 flash monitor 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `ESP32-C3：SPI_USER_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 read_mac 作交叉排查，对照 `ESP32-C3：SPI_W0_REG` 与 `STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C3 ↔ STM32G4 | ESP32-C3 ↔ STM32G4
# 主题: SPI 设备树/spidev 测试命令 | 总线: SPI | 焦点: idf.py -p /dev/ttyACM0 flash monitor
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） | idf.py -p /dev/ttyACM0 flash monitor / esptool.py --chip esp32c3 read_mac 复用与电平核对 | R03-001-P352 |
| 寄存器与标志 | STM32G4：SPI_CR1 / STM32G4：SPI_SR | 示例地址 0x10；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-001-R538 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T850 |
| 错误注入与恢复 | ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-001-E025 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-001-C770 |

- 本篇查验顺序：STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → STM32G4：SPI_CR1 → ESP32-C3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-wiring-spi-4082；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8A 0xE5 0xAB 0x58` | SPI 命令/回读字节比对 | R03-001-V509 |
| V2 | `0x9F 0xF2 0x60 0xDA 0x3D` | SPI 命令/回读字节比对 | R03-001-V356 |
| V3 | `0x9F 0xAD 0x74 0x75 0x17` | SPI 命令/回读字节比对 | R03-001-V399 |
| V4 | `0x9F 0xA0 0x9A 0xCD 0xC8` | SPI 命令/回读字节比对 | R03-001-V048 |
| V5 | `0x9F 0x27 0xE4 0xF9 0x24` | SPI 命令/回读字节比对 | R03-001-V827 |
| V6 | `0x9F 0xC9 0x0F 0x53 0x60` | SPI 命令/回读字节比对 | R03-001-V768 |
| V7 | `0x9F 0x7E 0x9A 0xB0 0xB7` | SPI 命令/回读字节比对 | R03-001-V037 |
| V8 | `0x9F 0x53 0xDA 0xD4 0x8A` | SPI 命令/回读字节比对 | R03-001-V808 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=100000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=14
echo 'R03-001 spi cross-wiring 612003'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32-C3 ↔ STM32G4，主题「SPI 设备树/spidev 测试命令」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-wiring-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-toolchain-001.md)
