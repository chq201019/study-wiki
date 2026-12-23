---
title: "nRF52 工具链命令速查表：功耗测量/PPK2（nRF52832 / nRF52810）"
description: "nRF52 工具链命令速查表：功耗测量/PPK2；适用 nRF52832 / nRF52810 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832 / nRF52810 / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52 工具链命令速查表：功耗测量/PPK2（nRF52832 / nRF52810）

> **适用型号/版本**：nRF52（代表型号：nRF52832 / nRF52810）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832 / nRF52810（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **功耗测量/PPK2**：命令 `nrfutil ppk2 --port /dev/ttyACM0 measure`；适用/版本：nRF Power Profiler Kit II / nRF Connect for Desktop；说明：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
2. **DFU 包生成** — 执行 `nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip`（nrfutil 8.x / MCUboot key）；操作要点：私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同；执行前确认端口/目标/权限与环境变量。
3. **J-Link 命令**：`JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；版本边界：SEGGER J-Link 8.x；备注：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；失败时先看首个 error/日志，不要反复盲目重试。
4. **看门狗/复位原因**：命令 `nrfjprog --readregs --family NRF52 | head`；适用/版本：nrfjprog 10.x；说明：读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同。
5. **构建（board target）** — 执行 `west build -b nrf52840dk/nrf52840 --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
6. **烧录**：`west flash -d build --erase`；版本边界：nRF Connect SDK v3.0.x；备注：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；失败时先看首个 error/日志，不要反复盲目重试。
7. **网络核构建（nRF5340）**：命令 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`；适用/版本：nRF Connect SDK v3.0.x；说明：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
8. **Zephyr 环境导出** — 执行 `west zephyr-export && west topdir`（Zephyr 4.x）；操作要点：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR；执行前确认端口/目标/权限与环境变量。
9. **RTT 日志**：`JLinkRTTViewer -device nRF52840_xxAA -if SWD -speed 4000`；版本边界：SEGGER J-Link 8.x；备注：RTT 控制块地址由固件覆盖；Zephyr RTT console 配置；APPROTECT 会阻止连接；失败时先看首个 error/日志，不要反复盲目重试。
10. **nrfutil 设备信息**：命令 `nrfutil device list --verbose`；适用/版本：nrfutil 8.x；说明：列出 USB 调试器/芯片信息；nRF54/53 需新版工具。
11. **nrfjprog 烧录校验** — 执行 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`（nrfjprog 10.x）；操作要点：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；执行前确认端口/目标/权限与环境变量。
12. **运行/复位/RTT**：`west build -t run -d build`；版本边界：nRF Connect SDK v3.0.x；备注：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 功耗测量/PPK2 | nrfutil ppk2 --port /dev/ttyACM0 measure | nRF Power Profiler Kit II / nRF Connect for Desktop | 测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠 |
| DFU 包生成 | nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip | nrfutil 8.x / MCUboot key | 私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同 |
| J-Link 命令 | JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| 看门狗/复位原因 | nrfjprog --readregs --family NRF52 \| head | nrfjprog 10.x | 读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同 |
| 构建（board target） | west build -b nrf52840dk/nrf52840 --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| 烧录 | west flash -d build --erase | nRF Connect SDK v3.0.x | 光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# 功耗测量/PPK2 | nRF Power Profiler Kit II / nRF Connect for Desktop
nrfutil ppk2 --port /dev/ttyACM0 measure
# DFU 包生成 | nrfutil 8.x / MCUboot key
nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1
# 看门狗/复位原因 | nrfjprog 10.x
nrfjprog --readregs --family NRF52 | head
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf52840dk/nrf52840 --pristine app
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52「功耗测量/PPK2」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52832 / nRF52810 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
- 边界条件：私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「功耗测量/PPK2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「功耗测量/PPK2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-002](./r01-nrf52-toolchain-002.md)

---

**上一篇**：[nRF52 工具链命令速查表：网络核构建（nRF5340）（nRF52-DK (PCA10040](./r01-nrf52-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52840-DK (PCA10056)](./r01-nrf52-toolchain-009.md)
