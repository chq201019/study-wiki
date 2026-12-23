---
title: "nRF5340 工具链命令速查表：网络核构建（nRF5340）（nRF5340 Audio DK）"
description: "nRF5340 工具链命令速查表：网络核构建（nRF5340）；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 工具链命令速查表：网络核构建（nRF5340）（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **网络核构建（nRF5340）**：命令 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`；适用/版本：nRF Connect SDK v3.0.x；说明：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
2. **双核调试** — 执行 `west attach -d build-app`（nRF Connect SDK v3.0.x）；操作要点：J-Link/GDB 连接应用核；切换 core/ELF；网络核日志用 IPC/RTT；执行前确认端口/目标/权限与环境变量。
3. **OpenOCD**：`openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；版本边界：OpenOCD 0.12+；备注：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；失败时先看首个 error/日志，不要反复盲目重试。
4. **probe-rs 运行**：命令 `probe-rs run --chip nRF5340 build/zephyr/zephyr.elf`；适用/版本：probe-rs 0.26+；说明：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
5. **双核 DFU 包** — 执行 `nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip`（nrfutil 8.x / MCUboot）；操作要点：多镜像包/地址/签名；验证升级/回滚；网络核固件兼容；执行前确认端口/目标/权限与环境变量。
6. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
7. **应用核+网络核烧录**：命令 `west flash -d build-app && west flash -d build-net`；适用/版本：nRF Connect SDK v3.0.x；说明：两核都需烧录；APPROTECT 恢复；确认调试器支持双核/合并 hex。
8. **nrfjprog 擦除** — 执行 `nrfjprog --eraseall -f NRF52`（nRF Command Line Tools / nrfjprog 10.x）；操作要点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；执行前确认端口/目标/权限与环境变量。
9. **nrfjprog 恢复**：`nrfjprog --recover -f NRF52`；版本边界：nrfjprog 10.x；备注：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用；失败时先看首个 error/日志，不要反复盲目重试。
10. **功耗测量/PPK2**：命令 `nrfutil ppk2 --port /dev/ttyACM0 measure`；适用/版本：nRF Power Profiler Kit II / nRF Connect for Desktop；说明：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
11. **运行/复位/RTT** — 执行 `west build -t run -d build`（nRF Connect SDK v3.0.x）；操作要点：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；执行前确认端口/目标/权限与环境变量。
12. **IPC/设备树检查**：`grep -n "ipc\|shared" build-app/zephyr/zephyr.dts | head`；版本边界：Zephyr 4.x；备注：核对应用核/网络核共享内存/IPC 节点；不同 NCS 版本配置不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 网络核构建（nRF5340） | west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf | nRF Connect SDK v3.0.x | 应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置 |
| 双核调试 | west attach -d build-app | nRF Connect SDK v3.0.x | J-Link/GDB 连接应用核；切换 core/ELF；网络核日志用 IPC/RTT |
| OpenOCD | openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit" | OpenOCD 0.12+ | 不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP |
| probe-rs 运行 | probe-rs run --chip nRF5340 build/zephyr/zephyr.elf | probe-rs 0.26+ | 支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt |
| 双核 DFU 包 | nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip | nrfutil 8.x / MCUboot | 多镜像包/地址/签名；验证升级/回滚；网络核固件兼容 |
| 初始化 NCS 工作区 | west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update | nRF Connect SDK v3.0.x | 需要网络与足够磁盘；'west zephyr-export'；工具链路径 |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# 网络核构建（nRF5340） | nRF Connect SDK v3.0.x
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
# 双核调试 | nRF Connect SDK v3.0.x
west attach -d build-app
# OpenOCD | OpenOCD 0.12+
openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip nRF5340 build/zephyr/zephyr.elf
# 双核 DFU 包 | nrfutil 8.x / MCUboot
nrfutil dfu genpkg --application build-app/zephyr/zephyr.hex --application build-net/zephyr/zephyr.hex dfu.zip
```

## 使用与核验建议

把本表当作 nRF5340 的「网络核构建（nRF5340）」检查单：硬件上先查 nRF5340 Audio DK 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
- 边界条件：J-Link/GDB 连接应用核；切换 core/ELF；网络核日志用 IPC/RTT。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「网络核构建（nRF5340）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「网络核构建（nRF5340）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf53-toolchain-006](./r01-nrf53-toolchain-006.md)

---

**上一篇**：[nRF5340 工具链命令速查表：配置菜单（nRF5340-DK (PCA10095) · R0](./r01-nrf53-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 工具链命令速查表：功耗测量/PPK2（nRF5340 SoC (QKAA)](./r01-nrf53-toolchain-003.md)
