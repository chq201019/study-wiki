---
title: "nRF52 工具链命令速查表：系统/工具链清理（nRF52-DK (PCA10040)）"
description: "nRF52 工具链命令速查表：系统/工具链清理；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52-DK (PCA10040) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52 工具链命令速查表：系统/工具链清理（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **系统/工具链清理**：命令 `west build -t clean && west build -t pristine`；适用/版本：nRF Connect SDK v3.0.x；说明：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree。
2. **构建（board target）** — 执行 `west build -b nrf52840dk/nrf52840 --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
3. **OTA/DFU 签名**：`west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；版本边界：nRF Connect SDK v3.0.x / imgtool；备注：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；失败时先看首个 error/日志，不要反复盲目重试。
4. **J-Link 命令**：命令 `JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`；适用/版本：SEGGER J-Link 8.x；说明：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
5. **配置菜单** — 执行 `west build -t menuconfig -d build`（nRF Connect SDK v3.0.x）；操作要点：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；执行前确认端口/目标/权限与环境变量。
6. **OpenOCD**：`openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；版本边界：OpenOCD 0.12+；备注：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；失败时先看首个 error/日志，不要反复盲目重试。
7. **nrfutil 设备管理**：命令 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`；适用/版本：nrfutil 8.x / nRF Util Device；说明：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项。
8. **看门狗/复位原因** — 执行 `nrfjprog --readregs --family NRF52 | head`（nrfjprog 10.x）；操作要点：读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同；执行前确认端口/目标/权限与环境变量。
9. **烧录**：`west flash -d build --erase`；版本边界：nRF Connect SDK v3.0.x；备注：光标/J-Link/nRF5340 DK 板载调试器；erase 避免旧配置/APPROTECT 冲突；失败时先看首个 error/日志，不要反复盲目重试。
10. **nrfjprog 烧录校验**：命令 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；适用/版本：nrfjprog 10.x；说明：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址。
11. **probe-rs 运行** — 执行 `probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`（probe-rs 0.26+）；操作要点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；执行前确认端口/目标/权限与环境变量。
12. **板卡列表**：`west boards | grep -i nrf`；版本边界：nRF Connect SDK v3.0.x；备注：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 系统/工具链清理 | west build -t clean && west build -t pristine | nRF Connect SDK v3.0.x | 配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree |
| 构建（board target） | west build -b nrf52840dk/nrf52840 --pristine app | nRF Connect SDK v3.0.x / Zephyr 4.x | 板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理 |
| OTA/DFU 签名 | west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=... | nRF Connect SDK v3.0.x / imgtool | MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT |
| J-Link 命令 | JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| 配置菜单 | west build -t menuconfig -d build | nRF Connect SDK v3.0.x | 配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay |
| OpenOCD | openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit" | OpenOCD 0.12+ | 不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# 系统/工具链清理 | nRF Connect SDK v3.0.x
west build -t clean && west build -t pristine
# 构建（board target） | nRF Connect SDK v3.0.x / Zephyr 4.x
west build -b nrf52840dk/nrf52840 --pristine app
# OTA/DFU 签名 | nRF Connect SDK v3.0.x / imgtool
west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1
# 配置菜单 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build
```

## 使用与核验建议

把本表当作 nRF52 的「系统/工具链清理」检查单：硬件上先查 nRF52-DK (PCA10040) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree。
- 边界条件：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「系统/工具链清理」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「系统/工具链清理」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-013](./r01-nrf52-toolchain-013.md)

---

**上一篇**：[nRF52 工具链命令速查表：nRF5 SDK（仅 nRF52 旧工程）（nRF52840 Do](./r01-nrf52-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：运行/复位/RTT（nRF52832 / nRF52810 · R](./r01-nrf52-toolchain-004.md)
