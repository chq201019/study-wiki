---
title: "nRF52 工具链命令速查表：网络核构建（nRF5340）（nRF52840-DK (PCA10056)）"
description: "nRF52 工具链命令速查表：网络核构建（nRF5340）；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52 工具链命令速查表：网络核构建（nRF5340）（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **网络核构建（nRF5340）**：命令 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`；适用/版本：nRF Connect SDK v3.0.x；说明：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
2. **nrfjprog 擦除** — 执行 `nrfjprog --eraseall -f NRF52`（nRF Command Line Tools / nrfjprog 10.x）；操作要点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；执行前确认端口/目标/权限与环境变量。
3. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrfjprog 恢复**：命令 `nrfjprog --recover -f NRF52`；适用/版本：nrfjprog 10.x；说明：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
5. **板卡列表** — 执行 `west boards | grep -i nrf`（nRF Connect SDK v3.0.x）；操作要点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；执行前确认端口/目标/权限与环境变量。
6. **RTT 日志**：`JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`；版本边界：SEGGER J-Link 8.x；备注：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接；失败时先看首个 error/日志，不要反复盲目重试。
7. **初始化 NCS 工作区**：命令 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；适用/版本：nRF Connect SDK v3.0.x；说明：需要网络与足够磁盘；`west zephyr-export`；工具链路径。
8. **OTA/DFU 签名** — 执行 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`（nRF Connect SDK v3.0.x / imgtool）；操作要点：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；执行前确认端口/目标/权限与环境变量。
9. **Kconfig 片段导出**：`west build -t savedefconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：导出最小 defconfig；便于评审/版本控制；失败时先看首个 error/日志，不要反复盲目重试。
10. **J-Link 命令**：命令 `JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；适用/版本：SEGGER J-Link 8.x；说明：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
11. **nrfjprog 烧录校验** — 执行 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`（nrfjprog 10.x）；操作要点：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；执行前确认端口/目标/权限与环境变量。
12. **nRF5 SDK（仅 nRF52 旧工程）**：`make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`；版本边界：nRF5 SDK v17.1.0；备注：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 网络核构建（nRF5340） | west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf | nRF Connect SDK v3.0.x | 应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置 |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| 配置菜单 | west build -t menuconfig -d build | nRF Connect SDK v3.0.x | 配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| RTT 日志 | JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000 | SEGGER J-Link 8.x | RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# 网络核构建（nRF5340） | nRF Connect SDK v3.0.x
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
# 配置菜单 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build
# nrfjprog 恢复 | nrfjprog 10.x
nrfjprog --recover -f NRF52
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF52 的「网络核构建（nRF5340）」往往牵涉时钟、复用与电平三处约束，nRF52840-DK (PCA10056) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
- 边界条件：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「网络核构建（nRF5340）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「网络核构建（nRF5340）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-021](./r01-nrf52-toolchain-021.md)

---

**上一篇**：[nRF52 工具链命令速查表：系统/工具链清理（nRF52832 / nRF52810 · R0](./r01-nrf52-toolchain-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52840 Dongle (PCA100](./r01-nrf52-toolchain-018.md)
