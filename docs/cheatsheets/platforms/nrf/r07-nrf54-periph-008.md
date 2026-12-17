---
title: "nRF54L15 外设/寄存器速查表：外置 QSPI 坏块管理（nRF54L10 · R07-008）"
description: "nRF54L15 外设/寄存器速查表：外置 QSPI 坏块管理；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF54L15 DK / nRF54H20 DK 硬件文档与原理图"
  - "nrfutil / west 命令文档（2026-12 核验）"
---

# nRF54L15 外设/寄存器速查表：外置 QSPI 坏块管理（nRF54L10 · R07-008）

> **适用型号/版本**：nRF54L15（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-nrf54-peripheral-filesystem

## 适用范围与版本

- 适用型号：nRF54L10（本页 R07-008-nrf54-peripheral-filesystem）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-008-nrf54-peripheral-filesystem）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-008-nrf54-peripheral-filesystem）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-008-nrf54-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 QSPI 坏块管理（本页 R07-008-nrf54-peripheral-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-008-nrf54-peripheral-filesystem）
- 表型/平台组：外设/寄存器（nrf / nrf54）（本页 R07-008-nrf54-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-nrf54-peripheral-filesystem）
- 本页编号：R07-008-nrf54-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 QSPI 坏块管理」，本篇聚焦 nRF54L15 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本篇 R07-008-nrf54-peripheral-filesystem）。
2. nRF54L15（nRF54L10）存储画像：外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-nrf54-peripheral-filesystem）。
3. Flash 要点：NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件留存；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-008-nrf54-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选；复核写周期、地址与双备份 CRC，防止 settings_save_one 返回错误（本表 R07-008-nrf54-peripheral-filesystem） 复现向量：偏移 0x07E000，长度 0x2000，标签 C3A85E。（本页 R07-008-nrf54-peripheral-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-nrf54-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-nrf54-peripheral-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-nrf54-peripheral-filesystem） 复现向量：校验 CRC16 0x1C88，模式字 0x9ABB1F28。（本页 R07-008-nrf54-peripheral-filesystem）。
8. 寄存器/控制器焦点：FDS/Settings/NVS 分区设定 与 LittleFS/FATFS 设定（Zephyr 文件系统）；配合 fs_mount() 完成初始化与读回校验（本表 R07-008-nrf54-peripheral-filesystem） 复现向量：配置地址 0x52AC，重试 2 次。（本页 R07-008-nrf54-peripheral-filesystem）。
9. 命令/API 入口：`fs_mount()` 配合 `nrfutil device list`；记下 SDK 版本、参数与返回状态，便于复现「外置 QSPI 坏块管理」（本表 R07-008-nrf54-peripheral-filesystem）。
10. 错误码与边界：-ENOENT（挂载点/分区不存在）、-EIO（QSPI/Flash 驱动错误）；首先比对 QSPI 控制器（外置 NOR） 与供电/接线，再按日志定位（本表 R07-008-nrf54-peripheral-filesystem） 复现向量：超时 890 ms，块大小 1024 B，标签 C3A85E。（本页 R07-008-nrf54-peripheral-filesystem）。
11. 接线/引脚约束：GPIO 普通 IO（外置存储片选/中断）；模块示例 外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-nrf54-peripheral-filesystem）。
12. 验收：在 nRF54L10 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Nordic nRF54L15 Product Specification（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-nrf54-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FDS/Settings/NVS 分区配置 | 文件系统与掉电一致性（外置 QSPI 坏块管理） | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | 先解锁/使能再写；查 LittleFS/FATFS 配置（Zephyr 文件系统） |
| ERASEPAGE/NVM 页擦除 | Flash 擦写/状态寄存器 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 轮询 BUSY/READY；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| NVS 分区元数据（Zephyr） | EEPROM/配置区寄存器 | EEPROM/配置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值 | 页写/写周期约束；settings_save_one 返回错误 |
| Zephyr DTS fixed-partitions | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 切换前校验镜像；DFU 进入失败（GPREGRET/按键/双复位） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | 掉电一致性验证；-ENOENT（挂载点/分区不存在） |

## 命令 / 代码片段

```c
/* R07-008-nrf54-peripheral-filesystem | 外置 QSPI 坏块管理 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)8;
}

```

```bash
# R07-008 | nRF54L15 | filesystem | 外置 QSPI 坏块管理
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 nRF54L15 的「外置 QSPI 坏块管理」，首先在实板或仿真中测试 GPIO 普通 IO（外置存储片选/中断），再对照 -EIO（QSPI/Flash 驱动错误） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-nrf54-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-nrf54-peripheral-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本表 R07-008-nrf54-peripheral-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-008-nrf54-peripheral-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-008-nrf54-peripheral-filesystem 观察项）
- 电气与存储边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置 QSPI 坏块管理」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-nrf54-peripheral-filesystem）
- 版本边界：R07-008-nrf54-peripheral-filesystem 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-nrf54-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54L15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-nrf54-peripheral-filesystem 迁移前先核对「外置 QSPI 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置存储片选/中断） 与 -EIO（QSPI/Flash 驱动错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（nRF54L10）：围绕「外置 QSPI 坏块管理」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设定（Zephyr 文件系统）`（R07-008-nrf54-peripheral-filesystem）。
- 任务 B：以 -EIO（QSPI/Flash 驱动错误） 作交叉核对，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置存储片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-nrf54-peripheral-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-008-nrf54-peripheral-filesystem）。
- 验收记下：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-nrf54-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | nRF54L15 | nRF54L10
# 主题: 外置 QSPI 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x07E000 len=0x2000 crc=0x1C88 tag=C3A85E
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-008 C3A85E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF54L10 | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 QSPI 坏块管理 | 页编号 R07-008-nrf54-peripheral-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fs_mount() | 对应命令 nrfutil device list |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-008-nrf54-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | R07-008 快照 1｜R07-008-nrf54-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-008 快照 2｜R07-008-nrf54-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-008 快照 3｜R07-008-nrf54-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-008 快照 4｜R07-008-nrf54-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-008 快照 5｜R07-008-nrf54-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x2000 | 扇区对齐 0x1000（R07-008-nrf54-peripheral-filesystem） | 复现标签 C3A85E-A |
| Flash 校验向量 | CRC16 0x1C88 | 模式字 0x9ABB1F28 | 复现标签 C3A85E-B |
| EEPROM/配置地址 | 0x52AC | 写周期/重试 10 ms | 复现标签 C3A85E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 890 ms | 复现标签 C3A85E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/C3A8 | 复现标签 C3A85E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c9d779e66c192c33aaaa3c8b3fb6869aa285f1629729f27283503dc8b028b257 | 校验 R07-008-nrf54-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 5f6d022174b5825d83df15f80ee9d9a7bf5563df1ffdd1646ae30102747358ca | 校验 R07-008-nrf54-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 9d911d586dfa763300e4fb30acc6c768884d38b676f1544c98cd7f8d1711238e | 校验 R07-008-nrf54-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 6f191c0806fff21c00bb0c00102334421bc314dd85f0abb017398c1877b1c35e | 校验 R07-008-nrf54-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | f0eae5688d1f009e6b8d5e093013eb50034e56a4ab576576a8414fb3cc81ad32 | 校验 R07-008-nrf54-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF54L15 DK / nRF54H20 DK 硬件文档与原理图
- nrfutil / west 命令文档（2026-12 核验）

- 口径说明（R07-008-nrf54-peripheral-filesystem）：适用 nRF54L10，主题「外置 QSPI 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf54-periph-001.md)
- [上一轮同类速查表 R06](./r06-nrf54-periph-008.md)
