---
title: "nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L15-DK (PCA10156)）"
description: "nRF54 工具链命令速查表：nrfutil 设备管理；适用 nRF54L15-DK (PCA10156) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L15-DK (PCA10156)）

> **适用型号/版本**：nRF54（代表型号：nRF54L15-DK (PCA10156)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15-DK (PCA10156)（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nrfutil 设备管理**：命令 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`；适用/版本：nrfutil 8.x / nRF Util Device；说明：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项。
2. **RTT/日志后端** — 执行 `west build -t menuconfig -d build # 启用 LOG_BACKEND_RTT`（nRF Connect SDK v3.0.x）；操作要点：RTT 需 J-Link；UART console 引脚按 DK；低功耗日志影响电流；执行前确认端口/目标/权限与环境变量。
3. **J-Link 命令**：`JLinkExe -device nRF54L15 -if SWD -speed 4000 -autoconnect 1`；版本边界：SEGGER J-Link 8.x；备注：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；失败时先看首个 error/日志，不要反复盲目重试。
4. **构建（board target）**：命令 `west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
5. **功耗测量/PPK2** — 执行 `nrfutil ppk2 --port /dev/ttyACM0 measure`（nRF Power Profiler Kit II / nRF Connect for Desktop）；操作要点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；执行前确认端口/目标/权限与环境变量。
6. **运行/复位/RTT**：`west build -t run -d build`；版本边界：nRF Connect SDK v3.0.x；备注：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；失败时先看首个 error/日志，不要反复盲目重试。
7. **网络核构建（nRF5340）**：命令 `west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf`；适用/版本：nRF Connect SDK v3.0.x；说明：应用核/网络核分开固件；IPC 通信；合并烧录/DFU 配置。
8. **板卡列表** — 执行 `west boards | grep -i nrf`（nRF Connect SDK v3.0.x）；操作要点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；执行前确认端口/目标/权限与环境变量。
9. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。
10. **OTP/安全配置检查**：命令 `grep -R "CONFIG_SECURE_BOOT\|CONFIG_ARM_TRUSTZONE" build/zephyr/.config`；适用/版本：nRF Connect SDK v3.0.x；说明：量产前评审安全启动/安全分区/APPROTECT；开发阶段避免误烧 OTP。
11. **环境检查** — 执行 `west --version && nrfutil version && arm-none-eabi-gcc --version`（nRF Connect SDK v3.0.x / nRF Util 8.x）；操作要点：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；执行前确认端口/目标/权限与环境变量。
12. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nrfutil 设备管理 | nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES | nrfutil 8.x / nRF Util Device | 替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项 |
| RTT/日志后端 | west build -t menuconfig -d build # 启用 LOG_BACKEND_RTT | nRF Connect SDK v3.0.x | RTT 需 J-Link；UART console 引脚按 DK；低功耗日志影响电流 |
| J-Link 命令 | JLinkExe -device nRF54L15 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| 构建（board target） | west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| 功耗测量/PPK2 | nrfutil ppk2 --port /dev/ttyACM0 measure | nRF Power Profiler Kit II / nRF Connect for Desktop | 测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠 |
| 运行/复位/RTT | west build -t run -d build | nRF Connect SDK v3.0.x | RTT 日志需 J-Link；终端用 'nrf5340'/'nrf52840'；'west attach' 附加调试 |

## 命令 / 代码片段

```bash
# nRF54 常用命令片段（按本表顺序执行）
# nrfutil 设备管理 | nrfutil 8.x / nRF Util Device
nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES
# RTT/日志后端 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build  # 启用 LOG_BACKEND_RTT
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF54L15 -if SWD -speed 4000 -autoconnect 1
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app
# 功耗测量/PPK2 | nRF Power Profiler Kit II / nRF Connect for Desktop
nrfutil ppk2 --port /dev/ttyACM0 measure
```

## 使用与核验建议

排查 nRF54 的「nrfutil 设备管理」问题时，先对照本表确认 nRF54L15-DK (PCA10156) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项。
- 边界条件：RTT 需 J-Link；UART console 引脚按 DK；低功耗日志影响电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「nrfutil 设备管理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nrfutil 设备管理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf54-toolchain-006](./r01-nrf54-toolchain-006.md)

---

**上一篇**：[nRF54 工具链命令速查表：系统/工具链清理（nRF54H20）](./r01-nrf54-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：Zephyr 环境导出（nRF54L15）](./r01-nrf54-toolchain-006.md)
