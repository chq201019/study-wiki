---
title: "nRF5340 工具链命令速查表：调试（nRF5340 Audio DK）"
description: "nRF5340 工具链命令速查表：调试；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF5340 工具链命令速查表：调试（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **调试**：命令 `west debug -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
2. **nrfjprog 恢复** — 执行 `nrfjprog --recover -f NRF52`（nrfjprog 10.x）；操作要点：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；执行前确认端口/目标/权限与环境变量。
3. **IPC/设备树检查**：`grep -n "ipc\|shared" build-app/zephyr/zephyr.dts | head`；版本边界：Zephyr 4.x；备注：核对应用核/网络核共享内存/IPC 节点；不同 NCS 版本配置不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrfjprog 烧录校验**：命令 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；适用/版本：nrfjprog 10.x；说明：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址。
5. **Zephyr 环境导出** — 执行 `west zephyr-export && west topdir`（Zephyr 4.x）；操作要点：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；执行前确认端口/目标/权限与环境变量。
6. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
7. **双核调试**：命令 `west attach -d build-app`；适用/版本：nRF Connect SDK v3.0.x；说明：J-Link/GDB 连接应用核；切换 core/ELF；网络核日志用 IPC/RTT。
8. **烧录** — 执行 `west flash -d build --erase`（nRF Connect SDK v3.0.x）；操作要点：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；执行前确认端口/目标/权限与环境变量。
9. **双核 DFU 包**：`nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip`；版本边界：nrfutil 8.x / MCUboot；备注：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容；失败时先看首个 error/日志，不要反复盲目重试。
10. **应用核+网络核烧录**：命令 `west flash -d build-app && west flash -d build-net`；适用/版本：nRF Connect SDK v3.0.x；说明：两核都需烧录；APPROTECT 恢复；确认调试器支持双核/合并 hex。
11. **nrfjprog 擦除** — 执行 `nrfjprog --eraseall -f NRF52`（nRF Command Line Tools / nrfjprog 10.x）；操作要点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；执行前确认端口/目标/权限与环境变量。
12. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 调试 | west debug -d build | nRF Connect SDK v3.0.x | 启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助 |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |
| IPC/设备树检查 | grep -n "ipc\\|shared" build-app/zephyr/zephyr.dts \| head | Zephyr 4.x | 核对应用核/网络核共享内存/IPC 节点；不同 NCS 版本配置不同 |
| nrfjprog 烧录校验 | nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52 | nrfjprog 10.x | merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址 |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# 调试 | nRF Connect SDK v3.0.x
west debug -d build
# nrfjprog 恢复 | nrfjprog 10.x
nrfjprog --recover -f NRF52
# IPC/设备树检查 | Zephyr 4.x
grep -n "ipc\|shared" build-app/zephyr/zephyr.dts | head
# nrfjprog 烧录校验 | nrfjprog 10.x
nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
```

## 使用与核验建议

用于 nRF5340 项目评审时，可按「调试」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 nRF5340 Audio DK 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
- 边界条件：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf53-toolchain-004](./r01-nrf53-toolchain-004.md)

---

**上一篇**：[nRF5340 工具链命令速查表：运行/复位/RTT（nRF5340-DK (PCA10095)](./r01-nrf53-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：APPROTECT 恢复（nRF5340 SoC (QKAA)](./r01-nrf53-toolchain-006.md)
