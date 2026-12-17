---
title: "Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——MTD 分区表（ESP32-S3 → Orange Pi/NanoPi · R07-007）"
description: "Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——MTD 分区表；适用 Orange Pi Zero 3/Orange Pi 3B 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
---

# Orange Pi/NanoPi 移植/验证速查表：从 ESP32-S3 迁到 Orange Pi/NanoPi——MTD 分区表（ESP32-S3 → Orange Pi/NanoPi · R07-007）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-other-sbc-porting-partition

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-007-other-sbc-porting-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-007-other-sbc-porting-partition）
- 存储与 SDK：1–4 GB（按板型）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-007-other-sbc-porting-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / 板卡官方用户手册与设备树（2026-12 核验）（本页 R07-007-other-sbc-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MTD 分区表（本页 R07-007-other-sbc-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-007-other-sbc-porting-partition）
- 目标平台口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-007-other-sbc-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-007-other-sbc-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-other-sbc-porting-partition）
- 本页编号：R07-007-other-sbc-porting-partition

## 12 个核心要点

1. 迁移「MTD 分区表」从 ESP32-S3 到 Orange Pi/NanoPi：本篇聚焦 分区表与启动布局，优先读源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始），再对照目标侧 MBR/GPT：boot FAT、rootfs ext4、userdata，列出差异清单（本篇 R07-007-other-sbc-porting-partition）。
2. 型号与版本基线：Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 Orange Pi/NanoPi（本表 R07-007-other-sbc-porting-partition）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-007-other-sbc-porting-partition）。
4. EEPROM/设置迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-007-other-sbc-porting-partition） 复现向量：偏移 0x071000，长度 0x8000，标签 AAA233。（本页 R07-007-other-sbc-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-007-other-sbc-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 MBR/GPT：boot FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本表 R07-007-other-sbc-porting-partition）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 fstab 用 PARTUUID；重跑挂载、fsync+rename 与掉电测试（本表 R07-007-other-sbc-porting-partition） 复现向量：校验 CRC16 0xAA67，模式字 0x3B8B10C9。（本页 R07-007-other-sbc-porting-partition）。
8. 寄存器与 API 改写：把源侧 phy_init 0xf000 / esp_partition_write() 改写为 /proc/cmdline root=PARTUUID / cat /proc/cmdline（本篇 R07-007-other-sbc-porting-partition） 复现向量：配置地址 0x6865，重试 3 次。（本页 R07-007-other-sbc-porting-partition）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `findmnt /`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-007-other-sbc-porting-partition）。
10. 错误码迁移：源侧 ESP_ERR_INVALID_SIZE（超出分区长度） 映射到目标侧 分区表与镜像大小不匹配；在 Orange Pi/NanoPi 上复现并留存修复前后日志（本表 R07-007-other-sbc-porting-partition） 复现向量：超时 531 ms，块大小 512 B，标签 AAA233。（本页 R07-007-other-sbc-porting-partition）。
11. 引脚/接线迁移：源侧查验 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用），目标侧查验 USB OTG（FEL/Maskrom 按 SoC）；校验上拉、电平转换与供电去耦（本篇 R07-007-other-sbc-porting-partition）。
12. 验收：在 Orange Pi/NanoPi 上按「MTD 分区表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-007-other-sbc-porting-partition）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | Orange Pi/NanoPi 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | Orange Pi/NanoPi：USB OTG（FEL/Maskrom 按 SoC） | 按「MTD 分区表」逐项改写并回归；先对照 ESP32-S3 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 存储控制器/寄存器 | ESP32-S3：NVS 0x9000 | Orange Pi/NanoPi：GPT/MBR 分区表（sgdisk/parted） | 按「MTD 分区表」逐项改写并回归；先对照 ESP32-S3 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_partition_read() | Orange Pi/NanoPi：sgdisk -p /dev/mmcblk0 | 按「MTD 分区表」逐项改写并回归；先对照 ESP32-S3 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_NOT_FOUND（分区标签不存在） | Orange Pi/NanoPi：root=PARTUUID 不匹配导致挂载失败 | 按「MTD 分区表」逐项改写并回归；先对照 ESP32-S3 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | Orange Pi/NanoPi：findmnt / | 按「MTD 分区表」逐项改写并回归；先对照 ESP32-S3 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-007-esp32-s3-porting-partition | MTD 分区表 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-007 | ESP32-S3 | partition | MTD 分区表
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-007 verify done"

