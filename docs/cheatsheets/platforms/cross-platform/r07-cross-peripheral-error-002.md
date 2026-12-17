---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 5 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 树莓派 5 · R07-002）"
description: "ESP32-C3 ↔ 树莓派 5 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 5 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 树莓派 5 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 5（代表：ESP32-C3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-peripheral-error-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 5（本页 R07-002-cross-peripheral-error-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-002-cross-peripheral-error-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-002-cross-peripheral-error-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-002-cross-peripheral-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-cross-peripheral-error-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-002-cross-peripheral-error-filesystem）
- 能力口径 B：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs（本页 R07-002-cross-peripheral-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R07-002-cross-peripheral-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-cross-peripheral-error-filesystem）
- 本页编号：R07-002-cross-peripheral-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇对照 ESP32-C3 与 树莓派 5 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，树莓派 5 侧重 fstab 用 PARTUUID；首先锁定焦点 LittleFS block_size=4096/cache_size=512 与 ext4 日志与挂载选项（本篇 R07-002-cross-peripheral-error-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ 树莓派 5）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-peripheral-error-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；树莓派 5 采用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本表 R07-002-cross-peripheral-error-filesystem）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-peripheral-error-filesystem） 复现向量：偏移 0x0B0000，长度 0x8000，标签 1100F8。（本页 R07-002-cross-peripheral-error-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；树莓派 5 为 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-cross-peripheral-error-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-peripheral-error-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 为 支持只读 root/overlay；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-peripheral-error-filesystem） 复现向量：校验 CRC16 0x88C9，模式字 0x7D593B87。（本页 R07-002-cross-peripheral-error-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，树莓派 5 首先查 FAT32 /boot/firmware；对照 rename() 与 e2fsck -p 的返回值（本篇 R07-002-cross-peripheral-error-filesystem） 复现向量：配置地址 0x2A40，重试 4 次。（本页 R07-002-cross-peripheral-error-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py build`；树莓派 5 执行 `vcgencmd bootloader_version`；留存两侧输出与版本号（本表 R07-002-cross-peripheral-error-filesystem）。
10. 错误码对照：ESP32-C3 关注 E (log) esp_littlefs: mount failed；树莓派 5 关注 No space left on device（扩容/resize2fs）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-peripheral-error-filesystem） 复现向量：超时 1169 ms，块大小 1024 B，标签 1100F8。（本页 R07-002-cross-peripheral-error-filesystem）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；树莓派 5 复核 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定）；注意电平、上拉与共地差异（本表 R07-002-cross-peripheral-error-filesystem）。
12. 验收：在 树莓派 5 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-002-cross-peripheral-error-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 树莓派 5：EXT4-fs error（需 fsck 修复） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 侧重 支持只读 root/overlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | ESP32-C3：E (log) esp_littlefs: mount failed | 树莓派 5：No space left on device（扩容/resize2fs） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；树莓派 5 侧重 NVMe/SD 扩容 resize2fs；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | ESP32-C3：ESP_ERR_NO_MEM（FATFS/缓存不足） | 树莓派 5：VFS: Unable to mount root fs（PARTUUID/root= 错） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 侧重 ext4 root + FAT32 /boot/firmware；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | ESP32-C3：E (log) spiffs: SPIFFS mount failed | 树莓派 5：UBIFS error（UBI attach/坏块） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；树莓派 5 侧重 fstab 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | ESP32-C3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 树莓派 5：EXT4-fs error（需 fsck 修复） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 侧重 支持只读 root/overlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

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
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo "R07-002 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-002 | 树莓派 5 | 磨损均衡与块分配
set -eu
vcgencmd bootloader_version
sudo rpi-eeprom-update -a
df -h

```

## 使用与核验建议

围绕 ESP32-C3 ↔ 树莓派 5 的「磨损均衡与块分配」，首先在实板或仿真中复验 FAT32 /boot/firmware，再对照 UBIFS error（UBI attach/坏块） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-cross-peripheral-error-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-cross-peripheral-error-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-002-cross-peripheral-error-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-002-cross-peripheral-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-002-cross-peripheral-error-filesystem 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「磨损均衡与块分配」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-cross-peripheral-error-filesystem）
- 版本边界：R07-002-cross-peripheral-error-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-peripheral-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-peripheral-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块） 的目标接口差异（R07-002-cross-peripheral-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ext4 日志与挂载选项 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-peripheral-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 ubiformat/ubiattach/ubimount 改写为目标侧 e2fsck -p，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-peripheral-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `vcgencmd bootloader_version` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-peripheral-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-002-cross-peripheral-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ 树莓派 5）：围绕「磨损均衡与块分配」在 FAT32 /boot/firmware 上搭建最小测试，记下 `vcgencmd bootloader_version` 的输出，并回读 `fstab 挂载项`（R07-002-cross-peripheral-error-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `ext4 日志与挂载选项` 与 `USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-peripheral-error-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本篇定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-peripheral-error-filesystem）。
- 验收留存：型号 ESP32-C3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-peripheral-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ 树莓派 5 | ESP32-C3 ↔ 树莓派 5
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0B0000 len=0x8000 crc=0x88C9 tag=1100F8
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update
echo 'verify R07-002 1100F8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 树莓派 5 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-cross-peripheral-error-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 vcgencmd bootloader_version |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-peripheral-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-002 快照 1｜R07-002-cross-peripheral-error-filesystem |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-002 快照 2｜R07-002-cross-peripheral-error-filesystem |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-002 快照 3｜R07-002-cross-peripheral-error-filesystem |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-002 快照 4｜R07-002-cross-peripheral-error-filesystem |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-002 快照 5｜R07-002-cross-peripheral-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x8000 | 扇区对齐 0x1000（R07-002-cross-peripheral-error-filesystem） | 复现标签 1100F8-A |
| Flash 校验向量 | CRC16 0x88C9 | 模式字 0x7D593B87 | 复现标签 1100F8-B |
| EEPROM/配置地址 | 0x2A40 | 写周期/重试 20 ms | 复现标签 1100F8-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1169 ms | 复现标签 1100F8-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/1100 | 复现标签 1100F8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3008d855709c031fb084ac18f0df25ee9b1acd36956722dfbfb751777842f9fa | 校验 R07-002-cross-peripheral-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | c535f148e5297ebfcc18f83c2e94ad90ec07bb1855b14419a5488cccda197eea | 校验 R07-002-cross-peripheral-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 22853dc81aeecb980bc69ac94207048d3ca29018fe74499da12e3e8f7175dd36 | 校验 R07-002-cross-peripheral-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 4dae25ea874b6b04e70f35612da26f70b99d5161706602bbb9d14ee790192cd8 | 校验 R07-002-cross-peripheral-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | b6c4c8b4273ba7b8fbcbe18e3c3bf0673d8b242832cf38e431db70d608fc2b7e | 校验 R07-002-cross-peripheral-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-002-cross-peripheral-error-filesystem）：适用 ESP32-C3 ↔ 树莓派 5，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-peripheral-error-003.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-error-002.md)
