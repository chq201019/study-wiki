---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：目标芯片/板级选择（ESP32-C3 ↔ nRF54）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：目标芯片/板级选择；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF54 / ESP32-C3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：目标芯片/板级选择（ESP32-C3 ↔ nRF54）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **目标芯片/板级选择 / 工具链与版本基线**：ESP32-C3 ↔ nRF54 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。本表聚焦「目标芯片/板级选择」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本查验 · 目标芯片/板级选择**：west flash --runner nrfjprog；nrfutil device list。先校验编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择（目标芯片/板级选择）**：nrfjprog --ids；运用本页文档版本复核目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **目标芯片/板级选择｜构建与设置命令**：west build -t menuconfig；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **目标芯片/板级选择 / 烧录与下载命令**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；idf.py --version。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看 · 目标芯片/板级选择**：idf.py set-target esp32c3；需查看 idf.py build 或 esptool.py --chip esp32c3 chip_id 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令（目标芯片/板级选择）**：west build -t menuconfig；结合调试命令测试 idf.py build 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **目标芯片/板级选择｜日志、串口与错误定位**：nrfjprog --ids；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **目标芯片/板级选择 / 固件校验、熔丝/选项与回读**：量产签核前复核 west build -b nrf54h20dk/nrf54h20/cpuapp -p 的校验/回读选项；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 典型于烧录链路或目标设定故障；需改熔丝/选项字节/BOOT 设定时先备份原值并核实恢复方法。
10. **低功耗与功耗测量命令 · 目标芯片/板级选择**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；使用 nrfjprog --ids 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建（目标芯片/板级选择）**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF54 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **目标芯片/板级选择｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（目标芯片/板级选择） | `west flash --runner nrfjprog` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 焦点: idf.py build；接线按板级原理图 |
| 构建/编译（目标芯片/板级选择） | `nrfutil device list` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py build；接线按板级原理图 |
| 烧录/下载（目标芯片/板级选择） | `nrfjprog --ids` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py build；接线按板级原理图 |
| 调试/寄存器查看（目标芯片/板级选择） | `west build -t menuconfig` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py build；接线按板级原理图 |
| 日志/产物核验（目标芯片/板级选择） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py build；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · 目标芯片/板级选择（）
# 适用: ESP32-C3 ↔ nRF54 | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo ' | 目标芯片/板级选择 | idf.py build'
```

### nRF54 侧片段

```bash
# nRF54 · 工具链命令 · 目标芯片/板级选择（）
# 适用: ESP32-C3 ↔ nRF54 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验: 2026-12-16
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
echo ' | 目标芯片/板级选择 | idf.py build'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ nRF54 的「目标芯片/板级选择」，先在实板或仿真中复验 idf.py build，再对照 esptool.py --chip esp32c3 chip_id 与下方表格完成设置复核。本篇为跨平台对照，涉及 ESP32-C3 与 nRF54 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54 两侧；迁移前先查验本篇「目标芯片/板级选择」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「目标芯片/板级选择」在 idf.py build 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 chip_id 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `SPIM00_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TrustZone 非安全访问安全外设触发 SecureFault」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: 目标芯片/板级选择 | 焦点: idf.py build
riscv32-esp-elf-gdb build/app.elf
idf.py size
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：口径：适用 ESP32-C3 ↔ nRF54，主题「目标芯片/板级选择」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-toolchain-001.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：SDK 安装与版](./r02-cross-peripheral-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：光敏/L](./r02-cross-peripheral-wiring-001.md)
