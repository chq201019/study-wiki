---
title: "nRF52/53/54 跨系列工具链命令速查表：probe-rs 运行（nRF52840 vs nRF5340 vs nRF54L15）"
description: "nRF52/53/54 跨系列工具链命令速查表：probe-rs 运行；适用 nRF52840 vs nRF5340 vs nRF54L15 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52840 vs nRF5340 vs nRF54L15 / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52/53/54 跨系列工具链命令速查表：probe-rs 运行（nRF52840 vs nRF5340 vs nRF54L15）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52840 vs nRF5340 vs nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 vs nRF5340 vs nRF54L15（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **probe-rs 运行**：命令 `probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`；适用/版本：probe-rs 0.26+；说明：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
2. **网络核构建（nRF5340）** — 执行 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`（nRF Connect SDK v3.0.x）；操作要点：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrfjprog 烧录校验**：命令 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；适用/版本：nrfjprog 10.x；说明：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址。
5. **烧录** — 执行 `west flash -d build --erase`（nRF Connect SDK v3.0.x）；操作要点：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；执行前确认端口/目标/权限与环境变量。
6. **构建（board target）**：`west build -b nrf52840dk/nrf52840 --pristine app`；版本边界：nRF Connect SDK v3.0.x / Zephyr 4.x；备注：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；失败时先看首个 error/日志，不要反复盲目重试。
7. **运行/复位/RTT**：命令 `west build -t run -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
8. **nrfjprog 恢复** — 执行 `nrfjprog --recover -f NRF52`（nrfjprog 10.x）；操作要点：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；执行前确认端口/目标/权限与环境变量。
9. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。
10. **nRF5 SDK（仅 nRF52 旧工程）**：命令 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`；适用/版本：nRF5 SDK v17.1.0；说明：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理。
11. **系统/工具链清理** — 执行 `west build -t clean && west build -t pristine`（nRF Connect SDK v3.0.x）；操作要点：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree；执行前确认端口/目标/权限与环境变量。
12. **OTA/DFU 签名**：`west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；版本边界：nRF Connect SDK v3.0.x / imgtool；备注：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| probe-rs 运行 | probe-rs run --chip nRF52840 build/zephyr/zephyr.elf | probe-rs 0.26+ | 支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt |
| 网络核构建（nRF5340） | west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf | nRF Connect SDK v3.0.x | 应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |
| nrfjprog 烧录校验 | nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52 | nrfjprog 10.x | merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址 |
| 烧录 | west flash -d build --erase | nRF Connect SDK v3.0.x | 光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突 |
| 构建（board target） | west build -b nrf52840dk/nrf52840 --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |

## 命令 / 代码片段

```bash
# nRF52/53/54 跨系列 常用命令片段（按本表顺序执行）
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip nRF52840 build/zephyr/zephyr.elf
# 网络核构建（nRF5340） | nRF Connect SDK v3.0.x
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# nrfjprog 烧录校验 | nrfjprog 10.x
nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52
# 烧录 | nRF Connect SDK v3.0.x
west flash -d build --erase
```

## 使用与核验建议

把本表当作 nRF52/53/54 跨系列的「probe-rs 运行」检查单：硬件上先查 nRF52840 vs nRF5340 vs nRF54L15 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
- 边界条件：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「probe-rs 运行」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「probe-rs 运行」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-nrf-cross-toolchain-005](./r01-nrf-cross-toolchain-005.md)

---

**上一篇**：[nRF52/53/54 跨系列工具链命令速查表：环境检查（nRF52-DK vs nRF534](./r01-nrf-cross-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列工具链命令速查表：nrfjprog 擦除（nRF52-DK vs](./r01-nrf-cross-toolchain-004.md)
