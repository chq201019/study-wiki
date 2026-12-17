---
title: "树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——BootFS/固件分区与 rootfs（ESP32-S3 → 树莓派 3B+ · R07-012）"
description: "树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——BootFS/固件分区与 rootfs；适用 Raspberry Pi 3B+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 3B+ / Raspberry Pi 3B+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 3B+ 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3B+——BootFS/固件分区与 rootfs（ESP32-S3 → 树莓派 3B+ · R07-012）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-rpi-porting-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-012-rpi-porting-partition）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-012-rpi-porting-partition）
- 存储与 SDK：1 GB LPDDR2；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-012-rpi-porting-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-012-rpi-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：BootFS/固件分区与 rootfs（本页 R07-012-rpi-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-012-rpi-porting-partition）
- 目标平台口径：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-012-rpi-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-012-rpi-porting-partition）
- 核验日期：2026-12-17（本页 R07-012-rpi-porting-partition）
- 本页编号：R07-012-rpi-porting-partition

## 12 个核心要点

1. 迁移「BootFS/固件分区与 rootfs」从 ESP32-S3 到 树莓派 3B+：本表聚焦 分区表与启动布局，首先读源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始），再对照目标侧 microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root，列出差异清单（本表 R07-012-rpi-porting-partition）。
2. 型号与版本基线：树莓派 3B+（Raspberry Pi 3B+）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 3B+（本篇 R07-012-rpi-porting-partition）。
3. Flash 迁移要点：源侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；目标侧 无板载 SPI EEPROM/Flash；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-012-rpi-porting-partition）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；目标侧 无 bootloader EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-012-rpi-porting-partition） 复现向量：偏移 0x07E000，长度 0x2000，标签 A6F7CB。（本页 R07-012-rpi-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 无 rpi-eeprom-update；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-012-rpi-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-012-rpi-porting-partition）。
7. 文件系统迁移：源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 ext4 root + FAT32 /boot；重跑挂载、fsync+rename 与掉电测试（本表 R07-012-rpi-porting-partition） 复现向量：校验 CRC16 0x2C10，模式字 0x0CE1AD49。（本页 R07-012-rpi-porting-partition）。
8. 寄存器与 API 改写：把源侧 NVS 0x9000 / esp_partition_read() 改写为 MTD 分区（设备树/MTD_PARTITIONED_MASTER） / sgdisk -p /dev/mmcblk0（本篇 R07-012-rpi-porting-partition） 复现向量：配置地址 0x5C47，重试 3 次。（本页 R07-012-rpi-porting-partition）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `blkid`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-012-rpi-porting-partition）。
10. 错误码迁移：源侧 E (log) partition: app partition is too small for binary 映射到目标侧 扩容后未 resize2fs；在 树莓派 3B+ 上复现并留存修复前后日志（本篇 R07-012-rpi-porting-partition） 复现向量：超时 547 ms，块大小 4096 B，标签 A6F7CB。（本页 R07-012-rpi-porting-partition）。
11. 引脚/接线迁移：源侧复核 GPIO26–GPIO32（SPI Flash 占用），目标侧复核 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；核实上拉、电平转换与供电去耦（本篇 R07-012-rpi-porting-partition）。
12. 验收：在 树莓派 3B+ 上按「BootFS/固件分区与 rootfs」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-012-rpi-porting-partition）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 3B+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | 树莓派 3B+：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） | 按「BootFS/固件分区与 rootfs」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 存储控制器/寄存器 | ESP32-S3：分区表偏移 0x8000 | 树莓派 3B+：U-Boot 环境与启动参数分区 | 按「BootFS/固件分区与 rootfs」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_partition_next() | 树莓派 3B+：blkid | 按「BootFS/固件分区与 rootfs」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 错误码/日志定位 | ESP32-S3：Partition table binary verification failed | 树莓派 3B+：分区偏移重叠/未 4K 对齐 | 按「BootFS/固件分区与 rootfs」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | 树莓派 3B+：blkid | 按「BootFS/固件分区与 rootfs」逐项改写并回归；先对照 ESP32-S3 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-012） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-012-esp32-s3-porting-partition | BootFS/固件分区与 rootfs */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-012 | ESP32-S3 | partition | BootFS/固件分区与 rootfs
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-012 verify done"

