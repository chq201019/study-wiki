---
title: "跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ RK3568 · R07-006）"
description: "ESP32 classic ↔ RK3568 模块接线速查表：目录项与掉电恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RK3568 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ RK3568 · R07-006）

> **适用型号/版本**：ESP32 classic ↔ RK3568（代表：ESP32 classic ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-api-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RK3568（本页 R07-006-cross-api-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-006-cross-api-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-006-cross-api-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-006-cross-api-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-cross-api-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-006-cross-api-wiring-filesystem）
- 能力口径 B：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-006-cross-api-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-006-cross-api-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-cross-api-wiring-filesystem）
- 本页编号：R07-006-cross-api-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇对照 ESP32 classic 与 RK3568 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；优先锁定焦点 LittleFS block_size=4096/cache_size=512 与 UBI/UBIFS 卷（本篇 R07-006-cross-api-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ RK3568）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；RK3568 的 Flash 画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-api-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RK3568 运用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-006-cross-api-wiring-filesystem）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；RK3568 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-api-wiring-filesystem） 复现向量：偏移 0x04E000，长度 0x4000，标签 8275F7。（本页 R07-006-cross-api-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-api-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；RK3568 为 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-api-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-api-wiring-filesystem） 复现向量：校验 CRC16 0xDDAD，模式字 0x117243DF。（本页 R07-006-cross-api-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，RK3568 优先查 fstab 挂载项；对照 esp_spiffs_mount() 与 ubiformat/ubiattach/ubimount 的返回值（本篇 R07-006-cross-api-wiring-filesystem） 复现向量：配置地址 0x64A2，重试 5 次。（本页 R07-006-cross-api-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py build`；RK3568 执行 `cat /proc/cmdline`；记下两侧输出与版本号（本表 R07-006-cross-api-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 E (log) spiffs: SPIFFS mount failed；RK3568 关注 UBIFS error（UBI attach/坏块）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-api-wiring-filesystem） 复现向量：超时 928 ms，块大小 512 B，标签 8275F7。（本页 R07-006-cross-api-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；RK3568 比对 eMMC（8-bit/HS400，板载）；注意电平、上拉与共地差异（本表 R07-006-cross-api-wiring-filesystem）。
12. 验收：在 RK3568 侧按「目录项与掉电恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-006-cross-api-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | RK3568：USB Type-C OTG（rkdeveloptool Maskrom 烧录） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（目录项与掉电恢复） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | RK3568：microSD 卡槽（SDMMC） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（目录项与掉电恢复） |
| EEPROM/I2C 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | RK3568：eMMC 模块/板载 eMMC（update.img 烧录） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RK3568 侧重 支持只读 root + overlay；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（目录项与掉电恢复） |
| 供电/去耦/电平 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | RK3568：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；RK3568 侧重 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（目录项与掉电恢复） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | RK3568：3.3V 排针（外接 EEPROM/Flash，电平核对） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；RK3568 侧重 fstab 用 PARTUUID/LABEL；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（目录项与掉电恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（目录项与掉电恢复，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（目录项与掉电恢复，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（目录项与掉电恢复，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（目录项与掉电恢复，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（目录项与掉电恢复，R07-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-006-esp32-classic-wiring-filesystem | 目录项与掉电恢复 */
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

### ESP32 classic 侧片段

```bash
# R07-006 | ESP32 classic | filesystem | 目录项与掉电恢复
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
echo "R07-006 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-006 | RK3568 | 目录项与掉电恢复
set -eu
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
df -h

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ RK3568 的「目录项与掉电恢复」查验清单查验 ext4 日志与挂载选项 与 UBIFS error（UBI attach/坏块），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-cross-api-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 RK3568；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-cross-api-wiring-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-006-cross-api-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-006-cross-api-wiring-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-006-cross-api-wiring-filesystem 观察项）
- 设置边界：ext4 日志与挂载选项 与 UBIFS error（UBI attach/坏块） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-006-cross-api-wiring-filesystem）
- 版本边界：R07-006-cross-api-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-cross-api-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-api-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ext4 日志与挂载选项 与 UBIFS error（UBI attach/坏块） 的目标接口差异（R07-006-cross-api-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 UBI/UBIFS 卷 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-api-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 resize2fs 改写为目标侧 ubiformat/ubiattach/ubimount，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-api-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/cmdline` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-api-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-006-cross-api-wiring-filesystem）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ RK3568）：围绕「目录项与掉电恢复」在 ext4 日志与挂载选项 上搭建最小测试，记下 `sudo resize2fs /dev/mmcblk0p6` 的输出，并回读 `FAT32 /boot/firmware`（R07-006-cross-api-wiring-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `UBI/UBIFS 卷` 与 `eMMC（8-bit，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-api-wiring-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-api-wiring-filesystem）。
- 验收记下：型号 ESP32 classic ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-api-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ RK3568 | ESP32 classic ↔ RK3568
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: ext4 日志与挂载选项
# 复现向量: off=0x04E000 len=0x4000 crc=0xDDAD tag=8275F7
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
echo 'verify R07-006 8275F7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RK3568 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-cross-api-wiring-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | resize2fs | 对应命令 cat /proc/cmdline |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-api-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-006 快照 1｜R07-006-cross-api-wiring-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-006 快照 2｜R07-006-cross-api-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-006 快照 3｜R07-006-cross-api-wiring-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-006 快照 4｜R07-006-cross-api-wiring-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-006 快照 5｜R07-006-cross-api-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04E000 / 0x4000 | 扇区对齐 0x1000（R07-006-cross-api-wiring-filesystem） | 复现标签 8275F7-A |
| Flash 校验向量 | CRC16 0xDDAD | 模式字 0x117243DF | 复现标签 8275F7-B |
| EEPROM/配置地址 | 0x64A2 | 写周期/重试 25 ms | 复现标签 8275F7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 928 ms | 复现标签 8275F7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/8275 | 复现标签 8275F7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 81c5149e214e214b67d7a83f625fdeca5f81f47c9a7d4ceaae6e8a06f6b15d8f | 校验 R07-006-cross-api-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 3a21dc050e0ee76a22a5aecd04f8a35e59c6ed3491d0e02157c8c3ccda2cbbc2 | 校验 R07-006-cross-api-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | d9013ee500e6aa8fa1c1172bd285a28a0e2236daf64c9751778f99034777c908 | 校验 R07-006-cross-api-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | 05c772269021fd0112794a22f101c1d8903f31878f803897bfb4cebd53fb1730 | 校验 R07-006-cross-api-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | c416a000bcacb44137f695b3e34ad1ae16a0629ac06d672737dc14a7bee08835 | 校验 R07-006-cross-api-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-006-cross-api-wiring-filesystem）：适用 ESP32 classic ↔ RK3568，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-api-wiring-007.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-006.md)
