---
title: "nRF52/53/54 跨系列工具链命令速查表：nrfjprog 擦除（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）"
description: "nRF52/53/54 跨系列工具链命令速查表：nrfjprog 擦除；适用 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52-DK vs nRF5340-DK vs nRF54L15-DK / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# nRF52/53/54 跨系列工具链命令速查表：nrfjprog 擦除（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nrfjprog 擦除**：命令 `nrfjprog --eraseall -f NRF52`；适用/版本：nRF Command Line Tools / nrfjprog 10.x；说明：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover。
2. **J-Link 命令** — 执行 `JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1`（SEGGER J-Link 8.x）；操作要点：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电；执行前确认端口/目标/权限与环境变量。
3. **环境检查**：`west --version && nrfutil version && arm-none-eabi-gcc --version`；版本边界：nRF Connect SDK v3.0.x / nRF Util 8.x；备注：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；失败时先看首个 error/日志，不要反复盲目重试。
4. **OpenOCD**：命令 `openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；适用/版本：OpenOCD 0.12+；说明：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP。
5. **系统/工具链清理** — 执行 `west build -t clean && west build -t pristine`（nRF Connect SDK v3.0.x）；操作要点：配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree；执行前确认端口/目标/权限与环境变量。
6. **OTA/DFU 签名**：`west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；版本边界：nRF Connect SDK v3.0.x / imgtool；备注：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT；失败时先看首个 error/日志，不要反复盲目重试。
7. **构建（board target）**：命令 `west build -b nrf52840dk/nrf52840 --pristine app`；适用/版本：nRF Connect SDK v3.0.x / Zephyr 4.x；说明：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理。
8. **初始化 NCS 工作区** — 执行 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`（nRF Connect SDK v3.0.x）；操作要点：需要网络与足够磁盘；`west zephyr-export`；工具链路径；执行前确认端口/目标/权限与环境变量。
9. **功耗测量/PPK2**：`nrfutil ppk2 --port /dev/ttyACM0 measure`；版本边界：nRF Power Profiler Kit II / nRF Connect for Desktop；备注：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；失败时先看首个 error/日志，不要反复盲目重试。
10. **nrfjprog 烧录校验**：命令 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`；适用/版本：nrfjprog 10.x；说明：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址。
11. **nrfutil 设备管理** — 执行 `nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`（nrfutil 8.x / nRF Util Device）；操作要点：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项；执行前确认端口/目标/权限与环境变量。
12. **板卡列表**：`west boards | grep -i nrf`；版本边界：nRF Connect SDK v3.0.x；备注：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |
| J-Link 命令 | JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1 | SEGGER J-Link 8.x | APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电 |
| 环境检查 | west --version && nrfutil version && arm-none-eabi-gcc --version | nRF Connect SDK v3.0.x / nRF Util 8.x | NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理 |
| OpenOCD | openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit" | OpenOCD 0.12+ | 不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP |
| 系统/工具链清理 | west build -t clean && west build -t pristine | nRF Connect SDK v3.0.x | 配置/设备树/DTS 改动后 pristine 重建；检查 build/zephyr/.config 与 devicetree |
| OTA/DFU 签名 | west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=... | nRF Connect SDK v3.0.x / imgtool | MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT |

## 命令 / 代码片段

```bash
# nRF52/53/54 跨系列 常用命令片段（按本表顺序执行）
# nrfjprog 擦除 | nRF Command Line Tools / nrfjprog 10.x
nrfjprog --eraseall -f NRF52
# J-Link 命令 | SEGGER J-Link 8.x
JLinkExe -device nRF52840 -if SWD -speed 4000 -autoconnect 1
# 环境检查 | nRF Connect SDK v3.0.x / nRF Util 8.x
west --version && nrfutil version && arm-none-eabi-gcc --version
# OpenOCD | OpenOCD 0.12+
openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"
# 系统/工具链清理 | nRF Connect SDK v3.0.x
west build -t clean && west build -t pristine
```

## 使用与核验建议

在 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 上落实「nrfjprog 擦除」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover。
- 边界条件：APPROTECT 会阻止连接；需要 nrfjprog --recover；VCC 检测/供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「nrfjprog 擦除」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nrfjprog 擦除」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-nrf-cross-toolchain-002](./r01-nrf-cross-toolchain-002.md)

---

**上一篇**：[nRF52/53/54 跨系列工具链命令速查表：probe-rs 运行（nRF52840 vs](./r01-nrf-cross-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列工具链命令速查表：J-Link 命令（nRF52840 vs n](./r01-nrf-cross-toolchain-005.md)
