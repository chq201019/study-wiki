---
title: "nRF5340 工具链命令速查表：双核 DFU 包（nRF5340-DK (PCA10095)）"
description: "nRF5340 工具链命令速查表：双核 DFU 包；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK (PCA10095) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF5340 工具链命令速查表：双核 DFU 包（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **双核 DFU 包**：命令 `nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip`；适用/版本：nrfutil 8.x / MCUboot；说明：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容。
2. **J-Link 命令** — 执行 `JLinkExe -device nRF5340 -if SWD -speed 4000 -autoconnect 1`（SEGGER J-Link 8.x）；操作要点：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；执行前确认端口/目标/权限与环境变量。
3. **probe-rs 运行**：`probe-rs run --chip nRF5340 build/zephyr/zephyr.elf`；版本边界：probe-rs 0.26+；备注：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；失败时先看首个 error/日志，不要反复盲目重试。
4. **APPROTECT 恢复**：命令 `nrfjprog --recover --family NRF53`；适用/版本：nrfjprog 10.x（按版本支持）；说明：解除保护并擦除；双核均需恢复/烧录；量产慎用。
5. **Zephyr 环境导出** — 执行 `west zephyr-export && west topdir`（Zephyr 4.x）；操作要点：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；执行前确认端口/目标/权限与环境变量。
6. **构建（board target）**：`west build -b nrf5340dk/nrf5340/cpuapp --pristine app`；版本边界：nRF Connect SDK v3.0.x / Zephyr 4.x；备注：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；失败时先看首个 error/日志，不要反复盲目重试。
7. **环境检查**：命令 `west --version && nrfutil version && arm-none-eabi-gcc --version`；适用/版本：nRF Connect SDK v3.0.x / nRF Util 8.x；说明：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理。
8. **OTA/DFU 签名** — 执行 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`（nRF Connect SDK v3.0.x / imgtool）；操作要点：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；执行前确认端口/目标/权限与环境变量。
9. **调试**：`west debug -d build`；版本边界：nRF Connect SDK v3.0.x；备注：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q。
11. **网络核构建** — 执行 `west build -b nrf5340dk/nrf5340/cpunet --pristine app-net`（nRF Connect SDK v3.0.x）；操作要点：网络核独立固件；与应用核 IPC/共享内存；合并/分别烧录；执行前确认端口/目标/权限与环境变量。
12. **网络核构建（nRF5340）**：`west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`；版本边界：nRF Connect SDK v3.0.x；备注：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 双核 DFU 包 | nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip | nrfutil 8.x / MCUboot | 多镜像包/地址/签名；验证升级/回滚；网络核固件兼容 |
| J-Link 命令 | JLinkExe -device nRF5340 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| probe-rs 运行 | probe-rs run --chip nRF5340 build/zephyr/zephyr.elf | probe-rs 0.26+ | 支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt |
| APPROTECT 恢复 | nrfjprog --recover --family NRF53 | nrfjprog 10.x（按版本支持） | 解除保护并擦除；双核均需恢复/烧录；量产慎用 |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| 构建（board target） | west build -b nrf5340dk/nrf5340/cpuapp --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# 双核 DFU 包 | nrfutil 8.x / MCUboot
nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF5340 -if SWD -speed 4000 -autoconnect 1
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip nRF5340 build/zephyr/zephyr.elf
# APPROTECT 恢复 | nrfjprog 10.x（按版本支持）
nrfjprog --recover --family NRF53
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF5340「双核 DFU 包」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF5340-DK (PCA10095) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容。
- 边界条件：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「双核 DFU 包」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「双核 DFU 包」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- nRF5340 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-nrf53-toolchain-001](./r01-nrf53-toolchain-001.md)

---

**上一篇**：[nRF5340 工具链命令速查表：APPROTECT 恢复（nRF5340 SoC (QKAA)](./r01-nrf53-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：板卡列表（nRF5340 Audio DK](./r01-nrf53-toolchain-008.md)
