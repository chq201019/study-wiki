---
title: "nRF52 工具链命令速查表：J-Link 命令（nRF52840-DK (PCA10056)）"
description: "nRF52 工具链命令速查表：J-Link 命令；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 工具链命令速查表：J-Link 命令（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **J-Link 命令**：命令 `JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；适用/版本：SEGGER J-Link 8.x；说明：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
2. **初始化 NCS 工作区** — 执行 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`（nRF Connect SDK v3.0.x）；操作要点：需要网络与足够磁盘；`west zephyr-export`；工具链路径；执行前确认端口/目标/权限与环境变量。
3. **nrfutil 设备信息**：`nrfutil device list --verbose`；版本边界：nrfutil 8.x；备注：列出 USB 调试器/芯片信息；nRF54/53 需新版工具；失败时先看首个 error/日志，不要反复盲目重试。
4. **nRF5 SDK（仅 nRF52 旧工程）**：命令 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`；适用/版本：nRF5 SDK v17.1.0；说明：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理。
5. **OTA/DFU 签名** — 执行 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`（nRF Connect SDK v3.0.x / imgtool）；操作要点：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；执行前确认端口/目标/权限与环境变量。
6. **nrfjprog 烧录校验**：`nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；版本边界：nrfjprog 10.x；备注：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；失败时先看首个 error/日志，不要反复盲目重试。
7. **构建（board target）**：命令 `west build -b nrf52840dk/nrf52840 --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
8. **nrfjprog 擦除** — 执行 `nrfjprog --eraseall -f NRF52`（nRF Command Line Tools / nrfjprog 10.x）；操作要点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；执行前确认端口/目标/权限与环境变量。
9. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
10. **调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
11. **RTT 日志** — 执行 `JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`（SEGGER J-Link 8.x）；操作要点：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接；执行前确认端口/目标/权限与环境变量。
12. **Zephyr 配置检查**：`west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config | head`；版本边界：nRF Connect SDK v3.0.x；备注：查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| J-Link 命令 | JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| 初始化 NCS 工作区 | west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update | nRF Connect SDK v3.0.x | 需要网络与足够磁盘；'west zephyr-export'；工具链路径 |
| nrfutil 设备信息 | nrfutil device list --verbose | nrfutil 8.x | 列出 USB 调试器/芯片信息；nRF54/53 需新版工具 |
| nRF5 SDK（仅 nRF52 旧工程） | make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify | nRF5 SDK v17.1.0 | 旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理 |
| OTA/DFU 签名 | west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=... | nRF Connect SDK v3.0.x / imgtool | MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT |
| nrfjprog 烧录校验 | nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52 | nrfjprog 10.x | merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1
# 初始化 NCS 工作区 | nRF Connect SDK v3.0.x
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# nrfutil 设备信息 | nrfutil 8.x
nrfutil device list --verbose
# nRF5 SDK（仅 nRF52 旧工程） | nRF5 SDK v17.1.0
make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify
# OTA/DFU 签名 | nRF Connect SDK v3.0.x / imgtool
west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...
```

## 使用与核验建议

本页聚焦 nRF52 的「J-Link 命令」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52840-DK (PCA10056) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
- 边界条件：需要网络与足够磁盘；`west zephyr-export`；工具链路径。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「J-Link 命令」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-012](./r01-nrf52-toolchain-012.md)

---

**上一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810 · R](./r01-nrf52-toolchain-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52840 Dongle (PCA100](./r01-nrf52-toolchain-014.md)
