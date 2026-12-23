---
title: "nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L05）"
description: "nRF54 工具链命令速查表：nrfutil 设备管理；适用 nRF54L05 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L05 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L05）

> **适用型号/版本**：nRF54（代表型号：nRF54L05）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L05（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nrfutil 设备管理**：命令 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`；适用/版本：nrfutil 8.x / nRF Util Device；说明：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项。
2. **OpenOCD** — 执行 `openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`（OpenOCD 0.12+）；操作要点：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；执行前确认端口/目标/权限与环境变量。
3. **nrfjprog 擦除**：`nrfjprog --eraseall -f NRF52`；版本边界：nRF Command Line Tools / nrfjprog 10.x；备注：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；失败时先看首个 error/日志，不要反复盲目重试。
4. **构建（board target）**：命令 `west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
5. **网络核构建（nRF5340）** — 执行 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`（nRF Connect SDK v3.0.x）；操作要点：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置；执行前确认端口/目标/权限与环境变量。
6. **Zephyr 环境导出**：`west zephyr-export && west topdir`；版本边界：Zephyr 4.x；备注：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；失败时先看首个 error/日志，不要反复盲目重试。
7. **初始化 NCS 工作区**：命令 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；适用/版本：nRF Connect SDK v3.0.x；说明：需要网络与足够磁盘；`west zephyr-export`；工具链路径。
8. **nrfjprog 烧录校验** — 执行 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`（nrfjprog 10.x）；操作要点：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；执行前确认端口/目标/权限与环境变量。
9. **nrfjprog 恢复**：`nrfjprog --recover -f NRF52`；版本边界：nrfjprog 10.x；备注：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；失败时先看首个 error/日志，不要反复盲目重试。
10. **nRF54 功耗测量**：命令 `nrfutil ppk2 measure --port /dev/ttyACM0`；适用/版本：PPK2 / nrfutil 8.x；说明：断开调试器供电；测睡眠/广播峰值；核对 PM 配置。
11. **检查 board target** — 执行 `west boards | grep nrf54`（nRF Connect SDK v3.0.x）；操作要点：确认 nrf54l15dk/nrf54l15/cpuapp 等准确名称；版本差异；执行前确认端口/目标/权限与环境变量。
12. **probe-rs 运行**：`probe-rs run --chip nRF54L15 build/zephyr/zephyr.elf`；版本边界：probe-rs 0.26+；备注：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nrfutil 设备管理 | nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES | nrfutil 8.x / nRF Util Device | 替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项 |
| OpenOCD | openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit" | OpenOCD 0.12+ | 不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| 构建（board target） | west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| 网络核构建（nRF5340） | west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf | nRF Connect SDK v3.0.x | 应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置 |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |

## 命令 / 代码片段

```bash
# nRF54 常用命令片段（按本表顺序执行）
# nrfutil 设备管理 | nrfutil 8.x / nRF Util Device
nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES
# OpenOCD | OpenOCD 0.12+
openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app
# 网络核构建（nRF5340） | nRF Connect SDK v3.0.x
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
```

## 使用与核验建议

本页聚焦 nRF54 的「nrfutil 设备管理」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF54L05 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项。
- 边界条件：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「nrfutil 设备管理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nrfutil 设备管理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- nRF54 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-nrf54-toolchain-001](./r01-nrf54-toolchain-001.md)

---

**上一篇**：[nRF54 工具链命令速查表：nrfjprog 恢复（nRF54L15）](./r01-nrf54-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：系统/工具链清理（nRF54H20）](./r01-nrf54-toolchain-004.md)