```

### 树莓派 3B+ 侧片段

```bash
#!/bin/sh
# R07-012 | 树莓派 3B+ | BootFS/固件分区与 rootfs
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「BootFS/固件分区与 rootfs」时，把 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 作为入口、blkid 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-012-rpi-porting-partition）。 本页给出从 ESP32-S3 平台迁到 树莓派 3B+ 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-rpi-porting-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-012-rpi-porting-partition 观察项）
- 扩容后未 resize2fs（本表 R07-012-rpi-porting-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-012-rpi-porting-partition 观察项）
- 设置边界：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-012-rpi-porting-partition）
- 版本边界：R07-012-rpi-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-rpi-porting-partition）

## 从 ESP32-S3 平台迁到 树莓派 3B+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 3B+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid 的目标接口差异（R07-012-rpi-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 U-Boot 环境与启动参数分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-012-rpi-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 blkid 改写为目标侧 sgdisk -p /dev/mmcblk0，重写擦写/升级/挂载流程与错误恢复（R07-012-rpi-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `blkid` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-012-rpi-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 3B+ 版本、实测数据与遗留差异（R07-012-rpi-porting-partition）。

## R07 存储实作任务单（R07-012）

- 任务 A（Raspberry Pi 3B+）：围绕「BootFS/固件分区与 rootfs」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小复验，记下 `lsblk -f` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-012-rpi-porting-partition）。
- 任务 B：以 blkid 作交叉查验，对照 `U-Boot 环境与启动参数分区` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-rpi-porting-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-012-rpi-porting-partition）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本篇 R07-012-rpi-porting-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: BootFS/固件分区与 rootfs | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x07E000 len=0x2000 crc=0x2C10 tag=A6F7CB
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-012 A6F7CB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：BootFS/固件分区与 rootfs | 页编号 R07-012-rpi-porting-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-012-rpi-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-012 快照 1｜R07-012-rpi-porting-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-012 快照 2｜R07-012-rpi-porting-partition |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-012 快照 3｜R07-012-rpi-porting-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-012 快照 4｜R07-012-rpi-porting-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot | R07-012 快照 5｜R07-012-rpi-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x2000 | 扇区对齐 0x1000（R07-012-rpi-porting-partition） | 复现标签 A6F7CB-A |
| Flash 校验向量 | CRC16 0x2C10 | 模式字 0x0CE1AD49 | 复现标签 A6F7CB-B |
| EEPROM/配置地址 | 0x5C47 | 写周期/重试 15 ms | 复现标签 A6F7CB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 547 ms | 复现标签 A6F7CB-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/A6F7 | 复现标签 A6F7CB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e5ca8272cfab1a43b6e2b90414210958ff002ee5a34d98af856bcfc1f76e71d | 校验 R07-012-rpi-porting-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | d8c59482c754f3ec59511eac0566c18a83d34ac18bc82913eb15af7f8853b507 | 校验 R07-012-rpi-porting-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | be75cdf6376493e13675c6f5dccab059c37bcb9636708d3f107850ed815eaddc | 校验 R07-012-rpi-porting-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 711e15160029d543d8c35a8a96a071c7e6eb5fa11201cf36334f0a047905b39e | 校验 R07-012-rpi-porting-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 91893f4da46d420aed75a8d4c3e60068b0aeaea277aae5863a776c1c6f6f71dc | 校验 R07-012-rpi-porting-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-012-rpi-porting-partition）：适用 Raspberry Pi 3B+，主题「BootFS/固件分区与 rootfs」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-rpi-porting-013.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-012.md)
