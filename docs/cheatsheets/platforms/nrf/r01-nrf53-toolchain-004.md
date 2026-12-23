---
title: "nRF5340 工具链命令速查表：运行/复位/RTT（nRF5340-DK (PCA10095)）"
description: "nRF5340 工具链命令速查表：运行/复位/RTT；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 工具链命令速查表：运行/复位/RTT（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **运行/复位/RTT**：命令 `west build -t run -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
2. **调试** — 执行 `west debug -d build`（nRF Connect SDK v3.0.x）；操作要点：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助；执行前确认端口/目标/权限与环境变量。
3. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
4. **网络核构建（nRF5340）**：命令 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`；适用/版本：nRF Connect SDK v3.0.x；说明：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
5. **nRF5 SDK（仅 nRF52 旧工程）** — 执行 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`（nRF5 SDK v17.1.0）；操作要点：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理；执行前确认端口/目标/权限与环境变量。
6. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。
7. **IPC/设备树检查**：命令 `grep -n "ipc\|shared" build-app/zephyr/zephyr.dts | head`；适用/版本：Zephyr 4.x；说明：核对应用核/网络核共享内存/IPC 节点；不同 NCS 版本配置不同。
8. **APPROTECT 恢复** — 执行 `nrfjprog --recover --family NRF53`（nrfjprog 10.x（按版本支持））；操作要点：解除保护并擦除；双核均需恢复/烧录；量产慎用；执行前确认端口/目标/权限与环境变量。
9. **应用核+网络核烧录**：`west flash -d build-app && west flash -d build-net`；版本边界：nRF Connect SDK v3.0.x；备注：两核都需烧录；APPROTECT 恢复；确认调试器支持双核/合并 hex；失败时先看首个 error/日志，不要反复盲目重试。
10. **网络核构建**：命令 `west build -b nrf5340dk/nrf5340/cpunet --pristine app-net`；适用/版本：nRF Connect SDK v3.0.x；说明：网络核独立固件；与应用核 IPC/共享内存；合并/分别烧录。
11. **J-Link 命令** — 执行 `JLinkExe -device nRF5340 -if SWD -speed 4000 -autoconnect 1`（SEGGER J-Link 8.x）；操作要点：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；执行前确认端口/目标/权限与环境变量。
12. **OpenOCD**：`openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；版本边界：OpenOCD 0.12+；备注：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 运行/复位/RTT | west build -t run -d build | nRF Connect SDK v3.0.x | RTT 日志需 J-Link；终端用 'nrf5340'/'nrf52840'；'west attach' 附加调试 |
| 调试 | west debug -d build | nRF Connect SDK v3.0.x | 启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助 |
| 初始化 NCS 工作区 | west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update | nRF Connect SDK v3.0.x | 需要网络与足够磁盘；'west zephyr-export'；工具链路径 |
| 网络核构建（nRF5340） | west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf | nRF Connect SDK v3.0.x | 应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置 |
| nRF5 SDK（仅 nRF52 旧工程） | make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify | nRF5 SDK v17.1.0 | 旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理 |
| 配置菜单 | west build -t menuconfig -d build | nRF Connect SDK v3.0.x | 配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# 运行/复位/RTT | nRF Connect SDK v3.0.x
west build -t run -d build
# 调试 | nRF Connect SDK v3.0.x
west debug -d build
# 初始化 NCS 工作区 | nRF Connect SDK v3.0.x
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# 网络核构建（nRF5340） | nRF Connect SDK v3.0.x
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
# nRF5 SDK（仅 nRF52 旧工程） | nRF5 SDK v17.1.0
make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify
```

## 使用与核验建议

本页聚焦 nRF5340 的「运行/复位/RTT」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF5340-DK (PCA10095) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
- 边界条件：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「运行/复位/RTT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「运行/复位/RTT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf53-toolchain-002](./r01-nrf53-toolchain-002.md)

---

**上一篇**：[nRF5340 工具链命令速查表：功耗测量/PPK2（nRF5340 SoC (QKAA)](./r01-nrf53-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：调试（nRF5340 Audio DK）](./r01-nrf53-toolchain-005.md)
