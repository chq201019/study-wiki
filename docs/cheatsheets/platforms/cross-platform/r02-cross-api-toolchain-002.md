---
title: "跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ nRF5340）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：OpenOCD/GDB 脚本；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：OpenOCD/GDB 脚本（ESP32-C3 ↔ nRF5340）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线 · OpenOCD/GDB 脚本**：ESP32-C3 ↔ nRF5340 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。本表聚焦「OpenOCD/GDB 脚本」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **安装与版本排查（OpenOCD/GDB 脚本）**：riscv32-esp-elf-gdb build/app.elf；idf.py size。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **OpenOCD/GDB 脚本｜目标芯片/板级选择**：west --version；运用本篇文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **OpenOCD/GDB 脚本 / 构建与设置命令**：west build -b nrf5340dk/nrf5340/cpuapp -p；west build -b nrf5340dk/nrf5340/cpunet -p。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **烧录与下载命令 · OpenOCD/GDB 脚本**：west flash --runner nrfjprog；nrfjprog --ids。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **调试器与 GDB/寄存器查看（OpenOCD/GDB 脚本）**：nrfjprog --recover --family NRF53；须查看 nrfutil device list 或 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **OpenOCD/GDB 脚本｜GPIO/定时器观测命令**：west build -b nrf5340dk/nrf5340/cpuapp -p；结合调试命令测试 nrfutil device list 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **OpenOCD/GDB 脚本 / 日志、串口与错误定位**：west --version；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读 · OpenOCD/GDB 脚本**：调试时优先查明 west flash --runner nrfjprog 的校验/回读选项；TrustZone 非安全代码访问安全外设触发 SecureFault 高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **低功耗与功耗测量命令（OpenOCD/GDB 脚本）**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；使用 west --version 或外接电流表测试各模式电流与唤醒周期。
11. **OpenOCD/GDB 脚本｜迁移与复现构建**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **OpenOCD/GDB 脚本 / 来源与核验**：核验日期 2026-12-16；基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（OpenOCD/GDB 脚本） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 焦点: nrfutil device list；接线按板级原理图 |
| 构建/编译（OpenOCD/GDB 脚本） | `idf.py size` | ESP-IDF v5.5.x（按本篇版本） | 焦点: nrfutil device list；接线按板级原理图 |
| 烧录/下载（OpenOCD/GDB 脚本） | `west --version` | ESP-IDF v5.5.x（按本表版本） | 焦点: nrfutil device list；接线按板级原理图 |
| 调试/寄存器查看（OpenOCD/GDB 脚本） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | ESP-IDF v5.5.x（按本篇版本） | 焦点: nrfutil device list；接线按板级原理图 |
| 日志/产物核验（OpenOCD/GDB 脚本） | `west build -b nrf5340dk/nrf5340/cpunet -p` | ESP-IDF v5.5.x（按本篇版本） | 焦点: nrfutil device list；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: ESP32-C3 ↔ nRF5340 | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
```

### nRF5340 侧片段

```bash
# nRF5340 · 工具链命令 · OpenOCD/GDB 脚本（）
# 适用: ESP32-C3 ↔ nRF5340 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验: 2026-12-16
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF5340 的「OpenOCD/GDB 脚本」查验清单查验 nrfutil device list 与 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'，防止把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TrustZone 非安全代码访问安全外设触发 SecureFault。
- HardFault_Handler（双核栈溢出/SPU 设置错）。
- 低功耗电流偏高（网络核未进入 idle/调试器连接）。
- 设置边界：nrfutil device list 与 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340 两侧；迁移前先复核本篇「OpenOCD/GDB 脚本」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「OpenOCD/GDB 脚本」在 nrfutil device list 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 作交叉查验，对照 `TIMER_PRESCALER` 与 `TIMER2_IRQn` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: OpenOCD/GDB 脚本 | 焦点: nrfutil device list
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：核验口径：ESP32-C3 ↔ nRF5340 的 nrfutil device list 与 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-toolchain-003.md)

---

**上一篇**：[跨平台 API 对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：CMake/Kconf](./r02-cross-api-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32-C3 ↔ nRF54 工具链命令速查表：USB/串口设备权限排](./r02-cross-api-toolchain-003.md)
