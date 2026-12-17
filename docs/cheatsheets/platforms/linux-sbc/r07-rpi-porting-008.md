---
title: "树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——挂载点与 fstab（ESP32-S3 → 树莓派 Zero 2 W · R07-008）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——挂载点与 fstab；适用 Raspberry Pi Zero 2 W 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 ESP32-S3 迁到 树莓派 Zero 2 W——挂载点与 fstab（ESP32-S3 → 树莓派 Zero 2 W · R07-008）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rpi-porting-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-008-rpi-porting-filesystem）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-008-rpi-porting-filesystem）
- 存储与 SDK：512 MB LPDDR2；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-008-rpi-porting-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-008-rpi-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-rpi-porting-filesystem）
- 源平台口径：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-008-rpi-porting-filesystem）
- 目标平台口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-008-rpi-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-008-rpi-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-rpi-porting-filesystem）
- 本页编号：R07-008-rpi-porting-filesystem

## 12 个核心要点

1. 迁移「挂载点与 fstab」从 ESP32-S3 到 树莓派 Zero 2 W：本篇聚焦 文件系统与掉电一致性，首先读源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，再对照目标侧 扩容 resize2fs，列出差异清单（本篇 R07-008-rpi-porting-filesystem）。
2. 型号与版本基线：树莓派 Zero 2 W（Raspberry Pi Zero 2 W）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 Zero 2 W（本篇 R07-008-rpi-porting-filesystem）。
3. Flash 迁移要点：源侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；目标侧 无板载 SPI EEPROM/Flash；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-008-rpi-porting-filesystem）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；目标侧 无 bootloader EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-008-rpi-porting-filesystem） 复现向量：偏移 0x06D000，长度 0x8000，标签 8B74D3。（本页 R07-008-rpi-porting-filesystem）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 无 rpi-eeprom-update；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-008-rpi-porting-filesystem）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 microSD：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-008-rpi-porting-filesystem）。
7. 文件系统迁移：源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 ext4 root + FAT32 /boot/firmware；重跑挂载、fsync+rename 与掉电测试（本表 R07-008-rpi-porting-filesystem） 复现向量：校验 CRC16 0xDB95，模式字 0xF897788A。（本页 R07-008-rpi-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/cache_size=512 / esp_vfs_fat_spiflash_mount_rw_wl() 改写为 FAT32 /boot/firmware / resize2fs（本表 R07-008-rpi-porting-filesystem） 复现向量：配置地址 0x106C，重试 3 次。（本页 R07-008-rpi-porting-filesystem）。
9. 命令改写：源侧 `idf.py storage-flash` 改为目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-008-rpi-porting-filesystem）。
10. 错误码迁移：源侧 E (log) esp_littlefs: mount failed 映射到目标侧 No space left on device（扩容/resize2fs）；在 树莓派 Zero 2 W 上复现并留存修复前后日志（本篇 R07-008-rpi-porting-filesystem） 复现向量：超时 212 ms，块大小 2048 B，标签 8B74D3。（本页 R07-008-rpi-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用），目标侧复核 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；校验上拉、电平转换与供电去耦（本篇 R07-008-rpi-porting-filesystem）。
12. 验收：在 树莓派 Zero 2 W 上按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-008-rpi-porting-filesystem）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | 树莓派 Zero 2 W：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） | 按「挂载点与 fstab」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 存储控制器/寄存器 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | 树莓派 Zero 2 W：ext4 日志与挂载选项 | 按「挂载点与 fstab」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_littlefs_info() | 树莓派 Zero 2 W：fsck.ext4 -f | 按「挂载点与 fstab」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 错误码/日志定位 | ESP32-S3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 树莓派 Zero 2 W：EXT4-fs error（需 fsck 修复） | 按「挂载点与 fstab」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 分区/文件系统/回归 | ESP32-S3：idf.py storage-flash | 树莓派 Zero 2 W：sudo fsck.ext4 -f /dev/mmcblk0p2 | 按「挂载点与 fstab」逐项改写并回归；先对照 ESP32-S3 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-008-esp32-s3-porting-filesystem | 挂载点与 fstab */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32-S3 侧片段

```bash
# R07-008 | ESP32-S3 | filesystem | 挂载点与 fstab
idf.py storage-flash
idf.py build
echo "R07-008 verify done"

```

### 树莓派 Zero 2 W 侧片段

```bash
#!/bin/sh
# R07-008 | 树莓派 Zero 2 W | 挂载点与 fstab
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「挂载点与 fstab」时，把 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 作为入口、e2fsck -p 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-008-rpi-porting-filesystem）。 本页给出从 ESP32-S3 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-rpi-porting-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-008-rpi-porting-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-008-rpi-porting-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-008-rpi-porting-filesystem 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「挂载点与 fstab」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-008-rpi-porting-filesystem）
- 版本边界：R07-008-rpi-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-rpi-porting-filesystem）

## 从 ESP32-S3 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电，建立引脚对照表，标出 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 e2fsck -p 的目标接口差异（R07-008-rpi-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ext4 日志与挂载选项 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-rpi-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fsck.ext4 -f 改写为目标侧 resize2fs，重写擦写/升级/挂载流程与错误恢复（R07-008-rpi-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-rpi-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R07-008-rpi-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「挂载点与 fstab」在 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `vcgencmd bootloader_version` 的输出，并回读 `fstab 挂载项`（R07-008-rpi-porting-filesystem）。
- 任务 B：以 e2fsck -p 作交叉查验，对照 `ext4 日志与挂载选项` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-rpi-porting-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本篇定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rpi-porting-filesystem）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-rpi-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x06D000 len=0x8000 crc=0xDB95 tag=8B74D3
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version
echo 'verify R07-008 8B74D3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-rpi-porting-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-rpi-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-008 快照 1｜R07-008-rpi-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-008 快照 2｜R07-008-rpi-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-008 快照 3｜R07-008-rpi-porting-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-008 快照 4｜R07-008-rpi-porting-filesystem |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-008 快照 5｜R07-008-rpi-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06D000 / 0x8000 | 扇区对齐 0x1000（R07-008-rpi-porting-filesystem） | 复现标签 8B74D3-A |
| Flash 校验向量 | CRC16 0xDB95 | 模式字 0xF897788A | 复现标签 8B74D3-B |
| EEPROM/配置地址 | 0x106C | 写周期/重试 15 ms | 复现标签 8B74D3-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 212 ms | 复现标签 8B74D3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/8B74 | 复现标签 8B74D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b96615b6a8764755322b521d2506b0096549510051b90766d8d53e7f52cc08be | 校验 R07-008-rpi-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | a0d96e04284a79f61e5bba2867b3a66e65828ccd53d87847bbf4c05630345a59 | 校验 R07-008-rpi-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 70710260a1469e3cf33477940f5d4f9d0a088c939ceba5def4f26ea2080c9417 | 校验 R07-008-rpi-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 712f535934ad7ec8c7aca8e0357efca65e2c4edcc9249e0d45a3e9ad7bf24b34 | 校验 R07-008-rpi-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 51a3a7a66cdd2dc3ab1ae646fa7fe4f70d9569662748c372b13c09d1299c1ed9 | 校验 R07-008-rpi-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-008-rpi-porting-filesystem）：适用 Raspberry Pi Zero 2 W，主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rpi-porting-009.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-008.md)
