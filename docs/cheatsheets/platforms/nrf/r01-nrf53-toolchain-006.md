---
title: "nRF5340 工具链命令速查表：APPROTECT 恢复（nRF5340 SoC (QKAA)）"
description: "nRF5340 工具链命令速查表：APPROTECT 恢复；适用 nRF5340 SoC (QKAA) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC (QKAA) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF5340 工具链命令速查表：APPROTECT 恢复（nRF5340 SoC (QKAA)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 SoC (QKAA)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC (QKAA)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **APPROTECT 恢复**：命令 `nrfjprog --recover --family NRF53`；适用/版本：nrfjprog 10.x（按版本支持）；说明：解除保护并擦除；双核均需恢复/烧录；量产慎用。
2. **双核 DFU 包** — 执行 `nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip`（nrfutil 8.x / MCUboot）；操作要点：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容；执行前确认端口/目标/权限与环境变量。
3. **环境检查**：`west --version && nrfutil version && arm-none-eabi-gcc --version`；版本边界：nRF Connect SDK v3.0.x / nRF Util 8.x；备注：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrfjprog 擦除**：命令 `nrfjprog --eraseall -f NRF52`；适用/版本：nRF Command Line Tools / nrfjprog 10.x；说明：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover。
5. **配置菜单** — 执行 `west build -t menuconfig -d build`（nRF Connect SDK v3.0.x）；操作要点：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；执行前确认端口/目标/权限与环境变量。
6. **烧录**：`west flash -d build --erase`；版本边界：nRF Connect SDK v3.0.x；备注：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；失败时先看首个 error/日志，不要反复盲目重试。
7. **网络核构建**：命令 `west build -b nrf5340dk/nrf5340/cpunet --pristine app-net`；适用/版本：nRF Connect SDK v3.0.x；说明：网络核独立固件；与应用核 IPC/共享内存；合并/分别烧录。
8. **网络核构建（nRF5340）** — 执行 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`（nRF Connect SDK v3.0.x）；操作要点：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置；执行前确认端口/目标/权限与环境变量。
9. **OTA/DFU 签名**：`west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；版本边界：nRF Connect SDK v3.0.x / imgtool；备注：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；失败时先看首个 error/日志，不要反复盲目重试。
10. **系统/工具链清理**：命令 `west build -t clean && west build -t pristine`；适用/版本：nRF Connect SDK v3.0.x；说明：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree。
11. **功耗测量/PPK2** — 执行 `nrfutil ppk2 --port /dev/ttyACM0 measure`（nRF Power Profiler Kit II / nRF Connect for Desktop）；操作要点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD**：`openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；版本边界：OpenOCD 0.12+；备注：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| APPROTECT 恢复 | nrfjprog --recover --family NRF53 | nrfjprog 10.x（按版本支持） | 解除保护并擦除；双核均需恢复/烧录；量产慎用 |
| 双核 DFU 包 | nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip | nrfutil 8.x / MCUboot | 多镜像包/地址/签名；验证升级/回滚；网络核固件兼容 |
| 环境检查 | west --version && nrfutil version && arm-none-eabi-gcc --version | nRF Connect SDK v3.0.x / nRF Util 8.x | NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理 |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| 配置菜单 | west build -t menuconfig -d build | nRF Connect SDK v3.0.x | 配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay |
| 烧录 | west flash -d build --erase | nRF Connect SDK v3.0.x | 光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突 |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# APPROTECT 恢复 | nrfjprog 10.x（按版本支持）
nrfjprog --recover --family NRF53
# 双核 DFU 包 | nrfutil 8.x / MCUboot
nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip
# 环境检查 | nRF Connect SDK v3.0.x / nRF Util 8.x
west --version && nrfutil version && arm-none-eabi-gcc --version
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
# 配置菜单 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build
```

## 使用与核验建议

排查 nRF5340 的「APPROTECT 恢复」问题时，先对照本表确认 nRF5340 SoC (QKAA) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：解除保护并擦除；双核均需恢复/烧录；量产慎用。
- 边界条件：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「APPROTECT 恢复」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「APPROTECT 恢复」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf53-toolchain-007](./r01-nrf53-toolchain-007.md)

---

**上一篇**：[nRF5340 工具链命令速查表：调试（nRF5340 Audio DK）](./r01-nrf53-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：双核 DFU 包（nRF5340-DK (PCA10095)](./r01-nrf53-toolchain-007.md)
