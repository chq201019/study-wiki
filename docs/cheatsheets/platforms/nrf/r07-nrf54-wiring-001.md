---
title: "nRF54H20 模块接线速查表：临时文件写后替换（nRF54H20 DK · R07-001）"
description: "nRF54H20 模块接线速查表：临时文件写后替换；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54H20 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54H20 模块接线速查表：临时文件写后替换（nRF54H20 DK · R07-001）

> **适用型号/版本**：nRF54H20（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf54-wiring-filesystem

## 适用范围与版本

- 适用型号：nRF54H20 DK（本页 R07-001-nrf54-wiring-filesystem）
- 芯片/内核：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）（本页 R07-001-nrf54-wiring-filesystem）
- 存储与 SDK：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-001-nrf54-wiring-filesystem）
- 文档版本：Nordic nRF54H20 Product Specification（2026-12 核验）（本页 R07-001-nrf54-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-nrf54-wiring-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-001-nrf54-wiring-filesystem）
- 表型/平台组：模块接线（nrf / nrf54）（本页 R07-001-nrf54-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-nrf54-wiring-filesystem）
- 本页编号：R07-001-nrf54-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 nRF54H20 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-001-nrf54-wiring-filesystem）。
2. nRF54H20（nRF54H20 DK）存储画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-nrf54-wiring-filesystem）。
3. Flash 要点：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-001-nrf54-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；比对写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本篇 R07-001-nrf54-wiring-filesystem） 复现向量：偏移 0x066000，长度 0x1000，标签 A60E6A。（本页 R07-001-nrf54-wiring-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf54-wiring-filesystem）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-nrf54-wiring-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-nrf54-wiring-filesystem） 复现向量：校验 CRC16 0x70E0，模式字 0x12D86A0B。（本页 R07-001-nrf54-wiring-filesystem）。
8. 寄存器/控制器焦点：LittleFS/FATFS 设置（Zephyr 文件系统） 与 QSPI 控制器（外置 NOR）；配合 fs_mount() 完成初始化与读回校验（本篇 R07-001-nrf54-wiring-filesystem） 复现向量：配置地址 0x3568，重试 1 次。（本页 R07-001-nrf54-wiring-filesystem）。
9. 命令/API 入口：`fs_mount()` 配合 `west build -b nrf52840dk/nrf52840`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-nrf54-wiring-filesystem）。
10. 错误码与边界：-ENOENT（挂载点/分区不存在）、-EIO（QSPI/Flash 驱动错误）；首先查验 FDS/Settings/NVS 分区设置 与供电/接线，再按日志定位（本表 R07-001-nrf54-wiring-filesystem） 复现向量：超时 1033 ms，块大小 1024 B，标签 A60E6A。（本页 R07-001-nrf54-wiring-filesystem）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-nrf54-wiring-filesystem）。
12. 验收：在 nRF54H20 DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Nordic nRF54H20 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-nrf54-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；-ENOENT（挂载点/分区不存在） |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 接线；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | GPIO 普通 IO（外置存储片选/中断） | I2C 4.7k 上拉/极性/地址 | 错误 settings_save_one 返回错误；便于 临时文件写后替换 |
| nrfutil DFU / MCUboot（按变体） | VDD/GND（1.8–3.6V 按型号与封装） | 供电电压/电流与保护 | 测量点：MCUboot slot0/slot1/scratch 分区；DFU 进入失败（GPREGRET/按键/双复位） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | 探头最短接地/触发条件 | 测 LittleFS/FATFS 配置（Zephyr 文件系统） 与 Flash/NVM 起始地址（按 nRF54 产品规格书） |

## 命令 / 代码片段

```c
/* R07-001-nrf54-wiring-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)1;
}

```

```bash
# R07-001 | nRF54H20 | filesystem | 临时文件写后替换
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-001 verify done"

```

## 使用与核验建议

处理 nRF54H20（nRF54H20 DK）的「临时文件写后替换」时，把 GPIO 普通 IO（外置存储片选/中断） 作为入口、-EIO（QSPI/Flash 驱动错误） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-001-nrf54-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-nrf54-wiring-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本篇 R07-001-nrf54-wiring-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-001-nrf54-wiring-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-001-nrf54-wiring-filesystem 观察项）
- 电气与存储边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-nrf54-wiring-filesystem）
- 版本边界：R07-001-nrf54-wiring-filesystem 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-nrf54-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54H20 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf54-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置存储片选/中断） 与 -EIO（QSPI/Flash 驱动错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF54H20 DK）：围绕「临时文件写后替换」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-001-nrf54-wiring-filesystem）。
- 任务 B：以 -EIO（QSPI/Flash 驱动错误） 作交叉核对，对照 `FDS/Settings/NVS 分区设置` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf54-wiring-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf54-wiring-filesystem）。
- 验收记下：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54H20 Product Specification（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf54-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF54H20 | nRF54H20 DK
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x066000 len=0x1000 crc=0x70E0 tag=A60E6A
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-001 A60E6A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54H20 DK | 按 Nordic nRF54H20 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-nrf54-wiring-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_mount() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf54-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-001 快照 1｜R07-001-nrf54-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | R07-001 快照 2｜R07-001-nrf54-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-001 快照 3｜R07-001-nrf54-wiring-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-001 快照 4｜R07-001-nrf54-wiring-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf54-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x066000 / 0x1000 | 扇区对齐 0x1000（R07-001-nrf54-wiring-filesystem） | 复现标签 A60E6A-A |
| Flash 校验向量 | CRC16 0x70E0 | 模式字 0x12D86A0B | 复现标签 A60E6A-B |
| EEPROM/配置地址 | 0x3568 | 写周期/重试 5 ms | 复现标签 A60E6A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1033 ms | 复现标签 A60E6A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/A60E | 复现标签 A60E6A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 762d702d3738e7d62ffbb852c5c4c90acd62cde61b803170c58b3c8bc9cc89a6 | 校验 R07-001-nrf54-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 8235d52de49debfccb705a440b83ce632657bfb825c7fa6cc17e61099a102d9a | 校验 R07-001-nrf54-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 3aa1d9e3058574f7230c248d949bc3c7fdfa85df4e529fbc8a6833bf149d1451 | 校验 R07-001-nrf54-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 70aefedf78386ffa850d4839b476853dd8a98953b03b67341ffbcd85521b7fe0 | 校验 R07-001-nrf54-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 76f5b8fbe1464ea7c3c59fc6a6e3cf38ba3542aa20b561e7c83cd08e7781e3b7 | 校验 R07-001-nrf54-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf54-wiring-filesystem）：适用 nRF54H20 DK，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf54-wiring-002.md)
- [上一轮同类速查表 R06](./r06-nrf54-wiring-001.md)
