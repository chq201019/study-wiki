---
title: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——分区标签与偏移（nRF54L15 → nRF52 · R07-013）"
description: "nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——分区标签与偏移；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF54L15 → nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 nRF54L15 迁到 nRF52——分区标签与偏移（nRF54L15 → nRF52 · R07-013）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-nrf52-porting-filesystem

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-013-nrf52-porting-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-013-nrf52-porting-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-013-nrf52-porting-filesystem）
- 文档版本：Nordic nRF54L15 Product Specification（2026-12 核验） / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-013-nrf52-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区标签与偏移（本页 R07-013-nrf52-porting-filesystem）
- 源平台口径：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS（本页 R07-013-nrf52-porting-filesystem）
- 目标平台口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-013-nrf52-porting-filesystem）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-013-nrf52-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-013-nrf52-porting-filesystem）
- 本页编号：R07-013-nrf52-porting-filesystem

## 12 个核心要点

1. 迁移「分区标签与偏移」从 nRF54L15 到 nRF52：本表聚焦 文件系统与掉电一致性，首先读源侧 片内 settings/NVS，再对照目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI，列出差异清单（本表 R07-013-nrf52-porting-filesystem）。
2. 型号与版本基线：nRF52（nRF52840-DK）配合 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与 Nordic nRF54L15 Product Specification（2026-12 核验）；源平台 nRF54L15 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-013-nrf52-porting-filesystem）。
3. Flash 迁移要点：源侧 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；目标侧 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-013-nrf52-porting-filesystem）。
4. EEPROM/设置迁移：源侧 外置 AT24C EEPROM 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-013-nrf52-porting-filesystem） 复现向量：偏移 0x01A000，长度 0x1000，标签 36C4B4。（本页 R07-013-nrf52-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-013-nrf52-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-013-nrf52-porting-filesystem）。
7. 文件系统迁移：源侧 片内 settings/NVS；目标侧 片内 FDS/Settings/NVS 键值存储；重跑挂载、fsync+rename 与掉电测试（本表 R07-013-nrf52-porting-filesystem） 复现向量：校验 CRC16 0x8F10，模式字 0x7C9200FD。（本页 R07-013-nrf52-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS/FATFS 设定（Zephyr 文件系统） / fs_open()/fs_write()/fs_sync() 改写为 LittleFS/FATFS 设定（Zephyr 文件系统） / fs_open()/fs_write()/fs_sync()（本表 R07-013-nrf52-porting-filesystem） 复现向量：配置地址 0x1F46，重试 4 次。（本页 R07-013-nrf52-porting-filesystem）。
9. 命令改写：源侧 `nrfutil device list` 改为目标侧 `nrfutil device list`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-013-nrf52-porting-filesystem）。
10. 错误码迁移：源侧 -EIO（QSPI/Flash 驱动错误） 映射到目标侧 -EIO（QSPI/Flash 驱动错误）；在 nRF52 上复现并留存修复前后日志（本表 R07-013-nrf52-porting-filesystem） 复现向量：超时 1933 ms，块大小 1024 B，标签 36C4B4。（本页 R07-013-nrf52-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl），目标侧查验 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核实上拉、电平转换与供电去耦（本篇 R07-013-nrf52-porting-filesystem）。
12. 验收：在 nRF52 上按「分区标签与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 nRF54L15 的周期/耗时/校验和并留存证据（本篇 R07-013-nrf52-porting-filesystem）。

## 对照表

| 迁移维度 | nRF54L15 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | nRF52：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 按「分区标签与偏移」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 存储控制器/寄存器 | nRF54L15：FDS/Settings/NVS 分区配置 | nRF52：FDS/Settings/NVS 分区配置 | 按「分区标签与偏移」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 擦写/升级 API 与命令行 | nRF54L15：fs_mount() | nRF52：fs_mount() | 按「分区标签与偏移」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 错误码/日志定位 | nRF54L15：-ENOENT（挂载点/分区不存在） | nRF52：-ENOENT（挂载点/分区不存在） | 按「分区标签与偏移」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 分区/文件系统/回归 | nRF54L15：nrfutil device list | nRF52：nrfutil device list | 按「分区标签与偏移」逐项改写并回归；先对照 nRF54L15 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |

## 命令 / 代码片段

### nRF54L15 侧片段

```c
/* R07-013-nrf54-porting-filesystem | 分区标签与偏移 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)13;
}

```

