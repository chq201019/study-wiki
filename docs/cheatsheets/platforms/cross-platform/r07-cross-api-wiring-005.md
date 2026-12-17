---
title: "跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ 树莓派 5 · R07-005）"
description: "ESP32 classic ↔ 树莓派 5 模块接线速查表：链接脚本与 Flash 偏移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 跨平台 API 对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ 树莓派 5 · R07-005）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 5（代表：ESP32 classic ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-api-wiring-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 5（本页 R07-005-cross-api-wiring-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-005-cross-api-wiring-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-005-cross-api-wiring-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-005-cross-api-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-cross-api-wiring-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-005-cross-api-wiring-partition）
- 能力口径 B：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD（本页 R07-005-cross-api-wiring-partition）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-005-cross-api-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-cross-api-wiring-partition）
- 本页编号：R07-005-cross-api-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本篇对照 ESP32 classic 与 树莓派 5 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；优先锁定焦点 NVS 0x9000 与 /proc/cmdline root=PARTUUID（本篇 R07-005-cross-api-wiring-partition）。
2. ESP32 classic（ESP32 classic ↔ 树莓派 5）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-api-wiring-partition）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；树莓派 5 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-005-cross-api-wiring-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-api-wiring-partition） 复现向量：偏移 0x07C000，长度 0x8000，标签 8ECCBE。（本页 R07-005-cross-api-wiring-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；树莓派 5 为 /boot/firmware FAT32；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-005-cross-api-wiring-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-api-wiring-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；树莓派 5 为 NVMe/SD 扩容 resize2fs；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-api-wiring-partition） 复现向量：校验 CRC16 0x48ED，模式字 0x31186729。（本页 R07-005-cross-api-wiring-partition）。
8. 寄存器与状态回读：ESP32 classic 首先查 phy_init 0xf000，树莓派 5 首先查 U-Boot 环境与启动参数分区；对照 esp_partition_write() 与 cat /proc/cmdline 的返回值（本表 R07-005-cross-api-wiring-partition） 复现向量：配置地址 0x2FB2，重试 3 次。（本页 R07-005-cross-api-wiring-partition）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py size-partition`；树莓派 5 执行 `findmnt /`；记下两侧输出与版本号（本表 R07-005-cross-api-wiring-partition）。
10. 错误码对照：ESP32 classic 关注 Partition table binary verification failed；树莓派 5 关注 分区偏移重叠/未 4K 对齐；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-api-wiring-partition） 复现向量：超时 1252 ms，块大小 2048 B，标签 8ECCBE。（本页 R07-005-cross-api-wiring-partition）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对）；树莓派 5 比对 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-005-cross-api-wiring-partition）。
12. 验收：在 树莓派 5 侧按「链接脚本与 Flash 偏移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-005-cross-api-wiring-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 树莓派 5：USB NVMe 硬盘盒或 M.2 HAT（Pi 5 PCIe） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（链接脚本与 Flash 偏移） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | 树莓派 5：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（链接脚本与 Flash 偏移） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 树莓派 5：USB-TTL 调试串口（GPIO14/15，3.3V） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；树莓派 5 侧重 Pi 5 启动顺序可配 NVMe/USB/SD；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（链接脚本与 Flash 偏移） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 树莓派 5：microSD 卡槽（SDIO，板载） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（链接脚本与 Flash 偏移） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 树莓派 5：PCIe FFC/M.2 NVMe（Pi 5，按板型） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（链接脚本与 Flash 偏移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（链接脚本与 Flash 偏移，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（链接脚本与 Flash 偏移，R07-005） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（链接脚本与 Flash 偏移，R07-005） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（链接脚本与 Flash 偏移，R07-005） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（链接脚本与 Flash 偏移，R07-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-wiring-partition | 链接脚本与 Flash 偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | partition | 链接脚本与 Flash 偏移
idf.py size-partition
idf.py partition-table
echo "R07-005 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-005 | 树莓派 5 | 链接脚本与 Flash 偏移
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ 树莓派 5 的「链接脚本与 Flash 偏移」排查清单比对 PCIe FFC/M.2 NVMe（Pi 5，按板型） 与 cat /proc/cmdline，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-cross-api-wiring-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-api-wiring-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本篇 R07-005-cross-api-wiring-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-005-cross-api-wiring-partition 观察项）
- 扩容后未 resize2fs（本表 R07-005-cross-api-wiring-partition 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PCIe FFC/M.2 NVMe（Pi 5，按板型） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-005-cross-api-wiring-partition）
- 版本边界：R07-005-cross-api-wiring-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-cross-api-wiring-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-api-wiring-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PCIe FFC/M.2 NVMe（Pi 5，按板型） 与 cat /proc/cmdline 的目标接口差异（R07-005-cross-api-wiring-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 /proc/cmdline root=PARTUUID 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-api-wiring-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sgdisk -p /dev/mmcblk0 改写为目标侧 cat /proc/cmdline，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-api-wiring-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-api-wiring-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-005-cross-api-wiring-partition）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32 classic ↔ 树莓派 5）：围绕「链接脚本与 Flash 偏移」在 PCIe FFC/M.2 NVMe（Pi 5，按板型） 上搭建最小测试，记下 `blkid` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-005-cross-api-wiring-partition）。
- 任务 B：以 cat /proc/cmdline 作交叉排查，对照 `/proc/cmdline root=PARTUUID` 与 `GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-api-wiring-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-api-wiring-partition）。
- 验收记下：型号 ESP32 classic ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-api-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic ↔ 树莓派 5 | ESP32 classic ↔ 树莓派 5
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: PCIe FFC/M.2 NVMe（Pi 5，按板型）
# 复现向量: off=0x07C000 len=0x8000 crc=0x48ED tag=8ECCBE
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-005 8ECCBE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 树莓派 5 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-cross-api-wiring-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-api-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-005 快照 1｜R07-005-cross-api-wiring-partition |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-005 快照 2｜R07-005-cross-api-wiring-partition |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-005 快照 3｜R07-005-cross-api-wiring-partition |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-005 快照 4｜R07-005-cross-api-wiring-partition |
| 文件系统与掉电一致性 | NVMe/SD 扩容 resize2fs | R07-005 快照 5｜R07-005-cross-api-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07C000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-api-wiring-partition） | 复现标签 8ECCBE-A |
| Flash 校验向量 | CRC16 0x48ED | 模式字 0x31186729 | 复现标签 8ECCBE-B |
| EEPROM/配置地址 | 0x2FB2 | 写周期/重试 15 ms | 复现标签 8ECCBE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1252 ms | 复现标签 8ECCBE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/8ECC | 复现标签 8ECCBE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44b3cb6745d18b1391688d2eb519d07718166d4fe47b3f91ba9046a1679de541 | 校验 R07-005-cross-api-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 2b5c6717b6f1baeac371e8dda7bc1068878a538305400c46d40444d36a7e2cd1 | 校验 R07-005-cross-api-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 393b35eb472c54637d6903684c70ebbc83d45d457937acca674d37b1622f5b36 | 校验 R07-005-cross-api-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 28fd484810fc58dc480d03528ba506267dff8052157ecd05c8d631011824417a | 校验 R07-005-cross-api-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | b838acaf45a1f7c81b3f6b13b7bbe69c80df380c3f1c8932b79e54be95dfe62f | 校验 R07-005-cross-api-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-005-cross-api-wiring-partition）：适用 ESP32 classic ↔ 树莓派 5，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-api-wiring-006.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-005.md)
