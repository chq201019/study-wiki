---
title: "nRF52 工具链命令速查表：nRF5 SDK（仅 nRF52 旧工程）（nRF52840 Dongle (PCA10059)）"
description: "nRF52 工具链命令速查表：nRF5 SDK（仅 nRF52 旧工程）；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle (PCA10059) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52 工具链命令速查表：nRF5 SDK（仅 nRF52 旧工程）（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nRF5 SDK（仅 nRF52 旧工程）**：命令 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`；适用/版本：nRF5 SDK v17.1.0；说明：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理。
2. **RTT 日志** — 执行 `JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`（SEGGER J-Link 8.x）；操作要点：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接；执行前确认端口/目标/权限与环境变量。
3. **nrfutil 设备信息**：`nrfutil device list --verbose`；版本边界：nrfutil 8.x；备注：列出 USB 调试器/芯片信息；nRF54/53 需新版工具；失败时先看首个 error/日志，不要反复盲目重试。
4. **板卡列表**：命令 `west boards | grep -i nrf`；适用/版本：nRF Connect SDK v3.0.x；说明：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）。
5. **初始化 NCS 工作区** — 执行 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`（nRF Connect SDK v3.0.x）；操作要点：需要网络与足够磁盘；`west zephyr-export`；工具链路径；执行前确认端口/目标/权限与环境变量。
6. **Kconfig 片段导出**：`west build -t savedefconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：导出最小 defconfig；便于评审/版本控制；失败时先看首个 error/日志，不要反复盲目重试。
7. **烧录**：命令 `west flash -d build --erase`；适用/版本：nRF Connect SDK v3.0.x；说明：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突。
8. **nrfutil 设备管理** — 执行 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`（nrfutil 8.x / nRF Util Device）；操作要点：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项；执行前确认端口/目标/权限与环境变量。
9. **功耗测量/PPK2**：`nrfutil ppk2 --port /dev/ttyACM0 measure`；版本边界：nRF Power Profiler Kit II / nRF Connect for Desktop；备注：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；失败时先看首个 error/日志，不要反复盲目重试。
10. **调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
11. **构建（board target）** — 执行 `west build -b nrf52840dk/nrf52840 --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
12. **J-Link 命令**：`JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；版本边界：SEGGER J-Link 8.x；备注：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nRF5 SDK（仅 nRF52 旧工程） | make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify | nRF5 SDK v17.1.0 | 旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理 |
| RTT 日志 | JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000 | SEGGER J-Link 8.x | RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接 |
| nrfutil 设备信息 | nrfutil device list --verbose | nrfutil 8.x | 列出 USB 调试器/芯片信息；nRF54/53 需新版工具 |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| 初始化 NCS 工作区 | west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update | nRF Connect SDK v3.0.x | 需要网络与足够磁盘；'west zephyr-export'；工具链路径 |
| Kconfig 片段导出 | west build -t savedefconfig -d build | nRF Connect SDK v3.0.x | 导出最小 defconfig；便于评审/版本控制 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# nRF5 SDK（仅 nRF52 旧工程） | nRF5 SDK v17.1.0
make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify
# RTT 日志 | SEGGER J-Link 8.x
JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000
# nrfutil 设备信息 | nrfutil 8.x
nrfutil device list --verbose
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
# 初始化 NCS 工作区 | nRF Connect SDK v3.0.x
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
```

## 使用与核验建议

本表用于 nRF52 的「nRF5 SDK（仅 nRF52 旧工程）」核对：先确认供电/共地与 nRF52840 Dongle (PCA10059) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理。
- 边界条件：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「nRF5 SDK（仅 nRF52 旧工程）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nRF5 SDK（仅 nRF52 旧工程）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-nrf52-toolchain-011](./r01-nrf52-toolchain-011.md)

---

**上一篇**：[nRF52 工具链命令速查表：板卡列表（nRF52840-DK (PCA10056)](./r01-nrf52-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：系统/工具链清理（nRF52-DK (PCA10040) · R0](./r01-nrf52-toolchain-003.md)
