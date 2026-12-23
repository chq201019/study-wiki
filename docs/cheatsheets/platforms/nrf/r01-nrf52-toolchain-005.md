---
title: "nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056)）"
description: "nRF52 工具链命令速查表：Zephyr 配置检查；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Zephyr 配置检查**：命令 `west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config | head`；适用/版本：nRF Connect SDK v3.0.x；说明：查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf。
2. **nRF5 SDK（仅 nRF52 旧工程）** — 执行 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`（nRF5 SDK v17.1.0）；操作要点：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理；执行前确认端口/目标/权限与环境变量。
3. **nrfjprog 擦除**：`nrfjprog --eraseall -f NRF52`；版本边界：nRF Command Line Tools / nrfjprog 10.x；备注：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；失败时先看首个 error/日志，不要反复盲目重试。
4. **功耗测量/PPK2**：命令 `nrfutil ppk2 --port /dev/ttyACM0 measure`；适用/版本：nRF Power Profiler Kit II / nRF Connect for Desktop；说明：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
5. **构建（board target）** — 执行 `west build -b nrf52840dk/nrf52840 --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
6. **看门狗/复位原因**：`nrfjprog --readregs --family NRF52 | head`；版本边界：nrfjprog 10.x；备注：读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **J-Link 命令**：命令 `JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；适用/版本：SEGGER J-Link 8.x；说明：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
8. **probe-rs 运行** — 执行 `probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`（probe-rs 0.26+）；操作要点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；执行前确认端口/目标/权限与环境变量。
9. **nrfutil 设备信息**：`nrfutil device list --verbose`；版本边界：nrfutil 8.x；备注：列出 USB 调试器/芯片信息；nRF54/53 需新版工具；失败时先看首个 error/日志，不要反复盲目重试。
10. **RTT 日志**：命令 `JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`；适用/版本：SEGGER J-Link 8.x；说明：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接。
11. **板卡列表** — 执行 `west boards | grep -i nrf`（nRF Connect SDK v3.0.x）；操作要点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；执行前确认端口/目标/权限与环境变量。
12. **运行/复位/RTT**：`west build -t run -d build`；版本边界：nRF Connect SDK v3.0.x；备注：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Zephyr 配置检查 | west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config \| head | nRF Connect SDK v3.0.x | 查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf |
| nRF5 SDK（仅 nRF52 旧工程） | make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify | nRF5 SDK v17.1.0 | 旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理 |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| 功耗测量/PPK2 | nrfutil ppk2 --port /dev/ttyACM0 measure | nRF Power Profiler Kit II / nRF Connect for Desktop | 测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠 |
| 构建（board target） | west build -b nrf52840dk/nrf52840 --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| 看门狗/复位原因 | nrfjprog --readregs --family NRF52 \| head | nrfjprog 10.x | 读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# Zephyr 配置检查 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config | head
# nRF5 SDK（仅 nRF52 旧工程） | nRF5 SDK v17.1.0
make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
# 功耗测量/PPK2 | nRF Power Profiler Kit II / nRF Connect for Desktop
nrfutil ppk2 --port /dev/ttyACM0 measure
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf52840dk/nrf52840 --pristine app
```

## 使用与核验建议

本页聚焦 nRF52 的「Zephyr 配置检查」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52840-DK (PCA10056) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf。
- 边界条件：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「Zephyr 配置检查」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Zephyr 配置检查」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810 · R](./r01-nrf52-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：J-Link 命令（nRF52840 Dongle (PCA100](./r01-nrf52-toolchain-006.md)
