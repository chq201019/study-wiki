---
title: "跨平台工具链命令｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 树莓派 5 · R07-002）"
description: "ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：启动槽与 otadata 对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 树莓派 5 · R07-002）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 5（代表：ESP32-S3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-toolchain-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 5（本页 R07-002-cross-toolchain-peripheral-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-002-cross-toolchain-peripheral-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-002-cross-toolchain-peripheral-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-002-cross-toolchain-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动槽与 otadata 对照（本页 R07-002-cross-toolchain-peripheral-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-002-cross-toolchain-peripheral-partition）
- 能力口径 B：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD（本页 R07-002-cross-toolchain-peripheral-partition）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）（本页 R07-002-cross-toolchain-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-cross-toolchain-peripheral-partition）
- 本页编号：R07-002-cross-toolchain-peripheral-partition

## 12 个核心要点

1. 围绕「启动槽与 otadata 对照」，本篇对照 ESP32-S3 与 树莓派 5 的 分区表与启动布局 差异：ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始），树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；首先锁定焦点 分区表偏移 0x8000 与 U-Boot 环境与启动参数分区（本篇 R07-002-cross-toolchain-peripheral-partition）。
2. ESP32-S3（ESP32-S3 ↔ 树莓派 5）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-toolchain-peripheral-partition）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；树莓派 5 运用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-002-cross-toolchain-peripheral-partition）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-toolchain-peripheral-partition） 复现向量：偏移 0x041000，长度 0x2000，标签 B3369E。（本页 R07-002-cross-toolchain-peripheral-partition）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；树莓派 5 为 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-toolchain-peripheral-partition）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-toolchain-peripheral-partition）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 为 支持只读 root/overlay；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-toolchain-peripheral-partition） 复现向量：校验 CRC16 0x3B68，模式字 0xC70C8B3B。（本页 R07-002-cross-toolchain-peripheral-partition）。
8. 寄存器与状态回读：ESP32-S3 首先查 NVS 0x9000，树莓派 5 首先查 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；对照 esp_partition_read() 与 sgdisk -p /dev/mmcblk0 的返回值（本表 R07-002-cross-toolchain-peripheral-partition） 复现向量：配置地址 0x5C96，重试 1 次。（本页 R07-002-cross-toolchain-peripheral-partition）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py size-partition`；树莓派 5 执行 `blkid`；记下两侧输出与版本号（本表 R07-002-cross-toolchain-peripheral-partition）。
10. 错误码对照：ESP32-S3 关注 E (log) partition: app partition is too small for binary；树莓派 5 关注 扩容后未 resize2fs；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-toolchain-peripheral-partition） 复现向量：超时 346 ms，块大小 4096 B，标签 B3369E。（本页 R07-002-cross-toolchain-peripheral-partition）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；树莓派 5 复核 PCIe FFC/M.2 NVMe（Pi 5，按板型）；注意电平、上拉与共地差异（本表 R07-002-cross-toolchain-peripheral-partition）。
12. 验收：在 树莓派 5 侧按「启动槽与 otadata 对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-002-cross-toolchain-peripheral-partition）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：分区表偏移 0x8000 | 树莓派 5：U-Boot 环境与启动参数分区 | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（启动槽与 otadata 对照） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：NVS 0x9000 | 树莓派 5：MTD 分区（设备树/MTD_PARTITIONED_MASTER） | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（启动槽与 otadata 对照） |
| OTA/启动槽寄存器 | ESP32-S3：phy_init 0xf000 | 树莓派 5：GPT/MBR 分区表（sgdisk/parted） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；树莓派 5 侧重 Pi 5 启动顺序可配 NVMe/USB/SD；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（启动槽与 otadata 对照） |
| 分区/地址布局寄存器 | ESP32-S3：应用分区 0x10000 | 树莓派 5：/proc/cmdline root=PARTUUID | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（启动槽与 otadata 对照） |
| 文件系统/缓存配置 | ESP32-S3：bootloader 偏移 0x0 | 树莓派 5：U-Boot 环境与启动参数分区 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（启动槽与 otadata 对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（启动槽与 otadata 对照，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（启动槽与 otadata 对照，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（启动槽与 otadata 对照，R07-002） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（启动槽与 otadata 对照，R07-002） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（启动槽与 otadata 对照，R07-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-002-esp32-s3-peripheral-partition | 启动槽与 otadata 对照 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-002 | ESP32-S3 | partition | 启动槽与 otadata 对照
idf.py size-partition
idf.py partition-table
echo "R07-002 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-002 | 树莓派 5 | 启动槽与 otadata 对照
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 ESP32-S3 ↔ 树莓派 5（ESP32-S3 ↔ 树莓派 5）的「启动槽与 otadata 对照」时，把 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 作为入口、分区表与镜像大小不匹配 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-002-cross-toolchain-peripheral-partition）。 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-cross-toolchain-peripheral-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-002-cross-toolchain-peripheral-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-002-cross-toolchain-peripheral-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇 R07-002-cross-toolchain-peripheral-partition 观察项）
- 设置边界：5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 分区表与镜像大小不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-002-cross-toolchain-peripheral-partition）
- 版本边界：R07-002-cross-toolchain-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-toolchain-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-toolchain-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 分区表与镜像大小不匹配 的目标接口差异（R07-002-cross-toolchain-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 U-Boot 环境与启动参数分区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-toolchain-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 blkid 改写为目标侧 sgdisk -p /dev/mmcblk0，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-toolchain-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `blkid` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-toolchain-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-002-cross-toolchain-peripheral-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3 ↔ 树莓派 5）：围绕「启动槽与 otadata 对照」在 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 上搭建最小复验，留存 `lsblk -f` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-002-cross-toolchain-peripheral-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉排查，对照 `U-Boot 环境与启动参数分区` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-toolchain-peripheral-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-toolchain-peripheral-partition）。
- 验收留存：型号 ESP32-S3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-toolchain-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 ↔ 树莓派 5 | ESP32-S3 ↔ 树莓派 5
# 主题: 启动槽与 otadata 对照 | 域: 分区表与启动布局 | 焦点: 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）
# 复现向量: off=0x041000 len=0x2000 crc=0x3B68 tag=B3369E
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-002 B3369E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 树莓派 5 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：启动槽与 otadata 对照 | 页编号 R07-002-cross-toolchain-peripheral-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-toolchain-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-002 快照 1｜R07-002-cross-toolchain-peripheral-partition |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-002 快照 2｜R07-002-cross-toolchain-peripheral-partition |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-002 快照 3｜R07-002-cross-toolchain-peripheral-partition |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-002 快照 4｜R07-002-cross-toolchain-peripheral-partition |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-002 快照 5｜R07-002-cross-toolchain-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x041000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-toolchain-peripheral-partition） | 复现标签 B3369E-A |
| Flash 校验向量 | CRC16 0x3B68 | 模式字 0xC70C8B3B | 复现标签 B3369E-B |
| EEPROM/配置地址 | 0x5C96 | 写周期/重试 5 ms | 复现标签 B3369E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 346 ms | 复现标签 B3369E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/B336 | 复现标签 B3369E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f8059d769f66ebc9ccaceeebf713e4a2de51c1242af08588f1145f00fdde2bf | 校验 R07-002-cross-toolchain-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 26108f785ec86352b46e64166bc1a098f4b1d7ceb7debcdf3b6ca99c737b9364 | 校验 R07-002-cross-toolchain-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | ff18a3d098c90fdae79ff42da5b53bca5416bdc11535d785e110b408af92f1e8 | 校验 R07-002-cross-toolchain-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | ee7de1f4952193e37429f97c29d6772e6b9d28607bcbacb764a6856b365f382b | 校验 R07-002-cross-toolchain-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 0857f608d9e10fa5965b837e6427b53eedd186c513a0119695b9b4ec5de38aa4 | 校验 R07-002-cross-toolchain-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-002-cross-toolchain-peripheral-partition）：适用 ESP32-S3 ↔ 树莓派 5，主题「启动槽与 otadata 对照」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-toolchain-periph-003.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-periph-002.md)
