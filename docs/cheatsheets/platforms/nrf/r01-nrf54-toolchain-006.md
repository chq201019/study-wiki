---
title: "nRF54 工具链命令速查表：Zephyr 环境导出（nRF54L15）"
description: "nRF54 工具链命令速查表：Zephyr 环境导出；适用 nRF54L15 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF54 工具链命令速查表：Zephyr 环境导出（nRF54L15）

> **适用型号/版本**：nRF54（代表型号：nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：工具链命令（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Zephyr 环境导出**：命令 `west zephyr-export && west topdir`；适用/版本：Zephyr 4.x；说明：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR。
2. **nrfutil 烧录** — 执行 `nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_ALL`（nrfutil 8.x）；操作要点：确认芯片/探针支持 nRF54；合并 hex/信任根配置；执行前确认端口/目标/权限与环境变量。
3. **串口监控**：`minicom -D /dev/ttyACM0 -b 115200`；版本边界：minicom 2.9；备注：nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q；失败时先看首个 error/日志，不要反复盲目重试。
4. **nrfjprog 恢复**：命令 `nrfjprog --recover -f NRF52`；适用/版本：nrfjprog 10.x；说明：清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用。
5. **nRF5 SDK（仅 nRF52 旧工程）** — 执行 `make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify`（nRF5 SDK v17.1.0）；操作要点：旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理；执行前确认端口/目标/权限与环境变量。
6. **检查 board target**：`west boards | grep nrf54`；版本边界：nRF Connect SDK v3.0.x；备注：确认 nrf54l15dk/nrf54l15/cpuapp 等准确名称；版本差异；失败时先看首个 error/日志，不要反复盲目重试。
7. **OTA/DFU 签名**：命令 `west sign -t imgtool -- --key root-rsa-2048.pem && west build -b nrf52840dk/nrf52840 -- -DCONFIG_MCUBOOT_SIGNATURE_KEY_FILE=...`；适用/版本：nRF Connect SDK v3.0.x / imgtool；说明：MCUboot 签名/密钥管理；DFU 包生成（nrfutil dfu）；安全启动与 APPROTECT。
8. **功耗测量/PPK2** — 执行 `nrfutil ppk2 --port /dev/ttyACM0 measure`（nRF Power Profiler Kit II / nRF Connect for Desktop）；操作要点：测低功耗时断开调试器/DC-DC 配置；PPK2 供电并测电流；核对固件是否进睡眠；执行前确认端口/目标/权限与环境变量。
9. **nrfjprog 擦除**：`nrfjprog --eraseall -f NRF52`；版本边界：nRF Command Line Tools / nrfjprog 10.x；备注：系列参数 -f NRF52/NRF53（按工具版本）；APPROTECT 锁定用 --recover；失败时先看首个 error/日志，不要反复盲目重试。
10. **运行/复位/RTT**：命令 `west build -t run -d build`；适用/版本：nRF Connect SDK v3.0.x；说明：RTT 日志需 J-Link；终端用 `nrf5340`/`nrf52840`；`west attach` 附加调试。
11. **nRF54 功耗测量** — 执行 `nrfutil ppk2 measure --port /dev/ttyACM0`（PPK2 / nrfutil 8.x）；操作要点：断开调试器供电；测睡眠/广播峰值；核对 PM 配置；执行前确认端口/目标/权限与环境变量。
12. **初始化 NCS 工作区**：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；版本边界：nRF Connect SDK v3.0.x；备注：需要网络与足够磁盘；`west zephyr-export`；工具链路径；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Zephyr 环境导出 | west zephyr-export && west topdir | Zephyr 4.x | 供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR |
| nrfutil 烧录 | nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_ALL | nrfutil 8.x | 确认芯片/探针支持 nRF54；合并 hex/信任根配置 |
| 串口监控 | minicom -D /dev/ttyACM0 -b 115200 | minicom 2.9 | nRF DK 虚拟串口 P0.06/P0.08；Zephyr console UART 需配置 overlay；退出 Ctrl+A Ctrl+Q |
| nrfjprog 恢复 | nrfjprog --recover -f NRF52 | nrfjprog 10.x | 清空 Flash + 解 APPROTECT/读保护；会擦除设备；量产慎用 |
| nRF5 SDK（仅 nRF52 旧工程） | make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify | nRF5 SDK v17.1.0 | 旧 SDK 仅用于 nRF52 维护；新项目迁移到 NCS/Zephyr；SoftDevice 与 app 地址管理 |
| 检查 board target | west boards \| grep nrf54 | nRF Connect SDK v3.0.x | 确认 nrf54l15dk/nrf54l15/cpuapp 等准确名称；版本差异 |

## 命令 / 代码片段

```bash
# nRF54 常用命令片段（按本表顺序执行）
# Zephyr 环境导出 | Zephyr 4.x
west zephyr-export && west topdir
# nrfutil 烧录 | nrfutil 8.x
nrfutil device program --firmware build/zephyr/merged.hex --options chip_erase_mode=ERASE_ALL
# 串口监控 | minicom 2.9
minicom -D /dev/ttyACM0 -b 115200
# nrfjprog 恢复 | nrfjprog 10.x
nrfjprog --recover -f NRF52
# nRF5 SDK（仅 nRF52 旧工程） | nRF5 SDK v17.1.0
make -j && nrfjprog --program _build/nrf52840_xxaa.hex --chiperase --verify
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF54「Zephyr 环境导出」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF54L15 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：供其他工程/IDE 查找 Zephyr；检查 WEST_TOPDIR。
- 边界条件：确认芯片/探针支持 nRF54；合并 hex/信任根配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「Zephyr 环境导出」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Zephyr 环境导出」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-nrf54-toolchain-002](./r01-nrf54-toolchain-002.md)

---

**上一篇**：[nRF54 工具链命令速查表：nrfutil 设备管理（nRF54L15-DK (PCA1015](./r01-nrf54-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 模块接线速查表：DHT22/DHT11（nRF54L15-DK (PCA10156)](./r01-nrf54-wiring-001.md)
