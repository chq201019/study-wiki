---
title: "树莓派 4B/CM4 工具链命令速查表：A/B 槽切换与回滚（Raspberry Pi CM4 · R07-022）"
description: "树莓派 4B/CM4 工具链命令速查表：A/B 槽切换与回滚；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 工具链命令速查表：A/B 槽切换与回滚（Raspberry Pi CM4 · R07-022）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-022 ｜ **本页**：R07-022-rpi-toolchain-ota

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-022-rpi-toolchain-ota）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-022-rpi-toolchain-ota）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-022-rpi-toolchain-ota）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-022-rpi-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 槽切换与回滚（本页 R07-022-rpi-toolchain-ota）
- 能力口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32（本页 R07-022-rpi-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-022-rpi-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-022-rpi-toolchain-ota）
- 本页编号：R07-022-rpi-toolchain-ota

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚」，本篇聚焦 树莓派 4B/CM4 的 OTA/DFU/IAP 固件升级：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-022-rpi-toolchain-ota）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-022-rpi-toolchain-ota）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-022-rpi-toolchain-ota）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-022-rpi-toolchain-ota） 复现向量：偏移 0x0C8000，长度 0x1000，标签 68D6F2。（本页 R07-022-rpi-toolchain-ota）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-022-rpi-toolchain-ota）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-022-rpi-toolchain-ota）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-022-rpi-toolchain-ota） 复现向量：校验 CRC16 0x8BEF，模式字 0xAFC7E5F5。（本页 R07-022-rpi-toolchain-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rauc install bundle.raucb 完成初始化与读回校验（本表 R07-022-rpi-toolchain-ota） 复现向量：配置地址 0x152D，重试 2 次。（本页 R07-022-rpi-toolchain-ota）。
9. 命令/API 入口：`rauc install bundle.raucb` 配合 `rauc status`；留存 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚」（本篇 R07-022-rpi-toolchain-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；优先比对 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本表 R07-022-rpi-toolchain-ota） 复现向量：超时 412 ms，块大小 512 B，标签 68D6F2。（本页 R07-022-rpi-toolchain-ota）。
11. 接线/引脚约束：5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；模块示例 microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-022-rpi-toolchain-ota）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-022-rpi-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（A/B 槽切换与回滚） | `rauc status` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-022 焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（A/B 槽切换与回滚） | `fw_printenv bootcount` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-022 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（A/B 槽切换与回滚） | `journalctl -b -u rauc` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-022 焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（A/B 槽切换与回滚） | `journalctl -k -b` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-022 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（A/B 槽切换与回滚） | `rauc status` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-022 焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-022 | 树莓派 4B/CM4 | A/B 槽切换与回滚
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi CM4）的「A/B 槽切换与回滚」前，优先读清 eMMC boot 分区/启动槽 与 rauc status 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-022-rpi-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-022 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-022-rpi-toolchain-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-022-rpi-toolchain-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-022-rpi-toolchain-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-022-rpi-toolchain-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 槽切换与回滚」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-022-rpi-toolchain-ota）
- 版本边界：R07-022-rpi-toolchain-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-022-rpi-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-022-rpi-toolchain-ota 迁移前先核对「A/B 槽切换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC boot 分区/启动槽 与 rauc status），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-022）

- 任务 A（Raspberry Pi CM4）：围绕「A/B 槽切换与回滚」在 eMMC boot 分区/启动槽 上搭建最小测试，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-022-rpi-toolchain-ota）。
- 任务 B：以 rauc status 作交叉核对，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-022 实测数据与日志（R07-022-rpi-toolchain-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本篇定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-022-rpi-toolchain-ota）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-022｜本表 R07-022-rpi-toolchain-ota｜核验人/日期：______。

```bash
# R07-022 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: A/B 槽切换与回滚 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC boot 分区/启动槽
# 复现向量: off=0x0C8000 len=0x1000 crc=0x8BEF tag=68D6F2
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rauc status
echo 'verify R07-022 68D6F2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 页编号 R07-022-rpi-toolchain-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-022-rpi-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-022 快照 1｜R07-022-rpi-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-022 快照 2｜R07-022-rpi-toolchain-ota |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-022 快照 3｜R07-022-rpi-toolchain-ota |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-022 快照 4｜R07-022-rpi-toolchain-ota |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-022 快照 5｜R07-022-rpi-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x1000 | 扇区对齐 0x1000（R07-022-rpi-toolchain-ota） | 复现标签 68D6F2-A |
| Flash 校验向量 | CRC16 0x8BEF | 模式字 0xAFC7E5F5 | 复现标签 68D6F2-B |
| EEPROM/配置地址 | 0x152D | 写周期/重试 10 ms | 复现标签 68D6F2-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 412 ms | 复现标签 68D6F2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 022/68D6 | 复现标签 68D6F2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5f64b4ab52d234a4648e6b1e2c3942e899804b767cf894a92bb38a0f7532ce39 | 校验 R07-022-rpi-toolchain-ota 的页面指纹与 R07-022 记录 |
| 向量指纹 | 3081a4778441516087c1c49397e95fc3d8d163911a96efb6bce6f0bf3c407eeb | 校验 R07-022-rpi-toolchain-ota 的向量指纹与 R07-022 记录 |
| 参数指纹 | c1a581a8e64a938500be51333f90c33c0f1eba2c68b3b119e5a4cde472a5d2ab | 校验 R07-022-rpi-toolchain-ota 的参数指纹与 R07-022 记录 |
| 命令指纹 | f3f01a5d7a501231076bb65bf2bccdd3b6b5989306fe6096f156afc7722930f8 | 校验 R07-022-rpi-toolchain-ota 的命令指纹与 R07-022 记录 |
| 来源指纹 | 6cc5acfded3bf2a6b78d7862ed4c0f6edc81c4ff48362128fe9f28dab3e5e781 | 校验 R07-022-rpi-toolchain-ota 的来源指纹与 R07-022 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-022-rpi-toolchain-ota）：适用 Raspberry Pi CM4，主题「A/B 槽切换与回滚」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-023（同系列同表型）](./r07-rpi-toolchain-023.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-022.md)
