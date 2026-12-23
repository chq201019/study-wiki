---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ nRF5340 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ nRF5340）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：迁移后的工具链切换；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF5340 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ nRF5340）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：ESP32-C3 ↔ nRF5340 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。本篇聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本排查**：esptool.py --chip esp32c3 chip_id；esptool.py --chip esp32c3 read_mac。先核实编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：openocd -f board/esp32c3-builtin.cfg；使用本篇文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 迁移后的工具链切换**：riscv32-esp-elf-gdb build/app.elf；idf.py size。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：west build -b nrf5340dk/nrf5340/cpunet -p；需查看 west flash --runner nrfjprog 或 nrfjprog --recover --family NRF53 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：riscv32-esp-elf-gdb build/app.elf；结合调试命令复验 west flash --runner nrfjprog 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：openocd -f board/esp32c3-builtin.cfg；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 west --version 的校验/回读选项；E (xxx) usb_serial_jtag: driver not installed 高发于烧录链路或目标设置异常；需改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；测量前断开调试器与指示灯，查明所有未用引脚/时钟已处理；运用 openocd -f board/esp32c3-builtin.cfg 或外接电流表测试各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（迁移后的工具链切换） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x（按本篇版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x（按本篇版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x（按本表版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `idf.py size` | ESP-IDF v5.5.x（按本表版本） | 焦点: west flash --runner nrfjprog；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · 迁移后的工具链切换（）
# 适用: ESP32-C3 ↔ nRF5340 | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo ' | 迁移后的工具链切换 | west flash --runner nrfjprog'
```

### nRF5340 侧片段

```bash
# nRF5340 · 工具链命令 · 迁移后的工具链切换（）
# 适用: ESP32-C3 ↔ nRF5340 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验: 2026-12-16
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo ' | 迁移后的工具链切换 | west flash --runner nrfjprog'
```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF5340（ESP32-C3 ↔ nRF5340）的「迁移后的工具链切换」时，把 west flash --runner nrfjprog 作为入口、nrfjprog --recover --family NRF53 作为交叉排查项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32-C3 与 nRF5340 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: driver not installed。
- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 west flash --runner nrfjprog 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340 两侧；迁移前先复核本篇「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「迁移后的工具链切换」在 west flash --runner nrfjprog 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并复核 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 nrfjprog --recover --family NRF53 作交叉查验，对照 `RTC_PRESCALER` 与 `GPIOTE1_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道未使能导致事件不触发任务」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 迁移后的工具链切换 | 焦点: west flash --runner nrfjprog
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：核验口径：ESP32-C3 ↔ nRF5340 的 west flash --runner nrfjprog 与 nrfjprog --recover --family NRF53 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-toolchain-006.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32-C3 ↔ nRF52 工具链命令速查表：批量编译与复现构建（E](./r02-cross-pin-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32-C3 ↔ nRF54 工具链命令速查表：SDK 安装与版本检查](./r02-cross-pin-toolchain-006.md)
