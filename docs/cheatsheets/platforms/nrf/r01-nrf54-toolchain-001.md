---
title: "nRF54 工具链命令速查表：烧录（nRF54L15-DK (PCA10156)）"
description: "nRF54 工具链命令速查表：烧录；适用 nRF54L15-DK (PCA10156) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15-DK (PCA10156) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF54 工具链命令速查表：烧录（nRF54L15-DK (PCA10156)）

> **适用型号/版本**：nRF54（代表型号：nRF54L15-DK (PCA10156)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15-DK (PCA10156)（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录**：命令 `west flash -d build --erase`；适用/版本：nRF Connect SDK v3.0.x；说明：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突。
2. **功耗测量/PPK2** — 执行 `nrfutil ppk2 --port /dev/ttyACM0 measure`（nRF Power Profiler Kit II / nRF Connect for Desktop）；操作要点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；执行前确认端口/目标/权限与环境变量。
3. **Zephyr 环境导出**：`west zephyr-export && west topdir`；版本边界：Zephyr 4.x；备注：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrfutil 设备管理**：命令 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`；适用/版本：nrfutil 8.x / nRF Util Device；说明：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项。
5. **nRF54 功耗测量** — 执行 `nrfutil ppk2 measure --port /dev/ttyACM0`（PPK2 / nrfutil 8.x）；操作要点：断开调试器供电；测睡眠/广播峰值；核对 PM 配置；执行前确认端口/目标/权限与环境变量。
6. **nrfjprog 恢复**：`nrfjprog --recover -f NRF52`；版本边界：nrfjprog 10.x；备注：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；失败时先看首个 error/日志，不要反复盲目重试。
7. **调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
8. **系统/工具链清理** — 执行 `west build -t clean && west build -t pristine`（nRF Connect SDK v3.0.x）；操作要点：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree；执行前确认端口/目标/权限与环境变量。
9. **nrfutil 烧录**：`nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_ALL`；版本边界：nrfutil 8.x；备注：确认芯片/探针支持 nRF54；合并 hex/信任根配置；失败时先看首个 error/日志，不要反复盲目重试。
10. **nrf54 调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：J-Link/GDB；TrustZone 安全/非安全调试；APPROTECT 状态确认。
11. **probe-rs 运行** — 执行 `probe-rs run --chip nRF54L15 build/zephyr/zephyr.elf`（probe-rs 0.26+）；操作要点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；执行前确认端口/目标/权限与环境变量。
12. **nrfjprog 烧录校验**：`nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；版本边界：nrfjprog 10.x；备注：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 烧录 | west flash -d build --erase | nRF Connect SDK v3.0.x | 光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突 |
| 功耗测量/PPK2 | nrfutil ppk2 --port /dev/ttyACM0 measure | nRF Power Profiler Kit II / nRF Connect for Desktop | 测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠 |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| nrfutil 设备管理 | nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES | nrfutil 8.x / nRF Util Device | 替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项 |
| nRF54 功耗测量 | nrfutil ppk2 measure --port /dev/ttyACM0 | PPK2 / nrfutil 8.x | 断开调试器供电；测睡眠/广播峰值；核对 PM 配置 |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |

## 命令 / 代码片段

```bash
# nRF54 常用命令片段（按本表顺序执行）
# 烧录 | nRF Connect SDK v3.0.x
west flash -d build --erase
# 功耗测量/PPK2 | nRF Power Profiler Kit II / nRF Connect for Desktop
nrfutil ppk2 --port /dev/ttyACM0 measure
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
# nrfutil 设备管理 | nrfutil 8.x / nRF Util Device
nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES
# nRF54 功耗测量 | PPK2 / nrfutil 8.x
nrfutil ppk2 measure --port /dev/ttyACM0
```

## 使用与核验建议

把本表当作 nRF54 的「烧录」检查单：硬件上先查 nRF54L15-DK (PCA10156) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突。
- 边界条件：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「烧录」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「烧录」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器（nRF54H20](./r01-nrf54-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：nrfjprog 恢复（nRF54L15）](./r01-nrf54-toolchain-002.md)
