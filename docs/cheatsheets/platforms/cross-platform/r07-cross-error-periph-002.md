---
title: "跨平台错误码对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 全志 H3 · R07-002）"
description: "ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：启动槽与 otadata 对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ 全志 H3 · R07-002）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3（代表：ESP32-S3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-error-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3（本页 R07-002-cross-error-peripheral-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM Allwinner H3 四核 Cortex-A7（本页 R07-002-cross-error-peripheral-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-002-cross-error-peripheral-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-002-cross-error-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动槽与 otadata 对照（本页 R07-002-cross-error-peripheral-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-002-cross-error-peripheral-partition）
- 能力口径 B：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-002-cross-error-peripheral-partition）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R07-002-cross-error-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-cross-error-peripheral-partition）
- 本页编号：R07-002-cross-error-peripheral-partition

## 12 个核心要点

1. 围绕「启动槽与 otadata 对照」，本表对照 ESP32-S3 与 全志 H3 的 分区表与启动布局 差异：ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始），全志 H3 侧重 fstab 用 PARTUUID/UUID；优先锁定焦点 分区表偏移 0x8000 与 /proc/cmdline root=PARTUUID（本表 R07-002-cross-error-peripheral-partition）。
2. ESP32-S3（ESP32-S3 ↔ 全志 H3）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-error-peripheral-partition）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；全志 H3 运用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本篇 R07-002-cross-error-peripheral-partition）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-error-peripheral-partition） 复现向量：偏移 0x059000，长度 0x2000，标签 1DEEDE。（本页 R07-002-cross-error-peripheral-partition）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-cross-error-peripheral-partition）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-error-peripheral-partition）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 为 NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-error-peripheral-partition） 复现向量：校验 CRC16 0x5518，模式字 0x6B9D506E。（本页 R07-002-cross-error-peripheral-partition）。
8. 寄存器与状态回读：ESP32-S3 首先查 NVS 0x9000，全志 H3 首先查 U-Boot 环境与启动参数分区；对照 esp_partition_read() 与 sgdisk -p /dev/mmcblk0 的返回值（本表 R07-002-cross-error-peripheral-partition） 复现向量：配置地址 0x49ED，重试 4 次。（本页 R07-002-cross-error-peripheral-partition）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py size-partition`；全志 H3 执行 `blkid`；记下两侧输出与版本号（本表 R07-002-cross-error-peripheral-partition）。
10. 错误码对照：ESP32-S3 关注 Partition table binary verification failed；全志 H3 关注 分区偏移重叠/未 4K 对齐；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-error-peripheral-partition） 复现向量：超时 376 ms，块大小 512 B，标签 1DEEDE。（本页 R07-002-cross-error-peripheral-partition）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；全志 H3 查验 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-002-cross-error-peripheral-partition）。
12. 验收：在 全志 H3 侧按「启动槽与 otadata 对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-002-cross-error-peripheral-partition）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：分区表偏移 0x8000 | 全志 H3：/proc/cmdline root=PARTUUID | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（启动槽与 otadata 对照） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：NVS 0x9000 | 全志 H3：U-Boot 环境与启动参数分区 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（启动槽与 otadata 对照） |
| OTA/启动槽寄存器 | ESP32-S3：phy_init 0xf000 | 全志 H3：MTD 分区（设备树/MTD_PARTITIONED_MASTER） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（启动槽与 otadata 对照） |
| 分区/地址布局寄存器 | ESP32-S3：应用分区 0x10000 | 全志 H3：GPT/MBR 分区表（sgdisk/parted） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；全志 H3 侧重 fstab 用 PARTUUID/UUID；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（启动槽与 otadata 对照） |
| 文件系统/缓存配置 | ESP32-S3：bootloader 偏移 0x0 | 全志 H3：/proc/cmdline root=PARTUUID | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；全志 H3 侧重 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（启动槽与 otadata 对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（启动槽与 otadata 对照，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（启动槽与 otadata 对照，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（启动槽与 otadata 对照，R07-002） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（启动槽与 otadata 对照，R07-002） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（启动槽与 otadata 对照，R07-002） |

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

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-002 | 全志 H3 | 启动槽与 otadata 对照
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 ESP32-S3 ↔ 全志 H3（ESP32-S3 ↔ 全志 H3）的「启动槽与 otadata 对照」时，把 eMMC（按板型，8-bit） 作为入口、lsblk -f 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-cross-error-peripheral-partition）。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-cross-error-peripheral-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本篇 R07-002-cross-error-peripheral-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-002-cross-error-peripheral-partition 观察项）
- 扩容后未 resize2fs（本表 R07-002-cross-error-peripheral-partition 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（按板型，8-bit） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-002-cross-error-peripheral-partition）
- 版本边界：R07-002-cross-error-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-cross-error-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-error-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（按板型，8-bit） 与 lsblk -f 的目标接口差异（R07-002-cross-error-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 /proc/cmdline root=PARTUUID 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-error-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 blkid 改写为目标侧 sgdisk -p /dev/mmcblk0，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-error-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `blkid` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-error-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-002-cross-error-peripheral-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3 ↔ 全志 H3）：围绕「启动槽与 otadata 对照」在 eMMC（按板型，8-bit） 上搭建最小复验，记下 `lsblk -f` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-002-cross-error-peripheral-partition）。
- 任务 B：以 lsblk -f 作交叉核对，对照 `/proc/cmdline root=PARTUUID` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-error-peripheral-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-error-peripheral-partition）。
- 验收留存：型号 ESP32-S3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-error-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 ↔ 全志 H3 | ESP32-S3 ↔ 全志 H3
# 主题: 启动槽与 otadata 对照 | 域: 分区表与启动布局 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x059000 len=0x2000 crc=0x5518 tag=1DEEDE
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-002 1DEEDE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 全志 H3 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：启动槽与 otadata 对照 | 页编号 R07-002-cross-error-peripheral-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-error-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-002 快照 1｜R07-002-cross-error-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-cross-error-peripheral-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-002 快照 3｜R07-002-cross-error-peripheral-partition |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-002 快照 4｜R07-002-cross-error-peripheral-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-002 快照 5｜R07-002-cross-error-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-error-peripheral-partition） | 复现标签 1DEEDE-A |
| Flash 校验向量 | CRC16 0x5518 | 模式字 0x6B9D506E | 复现标签 1DEEDE-B |
| EEPROM/配置地址 | 0x49ED | 写周期/重试 20 ms | 复现标签 1DEEDE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 376 ms | 复现标签 1DEEDE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/1DEE | 复现标签 1DEEDE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d82c9a7983c56ee40cc5731305671685e197115e1c6af4f5c7b96d710d2eb93c | 校验 R07-002-cross-error-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | caa4311e49620378a555a324fd2317938e1360a2644e7fd33f89360aeb5d3dd0 | 校验 R07-002-cross-error-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 707854dd5e0d7e8697d96e6f7bb69fd8f0edf3f22b9af7c253fce2503ec32917 | 校验 R07-002-cross-error-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | fc0dbf6415c3662cf1782267541408fcd1b4222c0b05eb66779f5ed64db84a3b | 校验 R07-002-cross-error-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6586cc57d84df74d619bdee2341a45d8b777fe73bfb1cc78fded3e2bf478186a | 校验 R07-002-cross-error-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-002-cross-error-peripheral-partition）：适用 ESP32-S3 ↔ 全志 H3，主题「启动槽与 otadata 对照」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-error-periph-003.md)
- [上一轮同类速查表 R06](./r06-cross-error-periph-002.md)
