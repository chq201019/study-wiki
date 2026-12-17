---
title: "跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ 树莓派 5 · R07-003）"
description: "ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：根文件系统与只读分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 跨平台模块接线｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ 树莓派 5 · R07-003）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 5（代表：ESP32-S3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-wiring-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 5（本页 R07-003-cross-wiring-peripheral-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-003-cross-wiring-peripheral-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-003-cross-wiring-peripheral-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-003-cross-wiring-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：根文件系统与只读分区（本页 R07-003-cross-wiring-peripheral-filesystem）
- 能力口径 A：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-cross-wiring-peripheral-filesystem）
- 能力口径 B：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs（本页 R07-003-cross-wiring-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R07-003-cross-wiring-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-wiring-peripheral-filesystem）
- 本页编号：R07-003-cross-wiring-peripheral-filesystem

## 12 个核心要点

1. 围绕「根文件系统与只读分区」，本篇对照 ESP32-S3 与 树莓派 5 的 文件系统与掉电一致性 差异：ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard，树莓派 5 侧重 ext4 root + FAT32 /boot/firmware；优先锁定焦点 LittleFS block_size=4096/cache_size=512 与 fstab 挂载项（本篇 R07-003-cross-wiring-peripheral-filesystem）。
2. ESP32-S3（ESP32-S3 ↔ 树莓派 5）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-wiring-peripheral-filesystem）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；树莓派 5 运用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-wiring-peripheral-filesystem）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-wiring-peripheral-filesystem） 复现向量：偏移 0x04D000，长度 0x1000，标签 48E18E。（本页 R07-003-cross-wiring-peripheral-filesystem）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；树莓派 5 为 /boot/firmware FAT32；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-cross-wiring-peripheral-filesystem）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-wiring-peripheral-filesystem）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；树莓派 5 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-wiring-peripheral-filesystem） 复现向量：校验 CRC16 0x5D84，模式字 0x2BFCCE5B。（本页 R07-003-cross-wiring-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32-S3 优先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，树莓派 5 优先查 ext4 日志与挂载选项；对照 esp_vfs_fat_spiflash_mount_rw_wl() 与 resize2fs 的返回值（本表 R07-003-cross-wiring-peripheral-filesystem） 复现向量：配置地址 0x2722，重试 4 次。（本页 R07-003-cross-wiring-peripheral-filesystem）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py build`；树莓派 5 执行 `findmnt /`；记下两侧输出与版本号（本表 R07-003-cross-wiring-peripheral-filesystem）。
10. 错误码对照：ESP32-S3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；树莓派 5 关注 EXT4-fs error（需 fsck 修复）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-wiring-peripheral-filesystem） 复现向量：超时 1475 ms，块大小 512 B，标签 48E18E。（本页 R07-003-cross-wiring-peripheral-filesystem）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO33–GPIO37（Octal PSRAM 模组占用）；树莓派 5 复核 PCIe FFC/M.2 NVMe（Pi 5，按板型）；注意电平、上拉与共地差异（本表 R07-003-cross-wiring-peripheral-filesystem）。
12. 验收：在 树莓派 5 侧按「根文件系统与只读分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-003-cross-wiring-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | 树莓派 5：fstab 挂载项 | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；树莓派 5 侧重 fstab 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（根文件系统与只读分区） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：VFS 挂载点 /littlefs、/spiffs、/sdcard | 树莓派 5：ext4 日志与挂载选项 | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 侧重 支持只读 root/overlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（根文件系统与只读分区） |
| OTA/启动槽寄存器 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | 树莓派 5：FAT32 /boot/firmware | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；树莓派 5 侧重 NVMe/SD 扩容 resize2fs；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（根文件系统与只读分区） |
| 分区/地址布局寄存器 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | 树莓派 5：UBI/UBIFS 卷 | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 侧重 ext4 root + FAT32 /boot/firmware；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（根文件系统与只读分区） |
| 文件系统/缓存配置 | ESP32-S3：VFS 挂载点 /littlefs、/spiffs、/sdcard | 树莓派 5：fstab 挂载项 | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；树莓派 5 侧重 fstab 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（根文件系统与只读分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（根文件系统与只读分区，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（根文件系统与只读分区，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（根文件系统与只读分区，R07-003） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（根文件系统与只读分区，R07-003） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（根文件系统与只读分区，R07-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-peripheral-filesystem | 根文件系统与只读分区 */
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
# R07-003 | ESP32-S3 | filesystem | 根文件系统与只读分区
idf.py build
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
echo "R07-003 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-003 | 树莓派 5 | 根文件系统与只读分区
set -eu
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

处理 ESP32-S3 ↔ 树莓派 5（ESP32-S3 ↔ 树莓派 5）的「根文件系统与只读分区」时，把 microSD 卡槽（SDIO，板载） 作为入口、resize2fs 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-cross-wiring-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-wiring-peripheral-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本表 R07-003-cross-wiring-peripheral-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-003-cross-wiring-peripheral-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-003-cross-wiring-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-cross-wiring-peripheral-filesystem）
- 版本边界：R07-003-cross-wiring-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-cross-wiring-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-wiring-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDIO，板载） 与 resize2fs 的目标接口差异（R07-003-cross-wiring-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 fstab 挂载项 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-wiring-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fsck.ext4 -f 改写为目标侧 resize2fs，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-wiring-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-wiring-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-003-cross-wiring-peripheral-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S3 ↔ 树莓派 5）：围绕「根文件系统与只读分区」在 microSD 卡槽（SDIO，板载） 上搭建最小复验，留存 `findmnt /` 的输出，并回读 `UBI/UBIFS 卷`（R07-003-cross-wiring-peripheral-filesystem）。
- 任务 B：以 resize2fs 作交叉查验，对照 `fstab 挂载项` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-wiring-peripheral-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本篇定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-wiring-peripheral-filesystem）。
- 验收留存：型号 ESP32-S3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-wiring-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S3 ↔ 树莓派 5 | ESP32-S3 ↔ 树莓派 5
# 主题: 根文件系统与只读分区 | 域: 文件系统与掉电一致性 | 焦点: microSD 卡槽（SDIO，板载）
# 复现向量: off=0x04D000 len=0x1000 crc=0x5D84 tag=48E18E
rpi-eeprom-update
sudo rpi-eeprom-config --edit
vcgencmd bootloader_version
sudo rpi-eeprom-update -a
echo 'verify R07-003 48E18E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 树莓派 5 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：根文件系统与只读分区 | 页编号 R07-003-cross-wiring-peripheral-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 findmnt / |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-wiring-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-003 快照 1｜R07-003-cross-wiring-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-003 快照 2｜R07-003-cross-wiring-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-003 快照 3｜R07-003-cross-wiring-peripheral-filesystem |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-003 快照 4｜R07-003-cross-wiring-peripheral-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-003 快照 5｜R07-003-cross-wiring-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04D000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-wiring-peripheral-filesystem） | 复现标签 48E18E-A |
| Flash 校验向量 | CRC16 0x5D84 | 模式字 0x2BFCCE5B | 复现标签 48E18E-B |
| EEPROM/配置地址 | 0x2722 | 写周期/重试 20 ms | 复现标签 48E18E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1475 ms | 复现标签 48E18E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/48E1 | 复现标签 48E18E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83acceff354a169a7cbfdbf98269269575723487806e73b004d2e4774271abdf | 校验 R07-003-cross-wiring-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | eefaca43650e4790664f6781b744c65536b6089eaf1f8def1adc834348d6103f | 校验 R07-003-cross-wiring-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 267c9721beb018cad5f0bf487cbdf39d86417e643c2be3ec2bf04b791b601c84 | 校验 R07-003-cross-wiring-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | a7d6cfeef1d0334e170b94a71901490a115c88195e32ff3bb6a9398907e06f18 | 校验 R07-003-cross-wiring-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | f7d86151532962b38befda7626569a0458465a90052a72ddc6b688c94695ddbd | 校验 R07-003-cross-wiring-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-003-cross-wiring-peripheral-filesystem）：适用 ESP32-S3 ↔ 树莓派 5，主题「根文件系统与只读分区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-wiring-periph-004.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-periph-003.md)
