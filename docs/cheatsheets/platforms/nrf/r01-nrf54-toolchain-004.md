---
title: "nRF54 工具链命令速查表：系统/工具链清理（nRF54H20）"
description: "nRF54 工具链命令速查表：系统/工具链清理；适用 nRF54H20 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF54 工具链命令速查表：系统/工具链清理（nRF54H20）

> **适用型号/版本**：nRF54（代表型号：nRF54H20）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **系统/工具链清理**：命令 `west build -t clean && west build -t pristine`；适用/版本：nRF Connect SDK v3.0.x；说明：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree。
2. **nrfjprog 擦除** — 执行 `nrfjprog --eraseall -f NRF52`（nRF Command Line Tools / nrfjprog 10.x）；操作要点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；执行前确认端口/目标/权限与环境变量。
3. **nrfjprog 烧录校验**：`nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；版本边界：nrfjprog 10.x；备注：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrf54 调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：J-Link/GDB；TrustZone 安全/非安全调试；APPROTECT 状态确认。
5. **环境检查** — 执行 `west --version && nrfutil version && arm-none-eabi-gcc --version`（nRF Connect SDK v3.0.x / nRF Util 8.x）；操作要点：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；执行前确认端口/目标/权限与环境变量。
6. **板卡列表**：`west boards | grep -i nrf`；版本边界：nRF Connect SDK v3.0.x；备注：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；失败时先看首个 error/日志，不要反复盲目重试。
7. **调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
8. **probe-rs 运行** — 执行 `probe-rs run --chip nRF54L15 build/zephyr/zephyr.elf`（probe-rs 0.26+）；操作要点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；执行前确认端口/目标/权限与环境变量。
9. **Zephyr 环境导出**：`west zephyr-export && west topdir`；版本边界：Zephyr 4.x；备注：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；失败时先看首个 error/日志，不要反复盲目重试。
10. **烧录**：命令 `west flash -d build --erase`；适用/版本：nRF Connect SDK v3.0.x；说明：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突。
11. **OTA/DFU 签名** — 执行 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`（nRF Connect SDK v3.0.x / imgtool）；操作要点：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；执行前确认端口/目标/权限与环境变量。
12. **nRF5 SDK（仅 nRF52 旧工程）**：`make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`；版本边界：nRF5 SDK v17.1.0；备注：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 系统/工具链清理 | west build -t clean && west build -t pristine | nRF Connect SDK v3.0.x | 配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| nrfjprog 烧录校验 | nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52 | nrfjprog 10.x | merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址 |
| nrf54 调试 | west debug -d build | nRF Connect SDK v3.0.x | J-Link/GDB；TrustZone 安全/非安全调试；APPROTECT 状态确认 |
| 环境检查 | west --version && nrfutil version && arm-none-eabi-gcc --version | nRF Connect SDK v3.0.x / nRF Util 8.x | NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理 |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |

## 命令 / 代码片段

```bash
# nRF54 常用命令片段（按本表顺序执行）
# 系统/工具链清理 | nRF Connect SDK v3.0.x
west build -t clean && west build -t pristine
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
# nrfjprog 烧录校验 | nrfjprog 10.x
nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52
# nrf54 调试 | nRF Connect SDK v3.0.x
west debug -d build
# 环境检查 | nRF Connect SDK v3.0.x / nRF Util 8.x
west --version && nrfutil version && arm-none-eabi-gcc --version
```

## 使用与核验建议

用于 nRF54 项目评审时，可按「系统/工具链清理」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 nRF54H20 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree。
- 边界条件：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「系统/工具链清理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「系统/工具链清理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf54-toolchain-003](./r01-nrf54-toolchain-003.md)

---

**上一篇**：[nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L05）](./r01-nrf54-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L15-DK (PCA1015](./r01-nrf54-toolchain-005.md)
