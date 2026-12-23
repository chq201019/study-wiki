---
title: "nRF52 工具链命令速查表：Kconfig 片段导出（nRF52840 Dongle (PCA10059)）"
description: "nRF52 工具链命令速查表：Kconfig 片段导出；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 工具链命令速查表：Kconfig 片段导出（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Kconfig 片段导出**：命令 `west build -t savedefconfig -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：导出最小 defconfig；便于评审/版本控制。
2. **初始化 NCS 工作区** — 执行 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`（nRF Connect SDK v3.0.x）；操作要点：需要网络与足够磁盘；`west zephyr-export`；工具链路径；执行前确认端口/目标/权限与环境变量。
3. **DFU 包生成**：`nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip`；版本边界：nrfutil 8.x / MCUboot key；备注：私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
5. **系统/工具链清理** — 执行 `west build -t clean && west build -t pristine`（nRF Connect SDK v3.0.x）；操作要点：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree；执行前确认端口/目标/权限与环境变量。
6. **nrfjprog 烧录校验**：`nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；版本边界：nrfjprog 10.x；备注：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；失败时先看首个 error/日志，不要反复盲目重试。
7. **构建（board target）**：命令 `west build -b nrf52840dk/nrf52840 --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
8. **烧录** — 执行 `west flash -d build --erase`（nRF Connect SDK v3.0.x）；操作要点：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；执行前确认端口/目标/权限与环境变量。
9. **板卡列表**：`west boards | grep -i nrf`；版本边界：nRF Connect SDK v3.0.x；备注：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；失败时先看首个 error/日志，不要反复盲目重试。
10. **看门狗/复位原因**：命令 `nrfjprog --readregs --family NRF52 | head`；适用/版本：nrfjprog 10.x；说明：读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同。
11. **功耗测量/PPK2** — 执行 `nrfutil ppk2 --port /dev/ttyACM0 measure`（nRF Power Profiler Kit II / nRF Connect for Desktop）；操作要点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；执行前确认端口/目标/权限与环境变量。
12. **环境检查**：`west --version && nrfutil version && arm-none-eabi-gcc --version`；版本边界：nRF Connect SDK v3.0.x / nRF Util 8.x；备注：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Kconfig 片段导出 | west build -t savedefconfig -d build | nRF Connect SDK v3.0.x | 导出最小 defconfig；便于评审/版本控制 |
| 初始化 NCS 工作区 | west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update | nRF Connect SDK v3.0.x | 需要网络与足够磁盘；'west zephyr-export'；工具链路径 |
| DFU 包生成 | nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip | nrfutil 8.x / MCUboot key | 私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同 |
| 调试 | west debug -d build | nRF Connect SDK v3.0.x | 启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助 |
| 系统/工具链清理 | west build -t clean && west build -t pristine | nRF Connect SDK v3.0.x | 配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree |
| nrfjprog 烧录校验 | nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52 | nrfjprog 10.x | merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# Kconfig 片段导出 | nRF Connect SDK v3.0.x
west build -t savedefconfig -d build
# 初始化 NCS 工作区 | nRF Connect SDK v3.0.x
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# DFU 包生成 | nrfutil 8.x / MCUboot key
nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip
# 调试 | nRF Connect SDK v3.0.x
west debug -d build
# 系统/工具链清理 | nRF Connect SDK v3.0.x
west build -t clean && west build -t pristine
```

## 使用与核验建议

本表用于 nRF52 的「Kconfig 片段导出」核对：先确认供电/共地与 nRF52840 Dongle (PCA10059) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：导出最小 defconfig；便于评审/版本控制。
- 边界条件：需要网络与足够磁盘；`west zephyr-export`；工具链路径。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「Kconfig 片段导出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Kconfig 片段导出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-006](./r01-nrf52-toolchain-006.md)

---

**上一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52840-DK (PCA10056)](./r01-nrf52-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：nrfjprog 擦除（nRF52-DK (PCA10040)](./r01-nrf52-toolchain-011.md)
