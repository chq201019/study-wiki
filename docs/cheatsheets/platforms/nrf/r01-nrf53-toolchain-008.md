---
title: "nRF5340 工具链命令速查表：板卡列表（nRF5340 Audio DK）"
description: "nRF5340 工具链命令速查表：板卡列表；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 工具链命令速查表：板卡列表（nRF5340 Audio DK）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **板卡列表**：命令 `west boards | grep -i nrf`；适用/版本：nRF Connect SDK v3.0.x；说明：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）。
2. **probe-rs 运行** — 执行 `probe-rs run --chip nRF5340 build/zephyr/zephyr.elf`（probe-rs 0.26+）；操作要点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；执行前确认端口/目标/权限与环境变量。
3. **双核调试**：`west attach -d build-app`；版本边界：nRF Connect SDK v3.0.x；备注：J-Link/GDB 连接应用核；切换 core/ELF；网络核日志用 IPC/RTT；失败时先看首个 error/日志，不要反复盲目重试。
4. **应用核+网络核烧录**：命令 `west flash -d build-app && west flash -d build-net`；适用/版本：nRF Connect SDK v3.0.x；说明：两核都需烧录；APPROTECT 恢复；确认调试器支持双核/合并 hex。
5. **运行/复位/RTT** — 执行 `west build -t run -d build`（nRF Connect SDK v3.0.x）；操作要点：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试；执行前确认端口/目标/权限与环境变量。
6. **环境检查**：`west --version && nrfutil version && arm-none-eabi-gcc --version`；版本边界：nRF Connect SDK v3.0.x / nRF Util 8.x；备注：NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理；失败时先看首个 error/日志，不要反复盲目重试。
7. **功耗测量/PPK2**：命令 `nrfutil ppk2 --port /dev/ttyACM0 measure`；适用/版本：nRF Power Profiler Kit II / nRF Connect for Desktop；说明：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠。
8. **构建（board target）** — 执行 `west build -b nrf5340dk/nrf5340/cpuapp --pristine app`（nRF Connect SDK v3.0.x / Zephyr 4.x）；操作要点：板名格式随 NCS 版本变化（nrf52840dk/nrf52840）；nRF5340 需分别 build cpuapp/cpunet；pristine 清理；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD**：`openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；版本边界：OpenOCD 0.12+；备注：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；失败时先看首个 error/日志，不要反复盲目重试。
10. **OTA/DFU 签名**：命令 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；适用/版本：nRF Connect SDK v3.0.x / imgtool；说明：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT。
11. **调试** — 执行 `west debug -d build`（nRF Connect SDK v3.0.x）；操作要点：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助；执行前确认端口/目标/权限与环境变量。
12. **nrfutil 设备管理**：`nrfutil device list && nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_RANGES`；版本边界：nrfutil 8.x / nRF Util Device；备注：替代 nrfjprog 的新一代工具；确认固件/芯片系列与选项；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| probe-rs 运行 | probe-rs run --chip nRF5340 build/zephyr/zephyr.elf | probe-rs 0.26+ | 支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt |
| 双核调试 | west attach -d build-app | nRF Connect SDK v3.0.x | J-Link/GDB 连接应用核；切换 core/ELF；网络核日志用 IPC/RTT |
| 应用核+网络核烧录 | west flash -d build-app && west flash -d build-net | nRF Connect SDK v3.0.x | 两核都需烧录；APPROTECT 恢复；确认调试器支持双核/合并 hex |
| 运行/复位/RTT | west build -t run -d build | nRF Connect SDK v3.0.x | RTT 日志需 J-Link；终端用 'nrf5340'/'nrf52840'；'west attach' 附加调试 |
| 环境检查 | west --version && nrfutil version && arm-none-eabi-gcc --version | nRF Connect SDK v3.0.x / nRF Util 8.x | NCS 使用 west 管理；推荐独立 Python venv；nrfutil 用于 DFU/设备管理 |

## 命令 / 代码片段

```bash
# nRF5340 常用命令片段（按本表顺序执行）
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip nRF5340 build/zephyr/zephyr.elf
# 双核调试 | nRF Connect SDK v3.0.x
west attach -d build-app
# 应用核+网络核烧录 | nRF Connect SDK v3.0.x
west flash -d build-app && west flash -d build-net
# 运行/复位/RTT | nRF Connect SDK v3.0.x
west build -t run -d build
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF5340 的「板卡列表」往往牵涉时钟、复用与电平三处约束，nRF5340 Audio DK 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）。
- 边界条件：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「板卡列表」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「板卡列表」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf53-toolchain-003](./r01-nrf53-toolchain-003.md)

---

**上一篇**：[nRF5340 工具链命令速查表：双核 DFU 包（nRF5340-DK (PCA10095)](./r01-nrf53-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 模块接线速查表：SX1278 LoRa（nRF5340-DK (PCA10095](./r01-nrf53-wiring-001.md)
