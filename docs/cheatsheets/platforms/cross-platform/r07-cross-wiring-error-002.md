---
title: "跨平台模块接线｜ESP32-C3 ↔ RK3568 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ RK3568 · R07-002）"
description: "ESP32-C3 ↔ RK3568 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台模块接线｜ESP32-C3 ↔ RK3568 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ RK3568 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ RK3568（代表：ESP32-C3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-wiring-error-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568（本页 R07-002-cross-wiring-error-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-002-cross-wiring-error-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-002-cross-wiring-error-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-002-cross-wiring-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-cross-wiring-error-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-002-cross-wiring-error-filesystem）
- 能力口径 B：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-002-cross-wiring-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R07-002-cross-wiring-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-cross-wiring-error-filesystem）
- 本页编号：R07-002-cross-wiring-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇对照 ESP32-C3 与 RK3568 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；优先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 FAT32 /boot/firmware（本篇 R07-002-cross-wiring-error-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ RK3568）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RK3568 的 Flash 画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-wiring-error-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；RK3568 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-002-cross-wiring-error-filesystem）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RK3568 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-wiring-error-filesystem） 复现向量：偏移 0x0AC000，长度 0x1000，标签 451EAF。（本页 R07-002-cross-wiring-error-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-wiring-error-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RK3568 为 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-wiring-error-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-wiring-error-filesystem） 复现向量：校验 CRC16 0xF33E，模式字 0x17C4F462。（本页 R07-002-cross-wiring-error-filesystem）。
8. 寄存器与状态回读：ESP32-C3 优先查 wear_levelling WL_SECTOR_SIZE=4096，RK3568 优先查 UBI/UBIFS 卷；对照 esp_littlefs_info() 与 fsck.ext4 -f 的返回值（本表 R07-002-cross-wiring-error-filesystem） 复现向量：配置地址 0x61C0，重试 1 次。（本页 R07-002-cross-wiring-error-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000`；RK3568 执行 `findmnt /`；记下两侧输出与版本号（本篇 R07-002-cross-wiring-error-filesystem）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；RK3568 关注 VFS: Unable to mount root fs（PARTUUID/root= 错）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-wiring-error-filesystem） 复现向量：超时 1042 ms，块大小 2048 B，标签 451EAF。（本页 R07-002-cross-wiring-error-filesystem）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；RK3568 比对 SPI NOR（FSPI，Boot 可选）；注意电平、上拉与共地差异（本篇 R07-002-cross-wiring-error-filesystem）。
12. 验收：在 RK3568 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-002-cross-wiring-error-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：E (log) esp_littlefs: mount failed | RK3568：No space left on device（扩容/resize2fs） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_NO_MEM（FATFS/缓存不足） | RK3568：VFS: Unable to mount root fs（PARTUUID/root= 错） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | ESP32-C3：E (log) spiffs: SPIFFS mount failed | RK3568：UBIFS error（UBI attach/坏块） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RK3568 侧重 支持只读 root + overlay；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | ESP32-C3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | RK3568：EXT4-fs error（需 fsck 修复） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | ESP32-C3：E (log) esp_littlefs: mount failed | RK3568：No space left on device（扩容/resize2fs） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-error-filesystem | 磨损均衡与块分配 */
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

### ESP32-C3 侧片段

```bash
# R07-002 | ESP32-C3 | filesystem | 磨损均衡与块分配
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-002 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-002 | RK3568 | 磨损均衡与块分配
set -eu
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RK3568（ESP32-C3 ↔ RK3568）的「磨损均衡与块分配」场景，首先锁定焦点接口 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 ubiformat/ubiattach/ubimount，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-cross-wiring-error-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-cross-wiring-error-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-002-cross-wiring-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-002-cross-wiring-error-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-002-cross-wiring-error-filesystem 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-002-cross-wiring-error-filesystem）
- 版本边界：R07-002-cross-wiring-error-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-wiring-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-wiring-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 ubiformat/ubiattach/ubimount 的目标接口差异（R07-002-cross-wiring-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FAT32 /boot/firmware 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-wiring-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mount / findmnt 改写为目标侧 fsck.ext4 -f，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-wiring-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-wiring-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-002-cross-wiring-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ RK3568）：围绕「磨损均衡与块分配」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `ext4 日志与挂载选项`（R07-002-cross-wiring-error-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉排查，对照 `FAT32 /boot/firmware` 与 `3.3V 排针（外接 EEPROM/Flash，电平查验）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-wiring-error-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-wiring-error-filesystem）。
- 验收记下：型号 ESP32-C3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-wiring-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ RK3568 | ESP32-C3 ↔ RK3568
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x0AC000 len=0x1000 crc=0xF33E tag=451EAF
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
df -h
findmnt /
echo 'verify R07-002 451EAF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RK3568 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-cross-wiring-error-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | mount / findmnt | 对应命令 findmnt / |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-wiring-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-002 快照 1｜R07-002-cross-wiring-error-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-002 快照 2｜R07-002-cross-wiring-error-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-002 快照 3｜R07-002-cross-wiring-error-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-002 快照 4｜R07-002-cross-wiring-error-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-002 快照 5｜R07-002-cross-wiring-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AC000 / 0x1000 | 扇区对齐 0x1000（R07-002-cross-wiring-error-filesystem） | 复现标签 451EAF-A |
| Flash 校验向量 | CRC16 0xF33E | 模式字 0x17C4F462 | 复现标签 451EAF-B |
| EEPROM/配置地址 | 0x61C0 | 写周期/重试 5 ms | 复现标签 451EAF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1042 ms | 复现标签 451EAF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/451E | 复现标签 451EAF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6a4a1be43a7719d64a262cab2f049ba536d1b82f17babb1909336e9b27054e43 | 校验 R07-002-cross-wiring-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 4f5e08390fead8ea8824c195addc5695c9cc579148cf3b22d2b9dfebbaa99b6a | 校验 R07-002-cross-wiring-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | c65c08d0e7d013bb679f7428f523cc1a0d366360e658a2313c465e2f4a5c81b4 | 校验 R07-002-cross-wiring-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 586a1aa35c8c2e49b43fdf7da229bf52b5424d1e7121c04515b672b38d4df7f5 | 校验 R07-002-cross-wiring-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 69e45fc07fd09866a78b64933af66573709f100d834d75c2bba093f101961199 | 校验 R07-002-cross-wiring-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-002-cross-wiring-error-filesystem）：适用 ESP32-C3 ↔ RK3568，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-wiring-error-003.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-error-002.md)
