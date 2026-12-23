---
title: "nRF52 工具链命令速查表：板卡列表（nRF52840-DK (PCA10056)）"
description: "nRF52 工具链命令速查表：板卡列表；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 工具链命令速查表：板卡列表（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **板卡列表**：命令 `west boards | grep -i nrf`；适用/版本：nRF Connect SDK v3.0.x；说明：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）。
2. **nrfjprog 烧录校验** — 执行 `nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52`（nrfjprog 10.x）；操作要点：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址；执行前确认端口/目标/权限与环境变量。
3. **Zephyr 配置检查**：`west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config | head`；版本边界：nRF Connect SDK v3.0.x；备注：查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口监控**：命令 `minicom -D /dev/ttyACM0 -b 115200`；适用/版本：minicom 2.9；说明：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q。
5. **probe-rs 运行** — 执行 `probe-rs run --chip nRF52840 build/zephyr/zephyr.elf`（probe-rs 0.26+）；操作要点：支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt；执行前确认端口/目标/权限与环境变量。
6. **nrfjprog 擦除**：`nrfjprog --eraseall -f NRF52`；版本边界：nRF Command Line Tools / nrfjprog 10.x；备注：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；失败时先看首个 error/日志，不要反复盲目重试。
7. **初始化 NCS 工作区**：命令 `west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；适用/版本：nRF Connect SDK v3.0.x；说明：需要网络与足够磁盘；`west zephyr-export`；工具链路径。
8. **Kconfig 片段导出** — 执行 `west build -t savedefconfig -d build`（nRF Connect SDK v3.0.x）；操作要点：导出最小 defconfig；便于评审/版本控制；执行前确认端口/目标/权限与环境变量。
9. **OpenOCD**：`openocd -f interface/jlink.cfg -f target/nrf52.cfg -c "program build/zephyr/merged.hex verify reset exit"`；版本边界：OpenOCD 0.12+；备注：不同芯片 target 配置不同（nrf53/nrf54 支持按版本）；板载调试器可用 CMSIS-DAP；失败时先看首个 error/日志，不要反复盲目重试。
10. **看门狗/复位原因**：命令 `nrfjprog --readregs --family NRF52 | head`；适用/版本：nrfjprog 10.x；说明：读取寄存器/调试信息；确认 APPROTECT/复位原因；不同探针支持不同。
11. **调试** — 执行 `west debug -d build`（nRF Connect SDK v3.0.x）；操作要点：启动 GDB/J-Link；HardFault 查栈/内存；RTT/串口日志辅助；执行前确认端口/目标/权限与环境变量。
12. **配置菜单**：`west build -t menuconfig -d build`；版本边界：nRF Connect SDK v3.0.x；备注：配置 Kconfig（CONFIG_*）；guiconfig 可视化；保存 prj.conf/overlay；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 板卡列表 | west boards \| grep -i nrf | nRF Connect SDK v3.0.x | 确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp） |
| nrfjprog 烧录校验 | nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52 | nrfjprog 10.x | merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址 |
| Zephyr 配置检查 | west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config \| head | nRF Connect SDK v3.0.x | 查 .config/defconfig 覆盖；Kconfig 依赖；保存 prj.conf |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |
| probe-rs 运行 | probe-rs run --chip nRF52840 build/zephyr/zephyr.elf | probe-rs 0.26+ | 支持 CMSIS-DAP/J-Link；nRF5340 双核需指定 core/ELF；RTT/defmt |
| nrfjprog 擦除 | nrfjprog --eraseall -f NRF52 | nRF Command Line Tools / nrfjprog 10.x | 系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover |

## 命令 / 代码片段

```bash
# nRF52 常用命令片段（按本表顺序执行）
# 板卡列表 | nRF Connect SDK v3.0.x
west boards | grep -i nrf
# nrfjprog 烧录校验 | nrfjprog 10.x
nrfjprog --program build/zephyr/merged.hex --chiperase --verify --reset -f NRF52
# Zephyr 配置检查 | nRF Connect SDK v3.0.x
west build -t menuconfig -d build && grep CONFIG_ build/zephyr/.config | head
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# probe-rs 运行 | probe-rs 0.26+
probe-rs run --chip nRF52840 build/zephyr/zephyr.elf
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF52 的「板卡列表」往往牵涉时钟、复用与电平三处约束，nRF52840-DK (PCA10056) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：确认准确 board target（如 nrf52dk/nrf52832、nrf5340dk/nrf5340/cpuapp、nrf54l15dk/nrf54l15/cpuapp）。
- 边界条件：merged.hex 含协议栈/网络核；单独应用核/网络核地址不同；校验失败查 hex/地址。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「板卡列表」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「板卡列表」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf52-toolchain-009](./r01-nrf52-toolchain-009.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 nRF52 迁到 nRF54：GPIO 与引脚映射（nRF52](./r01-nrf52-porting-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 工具链命令速查表：nRF5 SDK（仅 nRF52 旧工程）（nRF52840 Do](./r01-nrf52-toolchain-002.md)
