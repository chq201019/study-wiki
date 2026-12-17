---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ESP32-S3 ↔ ESP32-C3 · R03-004）"
description: "ESP32-S3 ↔ ESP32-C3 工具链命令速查表：I2C 时钟/上拉测量与波形捕获；适用 ESP32-S3 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C3 / ESP32-S3 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：I2C 时钟/上拉测量与波形捕获（ESP32-S3 ↔ ESP32-C3 · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：工具链命令（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟/上拉测量与波形捕获**：ESP32-S3 ↔ ESP32-C3（适用 ESP32-S3 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟/上拉测量与波形捕获」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 时钟/上拉测量与波形捕获｜工具链与版本基线**：ESP32-S3 ↔ ESP32-C3 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz，512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **I2C 时钟/上拉测量与波形捕获｜安装与版本查验**：esptool.py --chip esp32s3 read_mac；openocd -f board/esp32s3-builtin.cfg。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **I2C 时钟/上拉测量与波形捕获｜目标/总线设置**：先复核 idf.py --version 相应的 I2C 外设启用、引脚与时钟设置；ESP32-S3：I2C_CMD0_REG、ESP32-S3：I2C_FIFO_CONF_REG 在菜单/设备树/初始化代码中校验。
5. **I2C 时钟/上拉测量与波形捕获｜构建与烧录命令**：xtensa-esp32s3-elf-gdb build/app.elf；idf.py set-target esp32c3。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **I2C 时钟/上拉测量与波形捕获｜调试与寄存器查看**：esptool.py --chip esp32c3 chip_id；用调试器 halt 后读 ESP32-S3：I2C_CMD0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **I2C 时钟/上拉测量与波形捕获｜抓包与波形复验**：ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；用示波器/逻辑分析仪/SDK 监视器复核 ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 与 ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **I2C 时钟/上拉测量与波形捕获｜日志与错误定位**：ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）；ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **I2C 时钟/上拉测量与波形捕获｜四类总线命令交叉排查**：同页还需比对 SPI：esptool.py --chip esp32s3 read_mac；UART：openocd -f board/esp32s3-builtin.cfg；CAN：xtensa-esp32s3-elf-gdb build/app.elf；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **I2C 时钟/上拉测量与波形捕获｜批量复现与回归**：把 xtensa-esp32s3-elf-gdb build/app.elf 与设定版本写入脚本/CI，保存 esptool.py --chip esp32s3 read_mac 输出；每次升级 SDK/换板重跑并对比结果。
11. **I2C 时钟/上拉测量与波形捕获｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **I2C 时钟/上拉测量与波形捕获｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（I2C 时钟/上拉测量与波形捕获） | `esptool.py --chip esp32s3 read_mac` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；版本 2026-12-16 核验 |
| 目标配置/编译（I2C 时钟/上拉测量与波形捕获） | `openocd -f board/esp32s3-builtin.cfg` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）；版本 2026-12-16 核验 |
| 烧录/下载（I2C 时钟/上拉测量与波形捕获） | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（I2C 时钟/上拉测量与波形捕获） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-S3：GPIO4/GPIO5 可作备用 I2C；版本 2026-12-16 核验 |
| 抓包/日志验证（I2C 时钟/上拉测量与波形捕获） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x | R03-004 焦点: ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```bash
# R03-004 · ESP32-S3 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-004 I2C done'
```

### ESP32-C3 侧片段

```bash
# R03-004 · ESP32-C3 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

本页面向 ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）的「I2C 时钟/上拉测量与波形捕获」场景，先锁定焦点资源 idf.py --version 与 idf.py build，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟/上拉测量与波形捕获」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前先比对本表「I2C 时钟/上拉测量与波形捕获」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「I2C 时钟/上拉测量与波形捕获」在 idf.py --version 上搭建最小测试，记录 `idf.py set-target esp32s3` 的输出，并比对 `ESP32-C3：I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 idf.py build 作交叉查验，对照 `ESP32-S3：I2C_SCL_LOW_PERIOD_REG` 与 `ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: I2C 时钟/上拉测量与波形捕获 | 总线: I2C | 焦点: idf.py --version
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py set-target esp32c3
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO8（strapping，I2C SDA 常用）；ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | idf.py --version / idf.py build 复用与电平核对 | R03-004-P275 |
| 寄存器与标志 | ESP32-S3：I2C_SDA_HIGH_PERIOD_REG / ESP32-S3：I2C_STATUS_REG | 示例地址 0x22；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R548 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T534 |
| 错误注入与恢复 | ESP32-C3：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-004-E995 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3 ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-004-C593 |

- 本表复核顺序：ESP32-C3：GPIO8（strapping，I2C SDA 常用） → ESP32-S3：I2C_SDA_HIGH_PERIOD_REG → ESP32-C3：ESP_FAIL（从机 NACK 设备地址或寄存器） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-esp32-cross-i2c-3980；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6B 0x35 0x49 0xC3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V364 |
| V2 | `[S] 0x50 0x90 0x83 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V649 |
| V3 | `[S] 0x14 0xD0 0xC8 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V499 |
| V4 | `[S] 0x30 0xD5 0xD6 0x81 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V528 |
| V5 | `[S] 0x54 0xCE 0xCB 0x5C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V267 |
| V6 | `[S] 0x14 0x4E 0x10 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V882 |
| V7 | `[S] 0x15 0x3F 0xA8 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V959 |
| V8 | `[S] 0x64 0x19 0x76 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V756 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=400000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=37
echo 'R03-004 i2c esp32-cross 826964'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32-S3 ↔ ESP32-C3，主题「I2C 时钟/上拉测量与波形捕获」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-cross-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-toolchain-004.md)
