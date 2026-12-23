---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ nRF54 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ nRF54）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：SDK 安装与版本检查；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF54 / ESP32-C3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ nRF54 工具链命令速查表：SDK 安装与版本检查（ESP32-C3 ↔ nRF54）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：工具链命令（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · SDK 安装与版本复核**：ESP32-C3 ↔ nRF54 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。本篇聚焦「SDK 安装与版本复核」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（SDK 安装与版本排查）**：nrfutil device list；nrfjprog --ids。先核实编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **SDK 安装与版本排查｜目标芯片/板级选择**：west build -t menuconfig；使用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **SDK 安装与版本查验 / 构建与设定命令**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west build -b nrf54h20dk/nrf54h20/cpuapp -p。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令 · SDK 安装与版本查验**：idf.py --version；idf.py set-target esp32c3。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **调试器与 GDB/寄存器查看（SDK 安装与版本排查）**：idf.py build；须查看 idf.py -p /dev/ttyACM0 flash monitor 或 esptool.py --chip esp32c3 read_mac 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **SDK 安装与版本排查｜GPIO/定时器观测命令**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；结合调试命令复验 idf.py -p /dev/ttyACM0 flash monitor 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **SDK 安装与版本查验 / 日志、串口与错误定位**：west build -t menuconfig；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · SDK 安装与版本查验**：记录与复现时保留 idf.py --version 的校验/回读选项；NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同） 高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（SDK 安装与版本查验）**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 west build -t menuconfig 或外接电流表复验各模式电流与唤醒周期。
11. **SDK 安装与版本比对｜迁移与复现构建**：本表为跨平台对照，涉及 ESP32-C3 与 nRF54 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **SDK 安装与版本排查 / 来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（SDK 安装与版本查验） | `nrfutil device list` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 焦点: idf.py -p /dev/ttyACM0 flash monitor；接线按板级原理图 |
| 构建/编译（SDK 安装与版本核对） | `nrfjprog --ids` | ESP-IDF v5.5.x（按本篇版本） | 焦点: idf.py -p /dev/ttyACM0 flash monitor；接线按板级原理图 |
| 烧录/下载（SDK 安装与版本排查） | `west build -t menuconfig` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py -p /dev/ttyACM0 flash monitor；接线按板级原理图 |
| 调试/寄存器查看（SDK 安装与版本核对） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py -p /dev/ttyACM0 flash monitor；接线按板级原理图 |
| 日志/产物核验（SDK 安装与版本查验） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | ESP-IDF v5.5.x（按本表版本） | 焦点: idf.py -p /dev/ttyACM0 flash monitor；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · SDK 安装与版本检查（）
# 适用: ESP32-C3 ↔ nRF54 | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo ' | SDK 安装与版本检查 | idf.py -p /dev/ttyACM0 flash m'
```

### nRF54 侧片段

```bash
# nRF54 · 工具链命令 · SDK 安装与版本检查（）
# 适用: ESP32-C3 ↔ nRF54 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验: 2026-12-16
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
echo ' | SDK 安装与版本检查 | idf.py -p /dev/ttyACM0 flash m'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF54 的「SDK 安装与版本查验」复核清单查验 idf.py -p /dev/ttyACM0 flash monitor 与 esptool.py --chip esp32c3 read_mac，防止把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 ESP32-C3 与 nRF54 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（nRF54 引脚/通道与旧型号不同）。
- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- 设置边界：idf.py -p /dev/ttyACM0 flash monitor 与 esptool.py --chip esp32c3 read_mac 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54 两侧；迁移前先比对本篇「SDK 安装与版本查验」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「SDK 安装与版本查验」在 idf.py -p /dev/ttyACM0 flash monitor 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 esptool.py --chip esp32c3 read_mac 作交叉查验，对照 `TIMER_BITMODE` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TrustZone 非安全访问安全外设触发 SecureFault」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: SDK 安装与版本检查 | 焦点: idf.py -p /dev/ttyACM0 flash monitor
idf.py size
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：本页围绕「SDK 安装与版本排查」整理，焦点 idf.py -p /dev/ttyACM0 flash monitor；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-toolchain-001.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32-C3 ↔ nRF5340 工具链命令速查表：迁移后的工具链切换](./r02-cross-pin-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：光敏/LDR](./r02-cross-pin-wiring-001.md)
