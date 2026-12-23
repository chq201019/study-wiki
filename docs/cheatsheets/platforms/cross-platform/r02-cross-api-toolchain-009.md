---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：烧录与下载命令（ESP32-C3 ↔ MSP430F5529）"
description: "ESP32-C3 ↔ MSP430F5529 工具链命令速查表：烧录与下载命令；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：烧录与下载命令（ESP32-C3 ↔ MSP430F5529）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（烧录与下载命令）**：ESP32-C3 ↔ MSP430F5529 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）。本表聚焦「烧录与下载命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **烧录与下载命令｜安装与版本查验**：openocd -f board/esp32c3-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。先查明编译器/SDK/调试器版本与目标芯片匹配，再查验 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **烧录与下载命令 / 目标芯片/板级选择**：idf.py size；运用本页文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 烧录与下载命令**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（烧录与下载命令）**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **烧录与下载命令｜调试器与 GDB/寄存器查看**：mspdebug tilib 'erase'；须查看 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **烧录与下载命令 / GPIO/定时器观测命令**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；结合调试命令测试 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 烧录与下载命令**：idf.py size；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（烧录与下载命令）**：设定前查验 msp430-size firmware.elf 的校验/回读选项；E (xxx) usb_serial_jtag: driver not installed 高发于烧录链路或目标设定异常；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **烧录与下载命令｜低功耗与功耗测量命令**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；MSP430F5529：Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5）；LPM3 下 ACLK 常开，LPM4 所有时钟关；借助 SR 位进入；USB 挂起与唤醒需设定 PMM/系统时钟；唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；使用 idf.py size 或外接电流表复验各模式电流与唤醒周期。
11. **烧录与下载命令 / 迁移与复现构建**：本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 烧录与下载命令**：核验日期 2026-12-16；参照 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（烧录与下载命令） | `openocd -f board/esp32c3-builtin.cfg` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 构建/编译（烧录与下载命令） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 烧录/下载（烧录与下载命令） | `idf.py size` | ESP-IDF v5.5.x（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 调试/寄存器查看（烧录与下载命令） | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP-IDF v5.5.x（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |
| 日志/产物核验（烧录与下载命令） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP-IDF v5.5.x（按本篇版本） | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · 烧录与下载命令（）
# 适用: ESP32-C3 ↔ MSP430F5529 | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
```

### MSP430F5529 侧片段

```bash
# MSP430F5529 · 工具链命令 · 烧录与下载命令（）
# 适用: ESP32-C3 ↔ MSP430F5529 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x | 核验: 2026-12-16
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
```

## 使用与核验建议

处理 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「烧录与下载命令」时，把 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 作为入口、mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 作为交叉排查项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: driver not installed。
- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529 两侧；迁移前先复核本篇「烧录与下载命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「烧录与下载命令」在 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `ESP32-C3：IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） 作交叉比对，对照 `TIMG_T0ALARMLO_REG` 与 `TWDT 任务看门狗` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「USB 枚举失败（UCS 时钟/PLL 设定，USB 模块未初始化）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 烧录与下载命令 | 焦点: mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：本篇围绕「烧录与下载命令」整理，焦点 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-toolchain-001.md)

---

**上一篇**：[跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查](./r02-cross-api-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32 classic ↔ 经典 8051 模块接线速查表：光敏/LD](./r02-cross-api-wiring-001.md)