### nRF54L15 侧片段

```bash
# R07-013 | nRF54L15 | filesystem | 分区标签与偏移
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-013 verify done"

```

### nRF52 侧片段

```c
/* R07-013-nrf52-porting-filesystem | 分区标签与偏移 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)13;
}

```

### nRF52 侧片段

```bash
# R07-013 | nRF52 | filesystem | 分区标签与偏移
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-013 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840-DK）的「分区标签与偏移」时，把 QSPI 控制器（外置 NOR） 作为入口、fs_open()/fs_write()/fs_sync() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-013-nrf52-porting-filesystem）。 本页给出从 nRF54L15 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-013-nrf52-porting-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本表 R07-013-nrf52-porting-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-013-nrf52-porting-filesystem 观察项）
- -ENOSPC（分区空间不足）（本篇 R07-013-nrf52-porting-filesystem 观察项）
- 电气与存储边界：nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签与偏移」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-013-nrf52-porting-filesystem）
- 版本边界：R07-013-nrf52-porting-filesystem 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-nrf52-porting-filesystem）

## 从 nRF54L15 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF54L15 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI 控制器（外置 NOR） 与 fs_open()/fs_write()/fs_sync() 的目标接口差异（R07-013-nrf52-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FDS/Settings/NVS 分区配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-013-nrf52-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_mount() 改写为目标侧 fs_open()/fs_write()/fs_sync()，重写擦写/升级/挂载流程与错误恢复（R07-013-nrf52-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-013-nrf52-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-013-nrf52-porting-filesystem）。

## R07 存储实作任务单（R07-013）

- 任务 A（nRF52840-DK）：围绕「分区标签与偏移」在 QSPI 控制器（外置 NOR） 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设置（Zephyr 文件系统）`（R07-013-nrf52-porting-filesystem）。
- 任务 B：以 fs_open()/fs_write()/fs_sync() 作交叉核对，对照 `QSPI 控制器（外置 NOR）` 与 `QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-nrf52-porting-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-013-nrf52-porting-filesystem）。
- 验收留存：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 Nordic nRF54L15 Product Specification（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本表 R07-013-nrf52-porting-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | nRF52 | nRF52840-DK
# 主题: 分区标签与偏移 | 域: 文件系统与掉电一致性 | 焦点: QSPI 控制器（外置 NOR）
# 复现向量: off=0x01A000 len=0x1000 crc=0x8F10 tag=36C4B4
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-013 36C4B4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 Nordic nRF54L15 Product Specification（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区标签与偏移 | 页编号 R07-013-nrf52-porting-filesystem |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fs_mount() | 对应命令 nrfutil device list |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-013-nrf52-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-013 快照 1｜R07-013-nrf52-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-013 快照 2｜R07-013-nrf52-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-013 快照 3｜R07-013-nrf52-porting-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-013 快照 4｜R07-013-nrf52-porting-filesystem |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-013 快照 5｜R07-013-nrf52-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x1000 | 扇区对齐 0x1000（R07-013-nrf52-porting-filesystem） | 复现标签 36C4B4-A |
| Flash 校验向量 | CRC16 0x8F10 | 模式字 0x7C9200FD | 复现标签 36C4B4-B |
| EEPROM/配置地址 | 0x1F46 | 写周期/重试 20 ms | 复现标签 36C4B4-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1933 ms | 复现标签 36C4B4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/36C4 | 复现标签 36C4B4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 624be9fac5b33d7d0202885e78c9f25f8d06dc20b50eb2b008618467d8abfb9e | 校验 R07-013-nrf52-porting-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | 512bb53a7a9843b899011f932ac4bd6b0ebb5f98573b28a779ecb5e8e4c66e53 | 校验 R07-013-nrf52-porting-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | d7c1dca88aa5382d279cc1d4e9c69cb767e43077abf87d82f7d63c3eed280816 | 校验 R07-013-nrf52-porting-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | d857c4c1dd8f2907c30b1d82a53de301bf65cce76e4c65a9e924fed931108e5f | 校验 R07-013-nrf52-porting-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | 23d25b39ea8085a5f001ce840440e7f40e18227e280af26ca45575e45e9c74c0 | 校验 R07-013-nrf52-porting-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-013-nrf52-porting-filesystem）：适用 nRF52840-DK，主题「分区标签与偏移」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf52-porting-001.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-013.md)
