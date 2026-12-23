---
title: "nRF5340 工具链命令速查表：功耗测量/PPK2（nRF5340 SoC (QKAA)）"
description: "nRF5340 工具链命令速查表：功耗测量/PPK2；适用 nRF5340 SoC (QKAA) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 工具链命令速查表：功耗测量/PPK2（nRF5340 SoC (QKAA)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 SoC (QKAA)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC (QKAA)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **功耗测量/PPK2**：命令 `nrfutil ppk2 --port /dev/ttyACM0 measure`；适用/版本：nRF Power Profiler Kit II / nRF Connect for Desktop；说明：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
2. **双核 DFU 包** — 执行 `nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip`（nrfutil 8.x / MCUboot）；操作要点：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容；执行前确认端口/目标/权限与环境变量。
3. **板卡列表**：`west boards | grep -i nrf`；版本边界：nRF Connect SDK v3.0.x；备注：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；失败时先看首个 error/日志，不要反复盲目重试。
4. **Zephyr 环境导出**：命令 `west zephyr-export && west topdir`；适用/版本：Zephyr 4.x；说明：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR。
5. **串口监控** — 执行 `minicom -D /dev/ttyACM0 -b 115200`（minicom 2.9）；操作要点：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；执行前确认端口/目标/权限与环境变量。
6. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。
7. **网络核构建**：命令 `west build -b nrf5340dk/nrf5340/cpunet --pristine app-net`；适用/版本：nRF Connect SDK v3.0.x；说明：网络核独立固件；与应用核 IPC/共享内存；合并/分别烧录。
8. **构建（board target）** — 执行 `west build -b nrf5340dk/nrf5340/cpuapp --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
9. **nrfjprog 恢复**：`nrfjprog --recover -f NRF52`；版本边界：nrfjprog 10.x；备注：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；失败时先看首个 error/日志，不要反复盲目重试。
10. **J-Link 命令**：命令 `JLinkExe -device nRF5340 -if SWD -speed 4000 -autoconnect 1`；适用/版本：SEGGER J-Link 8.x；说明：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
11. **nrfjprog 烧录校验** — 执行 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`（nrfjprog 10.x）；操作要点：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；执行前确认端口/目标/权限与环境变量。
12. **nrfjprog 擦除**：`nrfjprog --eraseall -f NRF52`；版本边界：nRF Command Line Tools / nrfjprog 10.x；备注：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 功耗测量/PPK2 | nrfutil ppk2 --port /dev/ttyACM0 measure | nRF Power Profiler Kit II / nRF Connect for Desktop | 测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠 |
| 双核 DFU 包 | nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip | nrfutil 8.x / MCUboot | 多镜像包/地址/签名；验证升级/回滚；网络核固件兼容 |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |
| 配置菜单 | west build -t menuconfig -d build | nRF Connect SDK v3.0.x | 配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# 功耗测量/PPK2 | nRF Power Profiler Kit II / nRF Connect for Desktop
nrfutil ppk2 --port /dev/ttyACM0 measure
# 双核 DFU 包 | nrfutil 8.x / MCUboot
nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
```

## 使用与核验建议

在 nRF5340 SoC (QKAA) 上落实「功耗测量/PPK2」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
- 边界条件：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「功耗测量/PPK2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「功耗测量/PPK2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf53-toolchain-008](./r01-nrf53-toolchain-008.md)

---

**上一篇**：[nRF5340 工具链命令速查表：网络核构建（nRF5340）（nRF5340 Audio DK](./r01-nrf53-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：运行/复位/RTT（nRF5340-DK (PCA10095)](./r01-nrf53-toolchain-004.md)
