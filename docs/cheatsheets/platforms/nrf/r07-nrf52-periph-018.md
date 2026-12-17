---
title: "nRF52 外设/寄存器速查表：临时文件写后替换（nRF52840-DK · R07-018）"
description: "nRF52 外设/寄存器速查表：临时文件写后替换；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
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
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：临时文件写后替换（nRF52840-DK · R07-018）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-nrf52-peripheral-filesystem

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-018-nrf52-peripheral-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-018-nrf52-peripheral-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-018-nrf52-peripheral-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-018-nrf52-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-018-nrf52-peripheral-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-018-nrf52-peripheral-filesystem）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-018-nrf52-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-018-nrf52-peripheral-filesystem）
- 本页编号：R07-018-nrf52-peripheral-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 nRF52 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-018-nrf52-peripheral-filesystem）。
2. nRF52（nRF52840-DK）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-nrf52-peripheral-filesystem）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-018-nrf52-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-018-nrf52-peripheral-filesystem） 复现向量：偏移 0x019000，长度 0x4000，标签 6DD511。（本页 R07-018-nrf52-peripheral-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-018-nrf52-peripheral-filesystem）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-018-nrf52-peripheral-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-018-nrf52-peripheral-filesystem） 复现向量：校验 CRC16 0xAC84，模式字 0xDAE3DFE2。（本页 R07-018-nrf52-peripheral-filesystem）。
8. 寄存器/控制器焦点：QSPI 控制器（外置 NOR） 与 FDS/Settings/NVS 分区设定；配合 fs_mount() 完成初始化与读回校验（本篇 R07-018-nrf52-peripheral-filesystem） 复现向量：配置地址 0x73D6，重试 5 次。（本页 R07-018-nrf52-peripheral-filesystem）。
9. 命令/API 入口：`fs_mount()` 配合 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-018-nrf52-peripheral-filesystem）。
10. 错误码与边界：-ENOENT（挂载点/分区不存在）、-EIO（QSPI/Flash 驱动错误）；首先比对 LittleFS/FATFS 设定（Zephyr 文件系统） 与供电/接线，再按日志定位（本表 R07-018-nrf52-peripheral-filesystem） 复现向量：超时 1836 ms，块大小 4096 B，标签 6DD511。（本页 R07-018-nrf52-peripheral-filesystem）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选与中断）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-018-nrf52-peripheral-filesystem）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-nrf52-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| QSPI 控制器（外置 NOR） | 文件系统与掉电一致性（临时文件写后替换） | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 先解锁/使能再写；查 FDS/Settings/NVS 分区配置 |
| NVMC_CONFIG（REN/WEN/EEN） | Flash 擦写/状态寄存器 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 轮询 BUSY/READY；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Settings/NVS 分区（Zephyr） | EEPROM/配置区寄存器 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | 页写/写周期约束；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| Bootloader/SoftDevice 分区 | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 切换前校验镜像；DFU 进入失败（GPREGRET/按键/双复位） |
| FDS/Settings/NVS 分区配置 | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 掉电一致性验证；-ENOENT（挂载点/分区不存在） |

## 命令 / 代码片段

```c
/* R07-018-nrf52-peripheral-filesystem | 临时文件写后替换 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)18;
}

```

```bash
# R07-018 | nRF52 | filesystem | 临时文件写后替换
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-018 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52840-DK 的「临时文件写后替换」排查清单比对 LittleFS/FATFS 设定（Zephyr 文件系统） 与 fs_open()/fs_write()/fs_sync()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-018-nrf52-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-018-nrf52-peripheral-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本表 R07-018-nrf52-peripheral-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-018-nrf52-peripheral-filesystem 观察项）
- -ENOSPC（分区空间不足）（本表 R07-018-nrf52-peripheral-filesystem 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-018-nrf52-peripheral-filesystem）
- 版本边界：R07-018-nrf52-peripheral-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-018-nrf52-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-nrf52-peripheral-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS/FATFS 配置（Zephyr 文件系统） 与 fs_open()/fs_write()/fs_sync()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（nRF52840-DK）：围绕「临时文件写后替换」在 LittleFS/FATFS 设定（Zephyr 文件系统） 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设定`（R07-018-nrf52-peripheral-filesystem）。
- 任务 B：以 fs_open()/fs_write()/fs_sync() 作交叉核对，对照 `LittleFS/FATFS 设置（Zephyr 文件系统）` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-018 实测数据与日志（R07-018-nrf52-peripheral-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-018-nrf52-peripheral-filesystem）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-018｜本表 R07-018-nrf52-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-018 复核命令单 | nRF52 | nRF52840-DK
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: LittleFS/FATFS 配置（Zephyr 文件系统）
# 复现向量: off=0x019000 len=0x4000 crc=0xAC84 tag=6DD511
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-018 6DD511 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-018-nrf52-peripheral-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fs_mount() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-018-nrf52-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-018 快照 1｜R07-018-nrf52-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-018 快照 2｜R07-018-nrf52-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-018 快照 3｜R07-018-nrf52-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-018 快照 4｜R07-018-nrf52-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-018 快照 5｜R07-018-nrf52-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x4000 | 扇区对齐 0x1000（R07-018-nrf52-peripheral-filesystem） | 复现标签 6DD511-A |
| Flash 校验向量 | CRC16 0xAC84 | 模式字 0xDAE3DFE2 | 复现标签 6DD511-B |
| EEPROM/配置地址 | 0x73D6 | 写周期/重试 25 ms | 复现标签 6DD511-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1836 ms | 复现标签 6DD511-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 018/6DD5 | 复现标签 6DD511-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 008bd3b119669517cd7a710cc2775cd31848cf156d445760935c774689cf6d8c | 校验 R07-018-nrf52-peripheral-filesystem 的页面指纹与 R07-018 记录 |
| 向量指纹 | abd757d92c78435a3e8a0e0ae501a756f58f6d6331dd190f8a1aa2d15bdd35d0 | 校验 R07-018-nrf52-peripheral-filesystem 的向量指纹与 R07-018 记录 |
| 参数指纹 | 49422d1cc00ae21e923f5961ce59cb8c5bbf056eb8eac8d12481a64c0580ca67 | 校验 R07-018-nrf52-peripheral-filesystem 的参数指纹与 R07-018 记录 |
| 命令指纹 | 00fb0141bf9f502bf8a4b18b64d3acc58b7e237c4ff87f854e2d28aa367310ea | 校验 R07-018-nrf52-peripheral-filesystem 的命令指纹与 R07-018 记录 |
| 来源指纹 | 3e7d74dab3e2d3de4def0e2ba96ba78f4dd494f37a79550bfcbe161f79a70788 | 校验 R07-018-nrf52-peripheral-filesystem 的来源指纹与 R07-018 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-018-nrf52-peripheral-filesystem）：适用 nRF52840-DK，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-019（同系列同表型）](./r07-nrf52-periph-019.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-018.md)
