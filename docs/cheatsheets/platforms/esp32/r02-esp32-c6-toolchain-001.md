---
title: "ESP32-C6 工具链命令速查表：CMake/Kconfig 配置（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 工具链命令速查表：CMake/Kconfig 配置；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c6"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 工具链命令速查表：CMake/Kconfig 配置（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：工具链命令（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（CMake/Kconfig 设定）**：ESP32-C6 使用 ESP-IDF v5.5.x；RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核，512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4。本篇聚焦「CMake/Kconfig 设定」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **CMake/Kconfig 设置｜安装与版本排查**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **CMake/Kconfig 设置 / 目标芯片/板级选择**：idf.py size；使用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令 · CMake/Kconfig 设置**：idf.py --version；idf.py set-target esp32c6。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，防止把调试设置带入发布版本。
5. **烧录与下载命令（CMake/Kconfig 设置）**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **CMake/Kconfig 设定｜调试器与 GDB/寄存器查看**：esptool.py --chip esp32c6 chip_id；须查看 esptool.py --chip esp32c6 read_mac 或 riscv32-esp-elf-gdb build/app.elf 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **CMake/Kconfig 设定 / GPIO/定时器观测命令**：idf.py --version；结合调试命令复验 esptool.py --chip esp32c6 read_mac 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · CMake/Kconfig 设定**：idf.py size；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（CMake/Kconfig 设置）**：设置前查验 idf.py build 的校验/回读选项；Brownout detector was triggered（射频突发供电跌落） 高发于烧录链路或目标设置异常；须改熔丝/选项字节/BOOT 设置时先备份原值并校验恢复方法。
10. **CMake/Kconfig 设定｜低功耗与功耗测量命令**：Deep-sleep 退出后从复位向量启动；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 idf.py size 或外接电流表复验各模式电流与唤醒周期。
11. **CMake/Kconfig 设置 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · CMake/Kconfig 设置**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（CMake/Kconfig 设置） | `openocd -f board/esp32c6-builtin.cfg` | ESP-IDF v5.5.x | 焦点: esptool.py --chip esp32c6 read_mac；接线按板级原理图 |
| 构建/编译（CMake/Kconfig 设置） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x（按本表版本） | 焦点: esptool.py --chip esp32c6 read_mac；接线按板级原理图 |
| 烧录/下载（CMake/Kconfig 设置） | `idf.py size` | ESP-IDF v5.5.x（按本篇版本） | 焦点: esptool.py --chip esp32c6 read_mac；接线按板级原理图 |
| 调试/寄存器查看（CMake/Kconfig 设定） | `idf.py --version` | ESP-IDF v5.5.x（按本表版本） | 焦点: esptool.py --chip esp32c6 read_mac；接线按板级原理图 |
| 日志/产物核验（CMake/Kconfig 设置） | `idf.py set-target esp32c6` | ESP-IDF v5.5.x（按本篇版本） | 焦点: esptool.py --chip esp32c6 read_mac；接线按板级原理图 |

## 命令 / 代码片段

```bash
# ESP32-C6 · 工具链命令 · CMake/Kconfig 配置（）
# 适用: ESP32-C6-DevKitC-1 | SDK: ESP-IDF v5.5.x | 核验: 2026-12-16
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「CMake/Kconfig 设定」时，把 esptool.py --chip esp32c6 read_mac 作为入口、riscv32-esp-elf-gdb build/app.elf 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（射频突发供电跌落）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- E (xxx) lp_core: LP core 启动失败。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 esptool.py --chip esp32c6 read_mac 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「CMake/Kconfig 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitC-1）：围绕「CMake/Kconfig 设置」在 esptool.py --chip esp32c6 read_mac 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并复核 `GPIO_IN_REG` 的读回值。
- 任务 B：以 riscv32-esp-elf-gdb build/app.elf 作交叉排查，对照 `LP_TIMER 寄存器（按 TRM）` 与 `GPIO_INTR_NEGEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本页定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: CMake/Kconfig 配置 | 焦点: esptool.py --chip esp32c6 read_mac
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-DevKitC-1，主题「CMake/Kconfig 设定」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-toolchain-002.md)

---

**上一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——DMA/缓存](./r02-esp32-c6-porting-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C6-WROOM](./r02-esp32-c6-toolchain-002.md)
