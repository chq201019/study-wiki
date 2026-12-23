---
title: "nRF54 工具链命令速查表：nrfjprog 恢复（nRF54L15）"
description: "nRF54 工具链命令速查表：nrfjprog 恢复；适用 nRF54L15 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF54 工具链命令速查表：nrfjprog 恢复（nRF54L15）

> **适用型号/版本**：nRF54（代表型号：nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nrfjprog 恢复**：命令 `nrfjprog --recover -f NRF52`；适用/版本：nrfjprog 10.x；说明：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
2. **运行/复位/RTT** — 执行 `west build -t run -d build`（nRF Connect SDK v3.0.x）；操作要点：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **probe-rs 运行**：命令 `probe-rs run --chip nRF54L15 build/zephyr/zephyr.elf`；适用/版本：probe-rs 0.26+；说明：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
5. **nrfjprog 擦除** — 执行 `nrfjprog --eraseall -f NRF52`（nRF Command Line Tools / nrfjprog 10.x）；操作要点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；执行前确认端口/目标/权限与环境变量。
6. **J-Link 命令**：`JLinkExe -device nRF54L15 -if SWD -speed 4000 -autoconnect 1`；版本边界：SEGGER J-Link 8.x；备注：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；失败时先看首个 error/日志，不要反复盲目重试。
7. **OTP/安全配置检查**：命令 `grep -R "CONFIG_SECURE_BOOT\|CONFIG_ARM_TRUSTZONE" build/zephyr/.config`；适用/版本：nRF Connect SDK v3.0.x；说明：量产前评审安全启动/安全分区/APPROTECT；开发阶段避免误烧 OTP。
8. **调试** — 执行 `west debug -d build`（nRF Connect SDK v3.0.x）；操作要点：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助；执行前确认端口/目标/权限与环境变量。
9. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
10. **nrfutil 烧录**：命令 `nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_ALL`；适用/版本：nrfutil 8.x；说明：确认芯片/探针支持 nRF54；合并 hex/信任根配置。
11. **nRF5 SDK（仅 nRF52 旧工程）** — 执行 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`（nRF5 SDK v17.1.0）；操作要点：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理；执行前确认端口/目标/权限与环境变量。
12. **功耗测量/PPK2**：`nrfutil ppk2 --port /dev/ttyACM0 measure`；版本边界：nRF Power Profiler Kit II / nRF Connect for Desktop；备注：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |
| 运行/复位/RTT | west build -t run -d build | nRF Connect SDK v3.0.x | RTT 日志需 J-Link；终端用 'nrf5340'/'nrf52840'；'west attach' 附加调试 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |
| probe-rs 运行 | probe-rs run --chip nRF54L15 build/zephyr/zephyr.elf | probe-rs 0.26+ | 支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| J-Link 命令 | JLinkExe -device nRF54L15 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |

## 命令 / 代码片段

```bash
# nRF54 常用命令片段（按本表顺序执行）
# nrfjprog 恢复 | nrfjprog 10.x
nrfjprog --recover -f NRF52
# 运行/复位/RTT | nRF Connect SDK v3.0.x
west build -t run -d build
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip nRF54L15 build/zephyr/zephyr.elf
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
```

## 使用与核验建议

在 nRF54L15 上落实「nrfjprog 恢复」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
- 边界条件：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「nrfjprog 恢复」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nrfjprog 恢复」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf54-toolchain-005](./r01-nrf54-toolchain-005.md)

---

**上一篇**：[nRF54 工具链命令速查表：烧录（nRF54L15-DK (PCA10156)](./r01-nrf54-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L05）](./r01-nrf54-toolchain-003.md)
