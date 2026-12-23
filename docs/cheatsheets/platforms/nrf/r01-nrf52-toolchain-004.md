---
title: "nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810）"
description: "nRF52 工具链命令速查表：运行/复位/RTT；适用 nRF52832 / nRF52810 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810）

> **适用型号/版本**：nRF52（代表型号：nRF52832 / nRF52810）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832 / nRF52810（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **运行/复位/RTT**：命令 `west build -t run -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
2. **环境检查** — 执行 `west --version && nrfutil version && arm-none-eabi-gcc --version`（nRF Connect SDK v3.0.x / nRF Util 8.x）；操作要点：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **配置菜单**：命令 `west build -t menuconfig -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay。
5. **板卡列表** — 执行 `west boards | grep -i nrf`（nRF Connect SDK v3.0.x）；操作要点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；执行前确认端口/目标/权限与环境变量。
6. **烧录**：`west flash -d build --erase`；版本边界：nRF Connect SDK v3.0.x；备注：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；失败时先看首个 error/日志，不要反复盲目重试。
7. **构建（board target）**：命令 `west build -b nrf52840dk/nrf52840 --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
8. **nrfutil 设备管理** — 执行 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`（nrfutil 8.x / nRF Util Device）；操作要点：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项；执行前确认端口/目标/权限与环境变量。
9. **Zephyr 配置检查**：`west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config | head`；版本边界：nRF Connect SDK v3.0.x；备注：查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf；失败时先看首个 error/日志，不要反复盲目重试。
10. **probe-rs 运行**：命令 `probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`；适用/版本：probe-rs 0.26+；说明：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
11. **DFU 包生成** — 执行 `nrfutil dfu genpkg --application build/zephyr/zephyr.hex --key-file priv.pem dfu.zip`（nrfutil 8.x / MCUboot key）；操作要点：私钥不入库；版本/签名校验；nRF5 SDK 旧 DFU 与 NCS MCUboot 包格式不同；执行前确认端口/目标/权限与环境变量。
12. **看门狗/复位原因**：`nrfjprog --readregs --family NRF52 | head`；版本边界：nrfjprog 10.x；备注：读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 运行/复位/RTT | west build -t run -d build | nRF Connect SDK v3.0.x | RTT 日志需 J-Link；终端用 'nrf5340'/'nrf52840'；'west attach' 附加调试 |
| 环境检查 | west --version && nrfutil version && arm-none-eabi-gcc --version | nRF Connect SDK v3.0.x / nRF Util 8.x | NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |
| 配置菜单 | west build -t menuconfig -d build | nRF Connect SDK v3.0.x | 配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| 烧录 | west flash -d build --erase | nRF Connect SDK v3.0.x | 光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突 |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# 运行/复位/RTT | nRF Connect SDK v3.0.x
west build -t run -d build
# 环境检查 | nRF Connect SDK v3.0.x / nRF Util 8.x
west --version && nrfutil version && arm-none-eabi-gcc --version
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# 配置菜单 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
```

## 使用与核验建议

在 nRF52832 / nRF52810 上落实「运行/复位/RTT」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
- 边界条件：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「运行/复位/RTT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「运行/复位/RTT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-015](./r01-nrf52-toolchain-015.md)

---

**上一篇**：[nRF52 工具链命令速查表：系统/工具链清理（nRF52-DK (PCA10040) · R0](./r01-nrf52-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：Zephyr 配置检查（nRF52840-DK (PCA10056](./r01-nrf52-toolchain-005.md)
