---
title: "nRF52 工具链命令速查表：J-Link 命令（nRF52840 Dongle (PCA10059)）"
description: "nRF52 工具链命令速查表：J-Link 命令；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 工具链命令速查表：J-Link 命令（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **J-Link 命令**：命令 `JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；适用/版本：SEGGER J-Link 8.x；说明：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
2. **Zephyr 环境导出** — 执行 `west zephyr-export && west topdir`（Zephyr 4.x）；操作要点：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；执行前确认端口/目标/权限与环境变量。
3. **OTA/DFU 签名**：`west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；版本边界：nRF Connect SDK v3.0.x / imgtool；备注：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；失败时先看首个 error/日志，不要反复盲目重试。
4. **nRF5 SDK（仅 nRF52 旧工程）**：命令 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`；适用/版本：nRF5 SDK v17.1.0；说明：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理。
5. **nrfjprog 恢复** — 执行 `nrfjprog --recover -f NRF52`（nrfjprog 10.x）；操作要点：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；执行前确认端口/目标/权限与环境变量。
6. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
7. **DFU 包生成**：命令 `nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip`；适用/版本：nrfutil 8.x / MCUboot key；说明：私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同。
8. **构建（board target）** — 执行 `west build -b nrf52840dk/nrf52840 --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
9. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。
10. **probe-rs 运行**：命令 `probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`；适用/版本：probe-rs 0.26+；说明：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
11. **RTT 日志** — 执行 `JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`（SEGGER J-Link 8.x）；操作要点：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接；执行前确认端口/目标/权限与环境变量。
12. **调试**：`west debug -d build`；版本边界：nRF Connect SDK v3.0.x；备注：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| J-Link 命令 | JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| OTA/DFU 签名 | west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=... | nRF Connect SDK v3.0.x / imgtool | MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT |
| nRF5 SDK（仅 nRF52 旧工程） | make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify | nRF5 SDK v17.1.0 | 旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理 |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |
| 初始化 NCS 工作区 | west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update | nRF Connect SDK v3.0.x | 需要网络与足够磁盘；'west zephyr-export'；工具链路径 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
# OTA/DFU 签名 | nRF Connect SDK v3.0.x / imgtool
west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...
# nRF5 SDK（仅 nRF52 旧工程） | nRF5 SDK v17.1.0
make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify
# nrfjprog 恢复 | nrfjprog 10.x
nrfjprog --recover -f NRF52
```

## 使用与核验建议

用于 nRF52 项目评审时，可按「J-Link 命令」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 nRF52840 Dongle (PCA10059) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
- 边界条件：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「J-Link 命令」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「J-Link 命令」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-019](./r01-nrf52-toolchain-019.md)

---

**上一篇**：[nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056](./r01-nrf52-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：网络核构建（nRF5340）（nRF52-DK (PCA10040](./r01-nrf52-toolchain-007.md)
