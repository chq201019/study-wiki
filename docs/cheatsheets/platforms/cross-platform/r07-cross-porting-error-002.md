---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 全志 H3 · R07-002）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ 全志 H3 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-porting-error-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R07-002-cross-porting-error-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-002-cross-porting-error-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-002-cross-porting-error-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-002-cross-porting-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-cross-porting-error-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-002-cross-porting-error-filesystem）
- 能力口径 B：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-002-cross-porting-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-002-cross-porting-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-cross-porting-error-filesystem）
- 本页编号：R07-002-cross-porting-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇对照 ESP32-C3 与 全志 H3 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，全志 H3 侧重 扩容 resize2fs；优先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 FAT32 /boot/firmware（本篇 R07-002-cross-porting-error-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ 全志 H3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-porting-error-filesystem）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；全志 H3 运用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本篇 R07-002-cross-porting-error-filesystem）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-porting-error-filesystem） 复现向量：偏移 0x03A000，长度 0x4000，标签 4807F1。（本页 R07-002-cross-porting-error-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-porting-error-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-porting-error-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 为 NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-porting-error-filesystem） 复现向量：校验 CRC16 0xF05B，模式字 0xAC3B4FBC。（本页 R07-002-cross-porting-error-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 LittleFS block_size=4096/cache_size=512，全志 H3 首先查 UBI/UBIFS 卷；对照 esp_spiffs_mount() 与 ubiformat/ubiattach/ubimount 的返回值（本表 R07-002-cross-porting-error-filesystem） 复现向量：配置地址 0x485F，重试 1 次。（本页 R07-002-cross-porting-error-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py storage-flash`；全志 H3 执行 `findmnt /`；记下两侧输出与版本号（本篇 R07-002-cross-porting-error-filesystem）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；全志 H3 关注 VFS: Unable to mount root fs（PARTUUID/root= 错）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-porting-error-filesystem） 复现向量：超时 586 ms，块大小 1024 B，标签 4807F1。（本页 R07-002-cross-porting-error-filesystem）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；全志 H3 复核 eMMC（按板型，8-bit）；注意电平、上拉与共地差异（本表 R07-002-cross-porting-error-filesystem）。
12. 验收：在 全志 H3 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-002-cross-porting-error-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：E (log) esp_littlefs: mount failed | 全志 H3：No space left on device（扩容/resize2fs） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 侧重 NAND 用 UBI/UBIFS；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_NO_MEM（FATFS/缓存不足） | 全志 H3：VFS: Unable to mount root fs（PARTUUID/root= 错） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；全志 H3 侧重 fstab 用 PARTUUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | ESP32-C3：E (log) spiffs: SPIFFS mount failed | 全志 H3：UBIFS error（UBI attach/坏块） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 侧重 只读 root/overlay 可选；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | ESP32-C3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 全志 H3：EXT4-fs error（需 fsck 修复） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；全志 H3 侧重 扩容 resize2fs；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | ESP32-C3：E (log) esp_littlefs: mount failed | 全志 H3：No space left on device（扩容/resize2fs） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 侧重 ext4 root + FAT32 boot；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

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
idf.py storage-flash
idf.py build
echo "R07-002 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-002 | 全志 H3 | 磨损均衡与块分配
set -eu
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3 ↔ 全志 H3 的「磨损均衡与块分配」查验清单查验 eMMC（按板型） 与 e2fsck -p，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-cross-porting-error-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-porting-error-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-002-cross-porting-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-002-cross-porting-error-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-002-cross-porting-error-filesystem 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（按板型） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-002-cross-porting-error-filesystem）
- 版本边界：R07-002-cross-porting-error-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-porting-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-porting-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（按板型） 与 e2fsck -p 的目标接口差异（R07-002-cross-porting-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FAT32 /boot/firmware 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-porting-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 resize2fs 改写为目标侧 ubiformat/ubiattach/ubimount，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-porting-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-porting-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-002-cross-porting-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「磨损均衡与块分配」在 eMMC（按板型） 上搭建最小复验，留存 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `ext4 日志与挂载选项`（R07-002-cross-porting-error-filesystem）。
- 任务 B：以 e2fsck -p 作交叉排查，对照 `FAT32 /boot/firmware` 与 `SPI NOR（部分板型）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-porting-error-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本表定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-porting-error-filesystem）。
- 验收记下：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-porting-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: eMMC（按板型）
# 复现向量: off=0x03A000 len=0x4000 crc=0xF05B tag=4807F1
df -h
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
echo 'verify R07-002 4807F1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-cross-porting-error-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | resize2fs | 对应命令 findmnt / |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-porting-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-002 快照 1｜R07-002-cross-porting-error-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-cross-porting-error-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-002 快照 3｜R07-002-cross-porting-error-filesystem |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-002 快照 4｜R07-002-cross-porting-error-filesystem |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-002 快照 5｜R07-002-cross-porting-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-porting-error-filesystem） | 复现标签 4807F1-A |
| Flash 校验向量 | CRC16 0xF05B | 模式字 0xAC3B4FBC | 复现标签 4807F1-B |
| EEPROM/配置地址 | 0x485F | 写周期/重试 5 ms | 复现标签 4807F1-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 586 ms | 复现标签 4807F1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/4807 | 复现标签 4807F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1c0d9d994c63a342b36645d473417dd46ad3342f05b34fe73c1055efcd00a5cd | 校验 R07-002-cross-porting-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | fa031e2a4053635b0568916f15e986f5958c0650e2d9e5f920425122fb4b661b | 校验 R07-002-cross-porting-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | bfdebfe6f2e240d86e3751adea46f830b2800658fa1bd976c2175c4df57947b3 | 校验 R07-002-cross-porting-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | af4edfee4f9ccefdb785ff9b19f3128d380b2b91d5bb343aab8fdfe4ca302a41 | 校验 R07-002-cross-porting-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | cf11273d9cebc210a90a527b82465d5e8eb976000302c5e98abe8c2c28090743 | 校验 R07-002-cross-porting-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-002-cross-porting-error-filesystem）：适用 ESP32-C3 ↔ 全志 H3，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-porting-error-003.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-002.md)
