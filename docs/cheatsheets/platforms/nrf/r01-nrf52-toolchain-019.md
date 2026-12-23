---
title: "nRF52 工具链命令速查表：构建（board target）（nRF52-DK (PCA10040)）"
description: "nRF52 工具链命令速查表：构建（board target）；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52-DK (PCA10040) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52 工具链命令速查表：构建（board target）（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建（board target）**：命令 `west build -b nrf52840dk/nrf52840 --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
2. **网络核构建（nRF5340）** — 执行 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`（nRF Connect SDK v3.0.x）；操作要点：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置；执行前确认端口/目标/权限与环境变量。
3. **环境检查**：`west --version && nrfutil version && arm-none-eabi-gcc --version`；版本边界：nRF Connect SDK v3.0.x / nRF Util 8.x；备注：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；失败时先看首个 error/日志，不要反复盲目重试。
4. **烧录**：命令 `west flash -d build --erase`；适用/版本：nRF Connect SDK v3.0.x；说明：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突。
5. **Kconfig 片段导出** — 执行 `west build -t savedefconfig -d build`（nRF Connect SDK v3.0.x）；操作要点：导出最小 defconfig；便于评审/版本控制；执行前确认端口/目标/权限与环境变量。
6. **RTT 日志**：`JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`；版本边界：SEGGER J-Link 8.x；备注：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接；失败时先看首个 error/日志，不要反复盲目重试。
7. **nrfjprog 烧录校验**：命令 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；适用/版本：nrfjprog 10.x；说明：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址。
8. **运行/复位/RTT** — 执行 `west build -t run -d build`（nRF Connect SDK v3.0.x）；操作要点：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；执行前确认端口/目标/权限与环境变量。
9. **probe-rs 运行**：`probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`；版本边界：probe-rs 0.26+；备注：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；失败时先看首个 error/日志，不要反复盲目重试。
10. **系统/工具链清理**：命令 `west build -t clean && west build -t pristine`；适用/版本：nRF Connect SDK v3.0.x；说明：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree。
11. **板卡列表** — 执行 `west boards | grep -i nrf`（nRF Connect SDK v3.0.x）；操作要点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；执行前确认端口/目标/权限与环境变量。
12. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 构建（board target） | west build -b nrf52840dk/nrf52840 --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| 网络核构建（nRF5340） | west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf | nRF Connect SDK v3.0.x | 应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置 |
| 环境检查 | west --version && nrfutil version && arm-none-eabi-gcc --version | nRF Connect SDK v3.0.x / nRF Util 8.x | NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理 |
| 烧录 | west flash -d build --erase | nRF Connect SDK v3.0.x | 光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突 |
| Kconfig 片段导出 | west build -t savedefconfig -d build | nRF Connect SDK v3.0.x | 导出最小 defconfig；便于评审/版本控制 |
| RTT 日志 | JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000 | SEGGER J-Link 8.x | RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf52840dk/nrf52840 --pristine app
# 网络核构建（nRF5340） | nRF Connect SDK v3.0.x
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
# 环境检查 | nRF Connect SDK v3.0.x / nRF Util 8.x
west --version && nrfutil version && arm-none-eabi-gcc --version
# 烧录 | nRF Connect SDK v3.0.x
west flash -d build --erase
# Kconfig 片段导出 | nRF Connect SDK v3.0.x
west build -t savedefconfig -d build
```

## 使用与核验建议

把本表当作 nRF52 的「构建（board target）」检查单：硬件上先查 nRF52-DK (PCA10040) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
- 边界条件：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「构建（board target）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「构建（board target）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-004](./r01-nrf52-toolchain-004.md)

---

**上一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52840 Dongle (PCA100](./r01-nrf52-toolchain-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：初始化 NCS 工作区（nRF52832 / nRF52810](./r01-nrf52-toolchain-020.md)
