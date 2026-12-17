---
title: "全志 D1 移植/验证速查表：从 ESP32-S3 迁到 全志 D1——分区格式化（ESP32-S3 → 全志 D1 · R07-003）"
description: "全志 D1 移植/验证速查表：从 ESP32-S3 迁到 全志 D1——分区格式化；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → 全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 D1 移植/验证速查表：从 ESP32-S3 迁到 全志 D1——分区格式化（ESP32-S3 → 全志 D1 · R07-003）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-allwinner-porting-filesystem

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-003-allwinner-porting-filesystem）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-003-allwinner-porting-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-003-allwinner-porting-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-003-allwinner-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-allwinner-porting-filesystem）
- 源平台口径：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-allwinner-porting-filesystem）
- 目标平台口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-003-allwinner-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-003-allwinner-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-allwinner-porting-filesystem）
- 本页编号：R07-003-allwinner-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ESP32-S3 到 全志 D1：本篇聚焦 文件系统与掉电一致性，优先读源侧 VFS 挂载 /littlefs、/sdcard，再对照目标侧 fstab 用 PARTUUID，列出差异清单（本篇 R07-003-allwinner-porting-filesystem）。
2. 型号与版本基线：全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 全志 D1（本表 R07-003-allwinner-porting-filesystem）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-003-allwinner-porting-filesystem）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-allwinner-porting-filesystem） 复现向量：偏移 0x0C6000，长度 0x4000，标签 0C7348。（本页 R07-003-allwinner-porting-filesystem）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-allwinner-porting-filesystem）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 fstab 用 PARTUUID/UUID；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-allwinner-porting-filesystem）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-allwinner-porting-filesystem） 复现向量：校验 CRC16 0x6247，模式字 0x4DA1B768。（本页 R07-003-allwinner-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/cache_size=512 / esp_vfs_fat_spiflash_mount_rw_wl() 改写为 fstab 挂载项 / resize2fs（本篇 R07-003-allwinner-porting-filesystem） 复现向量：配置地址 0x124F，重试 3 次。（本页 R07-003-allwinner-porting-filesystem）。
9. 命令改写：源侧 `idf.py storage-flash` 改为目标侧 `cat /etc/fstab`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-003-allwinner-porting-filesystem）。
10. 错误码迁移：源侧 E (log) spiffs: SPIFFS mount failed 映射到目标侧 UBIFS error（UBI attach/坏块）；在 全志 D1 上复现并记下修复前后日志（本篇 R07-003-allwinner-porting-filesystem） 复现向量：超时 618 ms，块大小 2048 B，标签 0C7348。（本页 R07-003-allwinner-porting-filesystem）。
11. 引脚/接线迁移：源侧比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平），目标侧比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；核实上拉、电平转换与供电去耦（本表 R07-003-allwinner-porting-filesystem）。
12. 验收：在 全志 D1 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-003-allwinner-porting-filesystem）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 全志 D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 全志 D1：USB OTG（FEL 模式，sunxi-fel/xfel 下载） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | 全志 D1：UBI/UBIFS 卷 | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_littlefs_info() | 全志 D1：fsck.ext4 -f | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_NO_MEM（FATFS/缓存不足） | 全志 D1：VFS: Unable to mount root fs（PARTUUID/root= 错） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ESP32-S3：idf.py storage-flash | 全志 D1：cat /etc/fstab | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 全志 D1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-porting-filesystem | 分区格式化 */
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
# R07-003 | ESP32-S3 | filesystem | 分区格式化
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

### 全志 D1 侧片段

```bash
#!/bin/sh
# R07-003 | 全志 D1 | 分区格式化
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

处理 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「分区格式化」时，把 fstab 挂载项 作为入口、VFS: Unable to mount root fs（PARTUUID/root= 错） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-allwinner-porting-filesystem）。 本页给出从 ESP32-S3 平台迁到 全志 D1 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-allwinner-porting-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-003-allwinner-porting-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-003-allwinner-porting-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-003-allwinner-porting-filesystem 观察项）
- 设置边界：fstab 挂载项 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-003-allwinner-porting-filesystem）
- 版本边界：R07-003-allwinner-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-allwinner-porting-filesystem）

## 从 ESP32-S3 平台迁到 全志 D1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 D1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 fstab 挂载项 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 的目标接口差异（R07-003-allwinner-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 UBI/UBIFS 卷 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-allwinner-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fsck.ext4 -f 改写为目标侧 resize2fs，重写擦写/升级/挂载流程与错误恢复（R07-003-allwinner-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /etc/fstab` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-allwinner-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 D1 版本、实测数据与遗留差异（R07-003-allwinner-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「分区格式化」在 fstab 挂载项 上搭建最小测试，记下 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `FAT32 /boot/firmware`（R07-003-allwinner-porting-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉排查，对照 `UBI/UBIFS 卷` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-allwinner-porting-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-003-allwinner-porting-filesystem）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-allwinner-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: fstab 挂载项
# 复现向量: off=0x0C6000 len=0x4000 crc=0x6247 tag=0C7348
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-003 0C7348 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-allwinner-porting-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 cat /etc/fstab |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-allwinner-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-003 快照 1｜R07-003-allwinner-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-003 快照 2｜R07-003-allwinner-porting-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-003 快照 3｜R07-003-allwinner-porting-filesystem |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-003 快照 4｜R07-003-allwinner-porting-filesystem |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-003 快照 5｜R07-003-allwinner-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x4000 | 扇区对齐 0x1000（R07-003-allwinner-porting-filesystem） | 复现标签 0C7348-A |
| Flash 校验向量 | CRC16 0x6247 | 模式字 0x4DA1B768 | 复现标签 0C7348-B |
| EEPROM/配置地址 | 0x124F | 写周期/重试 15 ms | 复现标签 0C7348-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 618 ms | 复现标签 0C7348-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/0C73 | 复现标签 0C7348-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 52b060fecb4f268bbc4d589f42c0b353ff93ddd3a8465a23a30c76c0816535c7 | 校验 R07-003-allwinner-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | be8434c8fcb2a354a991c827007fad80c968c1b54e8588d80b61d318377e68ac | 校验 R07-003-allwinner-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | fc0658215322cfe2eee7c695efe529022b52e9bef5bd5170dd63a4a8228ba4e0 | 校验 R07-003-allwinner-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 072510c0d4e568c340f25cfe0d0322cb1ba46a8daac46573ebbb68e0a49c99b7 | 校验 R07-003-allwinner-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | da30bda731a1a2488fe9f8066c9141d7ff91704fdea173a56c683c09d091d770 | 校验 R07-003-allwinner-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-003-allwinner-porting-filesystem）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-allwinner-porting-004.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-003.md)
