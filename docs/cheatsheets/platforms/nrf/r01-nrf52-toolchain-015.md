---
title: "nRF52 工具链命令速查表：nrfjprog 恢复（nRF52-DK (PCA10040)）"
description: "nRF52 工具链命令速查表：nrfjprog 恢复；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 工具链命令速查表：nrfjprog 恢复（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nrfjprog 恢复**：命令 `nrfjprog --recover -f NRF52`；适用/版本：nrfjprog 10.x；说明：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
2. **Kconfig 片段导出** — 执行 `west build -t savedefconfig -d build`（nRF Connect SDK v3.0.x）；操作要点：导出最小 defconfig；便于评审/版本控制；执行前确认端口/目标/权限与环境变量。
3. **板卡列表**：`west boards | grep -i nrf`；版本边界：nRF Connect SDK v3.0.x；备注：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；失败时先看首个 error/日志，不要反复盲目重试。
4. **Zephyr 环境导出**：命令 `west zephyr-export && west topdir`；适用/版本：Zephyr 4.x；说明：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR。
5. **构建（board target）** — 执行 `west build -b nrf52840dk/nrf52840 --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
6. **nrfutil 设备管理**：`nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`；版本边界：nrfutil 8.x / nRF Util Device；备注：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项；失败时先看首个 error/日志，不要反复盲目重试。
7. **nrfjprog 擦除**：命令 `nrfjprog --eraseall -f NRF52`；适用/版本：nRF Command Line Tools / nrfjprog 10.x；说明：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover。
8. **OTA/DFU 签名** — 执行 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`（nRF Connect SDK v3.0.x / imgtool）；操作要点：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；执行前确认端口/目标/权限与环境变量。
9. **环境检查**：`west --version && nrfutil version && arm-none-eabi-gcc --version`；版本边界：nRF Connect SDK v3.0.x / nRF Util 8.x；备注：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；失败时先看首个 error/日志，不要反复盲目重试。
10. **RTT 日志**：命令 `JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`；适用/版本：SEGGER J-Link 8.x；说明：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接。
11. **OpenOCD** — 执行 `openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`（OpenOCD 0.12+）；操作要点：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；执行前确认端口/目标/权限与环境变量。
12. **DFU 包生成**：`nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip`；版本边界：nrfutil 8.x / MCUboot key；备注：私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |
| Kconfig 片段导出 | west build -t savedefconfig -d build | nRF Connect SDK v3.0.x | 导出最小 defconfig；便于评审/版本控制 |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| 构建（board target） | west build -b nrf52840dk/nrf52840 --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| nrfutil 设备管理 | nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES | nrfutil 8.x / nRF Util Device | 替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# nrfjprog 恢复 | nrfjprog 10.x
nrfjprog --recover -f NRF52
# Kconfig 片段导出 | nRF Connect SDK v3.0.x
west build -t savedefconfig -d build
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf52840dk/nrf52840 --pristine app
```

## 使用与核验建议

排查 nRF52 的「nrfjprog 恢复」问题时，先对照本表确认 nRF52-DK (PCA10040) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
- 边界条件：导出最小 defconfig；便于评审/版本控制。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「nrfjprog 恢复」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nrfjprog 恢复」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-017](./r01-nrf52-toolchain-017.md)

---

**上一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52840 Dongle (PCA100](./r01-nrf52-toolchain-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：系统/工具链清理（nRF52832 / nRF52810 · R0](./r01-nrf52-toolchain-016.md)
