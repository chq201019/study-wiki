---
title: "跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 跨平台移植指南+验证清单工具链命令速查表：云台/OTA 发布（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：工具链命令（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **云台/OTA 发布**：命令 `OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区`；适用/版本：各平台 OTA 工具；说明：升级失败恢复；密钥管理；版本兼容。
2. **Linux 部署** — 执行 `scp app user@host:/home/user/ && ssh user@host './app'`（OpenSSH 9.x）；操作要点：架构/libc；systemd；权限/组；执行前确认端口/目标/权限与环境变量。
3. **反汇编/尺寸**：`arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm`；版本边界：GNU Arm Embedded 13.x；备注：各平台前缀不同；查 Flash/RAM/崩溃 PC；失败时先看首个 error/日志，不要反复盲目重试。
4. **内存/栈使用分析**：命令 `arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size`；适用/版本：各工具链；说明：Flash/RAM 余量/栈高水位；大库裁剪。
5. **日志系统** — 执行 `ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl`（各平台）；操作要点：日志级别/缓冲/中断安全；生产裁剪/脱敏；执行前确认端口/目标/权限与环境变量。
6. **STM32 构建/烧录**：`cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`；版本边界：STM32CubeIDE v1.19.x / CubeProgrammer v2.18+；备注：SWD/BOOT0/目标供电；RDP 解锁会擦除；失败时先看首个 error/日志，不要反复盲目重试。
7. **调试接口对比**：命令 `ESP32: UART/USB-JTAG；STM32: SWD；RP2040: SWD+BOOT ROM；nRF: SWD；AVR: ISP；8051: UART ISP；MSP430: SBW；Linux: SSH/UART`；适用/版本：各平台文档；说明：接线/电平/驱动/权限/目标供电；先共地再接信号。
8. **功耗测量** — 执行 `PPK2（nRF）/ EnergyTrace（MSP430）/ 外部 µA 表 + 隔离跳帽 / 电流探针`（仪器）；操作要点：断开调试器/LED；不同模式平均/峰值电流；执行前确认端口/目标/权限与环境变量。
9. **版本控制/发布**：`git tag -a v1.0；生成 release notes；固件版本号写入镜像/查询命令`；版本边界：Git/各工具链；备注：源码/构建工具/配置可追溯到二进制；密钥不入库；失败时先看首个 error/日志，不要反复盲目重试。
10. **网络抓包**：命令 `tcpdump/wireshark；mosquitto_sub/MQTT 调试`；适用/版本：Linux/工具；说明：无线路由器抓包；TLS 解密密钥；配网/证书。
11. **STM32 构建/烧录** — 执行 `cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst`（STM32CubeIDE v1.19.x / CubeProgrammer v2.18+）；操作要点：SWD 接线/BOOT0/目标供电；HAL/LL/链接脚本；执行前确认端口/目标/权限与环境变量。
12. **擦除/恢复**：`esptool erase_flash / STM32_Programmer_CLI -e all / nrfjprog --recover / picotool erase / 8051 STC-ISP 冷启动`；版本边界：各平台官方工具；备注：保留恢复路径（BOOT/BOOT0/APPROTECT/熔丝/ISP）；量产前演练救砖；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 云台/OTA 发布 | OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区 | 各平台 OTA 工具 | 升级失败恢复；密钥管理；版本兼容 |
| Linux 部署 | scp app user@host:/home/user/ && ssh user@host './app' | OpenSSH 9.x | 架构/libc；systemd；权限/组 |
| 反汇编/尺寸 | arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm | GNU Arm Embedded 13.x | 各平台前缀不同；查 Flash/RAM/崩溃 PC |
| 内存/栈使用分析 | arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size | 各工具链 | Flash/RAM 余量/栈高水位；大库裁剪 |
| 日志系统 | ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl | 各平台 | 日志级别/缓冲/中断安全；生产裁剪/脱敏 |
| STM32 构建/烧录 | cmake --build build && STM32_Programmer_CLI -c port=SWD -w build/app.hex -v -rst | STM32CubeIDE v1.19.x / CubeProgrammer v2.18+ | SWD/BOOT0/目标供电；RDP 解锁会擦除 |

## 命令 / 代码片段

```bash
# 跨平台移植指南+验证清单 常用命令片段（按本表顺序执行）
# 云台/OTA 发布 | 各平台 OTA 工具
OTA 包签名/版本/灰度；DFU 包与回滚；A/B 分区
# Linux 部署 | OpenSSH 9.x
scp app user@host:/home/user/ && ssh user@host './app'
# 反汇编/尺寸 | GNU Arm Embedded 13.x
arm-none-eabi-size build/app.elf && arm-none-eabi-objdump -d build/app.elf > app.asm
# 内存/栈使用分析 | 各工具链
arm-none-eabi-size/.map；ESP-IDF idf.py size；Keil .map；msp430-elf-size
# 日志系统 | 各平台
ESP_LOG/idf.py monitor；RTT Viewer；Zephyr LOG；printf/UART；journalctl
```

## 使用与核验建议

用于跨平台移植指南+验证清单项目评审时，可按「云台/OTA 发布」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：升级失败恢复；密钥管理；版本兼容。
- 边界条件：架构/libc；systemd；权限/组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「云台/OTA 发布」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「云台/OTA 发布」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-cross-porting-toolchain-005](./r01-cross-porting-toolchain-005.md)

---

**上一篇**：[跨平台移植指南+验证清单移植/验证速查表：从 MSP430G2 LaunchPad 迁到 ST](./r01-cross-porting-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单工具链命令速查表：版本固定/CI（ESP32 ↔ STM32 / RP](./r01-cross-porting-toolchain-002.md)