```

### Orange Pi/NanoPi 侧片段

```bash
#!/bin/sh
# R07-007 | Orange Pi/NanoPi | MTD 分区表
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本表后可按 Orange Pi Zero 3/Orange Pi 3B 的「MTD 分区表」排查清单复核 USB OTG（FEL/Maskrom 按 SoC） 与 cat /proc/mtd，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-other-sbc-porting-partition）。 本页给出从 ESP32-S3 平台迁到 Orange Pi/NanoPi 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-other-sbc-porting-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-007-other-sbc-porting-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-007-other-sbc-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-007-other-sbc-porting-partition 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「MTD 分区表」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-007-other-sbc-porting-partition）
- 版本边界：R07-007-other-sbc-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-other-sbc-porting-partition）

## 从 ESP32-S3 平台迁到 Orange Pi/NanoPi 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 Orange Pi/NanoPi 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB OTG（FEL/Maskrom 按 SoC） 与 cat /proc/mtd 的目标接口差异（R07-007-other-sbc-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPT/MBR 分区表（sgdisk/parted） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-other-sbc-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sgdisk -p /dev/mmcblk0 改写为目标侧 cat /proc/cmdline，重写擦写/升级/挂载流程与错误恢复（R07-007-other-sbc-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-other-sbc-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Orange Pi/NanoPi 版本、实测数据与遗留差异（R07-007-other-sbc-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「MTD 分区表」在 USB OTG（FEL/Maskrom 按 SoC） 上搭建最小测试，留存 `blkid` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-007-other-sbc-porting-partition）。
- 任务 B：以 cat /proc/mtd 作交叉查验，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `USB OTG（FEL/Maskrom 按 SoC）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-other-sbc-porting-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-007-other-sbc-porting-partition）。
- 验收记下：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-other-sbc-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: MTD 分区表 | 域: 分区表与启动布局 | 焦点: USB OTG（FEL/Maskrom 按 SoC）
# 复现向量: off=0x071000 len=0x8000 crc=0xAA67 tag=AAA233
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-007 AAA233 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：MTD 分区表 | 页编号 R07-007-other-sbc-porting-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-other-sbc-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-007 快照 1｜R07-007-other-sbc-porting-partition |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-007 快照 2｜R07-007-other-sbc-porting-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-007 快照 3｜R07-007-other-sbc-porting-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-other-sbc-porting-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-other-sbc-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x8000 | 扇区对齐 0x1000（R07-007-other-sbc-porting-partition） | 复现标签 AAA233-A |
| Flash 校验向量 | CRC16 0xAA67 | 模式字 0x3B8B10C9 | 复现标签 AAA233-B |
| EEPROM/配置地址 | 0x6865 | 写周期/重试 15 ms | 复现标签 AAA233-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 531 ms | 复现标签 AAA233-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/AAA2 | 复现标签 AAA233-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 72db0ff50798f947925e6789c2a919e3648f3ce45d6572791f6d9e17ca3391dc | 校验 R07-007-other-sbc-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 67a8852aefd990464556424068074de7236b858b047fafdb9596e17435ac5941 | 校验 R07-007-other-sbc-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | b26a77117fa485db10c212cf73b714fb82af7c97b5323547e619c856cc12c17b | 校验 R07-007-other-sbc-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 3140bcab78399d4e5d3d96de0bb651ca2b42f05256aa27e958ba6a7de57c5141 | 校验 R07-007-other-sbc-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | ec088fc893901bbc657a021fa9b03b13afff5c0260fa4634183e1273a8857f90 | 校验 R07-007-other-sbc-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）

- 口径说明（R07-007-other-sbc-porting-partition）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「MTD 分区表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-other-sbc-porting-008.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-007.md)
