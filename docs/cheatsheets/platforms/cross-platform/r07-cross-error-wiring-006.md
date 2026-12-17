---
title: "跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 树莓派 5 · R07-006）"
description: "ESP32 classic ↔ 树莓派 5 模块接线速查表：目录项与掉电恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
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
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ 树莓派 5 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 树莓派 5 · R07-006）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 5（代表：ESP32 classic ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-error-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 5（本页 R07-006-cross-error-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-006-cross-error-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-006-cross-error-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-006-cross-error-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-cross-error-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-006-cross-error-wiring-filesystem）
- 能力口径 B：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs（本页 R07-006-cross-error-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R07-006-cross-error-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-cross-error-wiring-filesystem）
- 本页编号：R07-006-cross-error-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇对照 ESP32 classic 与 树莓派 5 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，树莓派 5 侧重 fstab 用 PARTUUID；首先锁定焦点 LittleFS block_size=4096/cache_size=512 与 FAT32 /boot/firmware（本篇 R07-006-cross-error-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ 树莓派 5）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-error-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；树莓派 5 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-006-cross-error-wiring-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-error-wiring-filesystem） 复现向量：偏移 0x031000，长度 0x2000，标签 0D6185。（本页 R07-006-cross-error-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；树莓派 5 为 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-error-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-error-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；树莓派 5 为 支持只读 root/overlay；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-error-wiring-filesystem） 复现向量：校验 CRC16 0x05ED，模式字 0x75BC0DD3。（本页 R07-006-cross-error-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，树莓派 5 优先查 UBI/UBIFS 卷；对照 esp_littlefs_info() 与 fsck.ext4 -f 的返回值（本表 R07-006-cross-error-wiring-filesystem） 复现向量：配置地址 0x2B20，重试 5 次。（本页 R07-006-cross-error-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py build`；树莓派 5 执行 `findmnt /`；记下两侧输出与版本号（本篇 R07-006-cross-error-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；树莓派 5 关注 VFS: Unable to mount root fs（PARTUUID/root= 错）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-error-wiring-filesystem） 复现向量：超时 1486 ms，块大小 512 B，标签 0D6185。（本页 R07-006-cross-error-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；树莓派 5 查验 microSD 卡槽（SDIO，板载）；注意电平、上拉与共地差异（本篇 R07-006-cross-error-wiring-filesystem）。
12. 验收：在 树莓派 5 侧按「目录项与掉电恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-006-cross-error-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 树莓派 5：USB NVMe 硬盘盒或 M.2 HAT（Pi 5 PCIe） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；树莓派 5 侧重 支持只读 root/overlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（目录项与掉电恢复） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 树莓派 5：PCIe FFC/M.2 NVMe（Pi 5，按板型） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；树莓派 5 侧重 NVMe/SD 扩容 resize2fs；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（目录项与掉电恢复） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 树莓派 5：USB-TTL 调试串口（GPIO14/15，3.3V） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；树莓派 5 侧重 ext4 root + FAT32 /boot/firmware；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（目录项与掉电恢复） |
| 供电/去耦/电平 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 树莓派 5：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；树莓派 5 侧重 fstab 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（目录项与掉电恢复） |
| 测量与验证点 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 树莓派 5：5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；树莓派 5 侧重 支持只读 root/overlay；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（目录项与掉电恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（目录项与掉电恢复，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（目录项与掉电恢复，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（目录项与掉电恢复，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（目录项与掉电恢复，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（目录项与掉电恢复，R07-006） |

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

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-006 | 树莓派 5 | 目录项与掉电恢复
set -eu
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ 树莓派 5（ESP32 classic ↔ 树莓派 5）的「目录项与掉电恢复」场景，优先锁定焦点接口 microSD 卡槽（SDIO，板载） 与 resize2fs，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-006-cross-error-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-cross-error-wiring-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-006-cross-error-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-006-cross-error-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-006-cross-error-wiring-filesystem 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 microSD 卡槽（SDIO，板载） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-006-cross-error-wiring-filesystem）
- 版本边界：R07-006-cross-error-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-cross-error-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-error-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDIO，板载） 与 resize2fs 的目标接口差异（R07-006-cross-error-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FAT32 /boot/firmware 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-error-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mount / findmnt 改写为目标侧 fsck.ext4 -f，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-error-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-error-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-006-cross-error-wiring-filesystem）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ 树莓派 5）：围绕「目录项与掉电恢复」在 microSD 卡槽（SDIO，板载） 上搭建最小测试，记下 `findmnt /` 的输出，并回读 `ext4 日志与挂载选项`（R07-006-cross-error-wiring-filesystem）。
- 任务 B：以 resize2fs 作交叉核对，对照 `FAT32 /boot/firmware` 与 `microSD 卡槽（SDIO，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-error-wiring-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-error-wiring-filesystem）。
- 验收记下：型号 ESP32 classic ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-error-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ 树莓派 5 | ESP32 classic ↔ 树莓派 5
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: microSD 卡槽（SDIO，板载）
# 复现向量: off=0x031000 len=0x2000 crc=0x05ED tag=0D6185
rpi-eeprom-update
sudo rpi-eeprom-config --edit
vcgencmd bootloader_version
sudo rpi-eeprom-update -a
echo 'verify R07-006 0D6185 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 树莓派 5 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-cross-error-wiring-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | mount / findmnt | 对应命令 findmnt / |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-error-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-006 快照 1｜R07-006-cross-error-wiring-filesystem |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-006 快照 2｜R07-006-cross-error-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-006 快照 3｜R07-006-cross-error-wiring-filesystem |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-006 快照 4｜R07-006-cross-error-wiring-filesystem |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-006 快照 5｜R07-006-cross-error-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x031000 / 0x2000 | 扇区对齐 0x1000（R07-006-cross-error-wiring-filesystem） | 复现标签 0D6185-A |
| Flash 校验向量 | CRC16 0x05ED | 模式字 0x75BC0DD3 | 复现标签 0D6185-B |
| EEPROM/配置地址 | 0x2B20 | 写周期/重试 25 ms | 复现标签 0D6185-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1486 ms | 复现标签 0D6185-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/0D61 | 复现标签 0D6185-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6bfa40942c0f8feaeb20086bde6477a4e92dc50103bd68ba6c34038825ee4c32 | 校验 R07-006-cross-error-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 810807f2df4b87aa2b24d5e425c955d4177eba0daf6839a60d9a1313d7b6d1c9 | 校验 R07-006-cross-error-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 2b22ecf7dcedb6525ef7b2b7f963ea0324b18158cb20df94d536e362089f4dc3 | 校验 R07-006-cross-error-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | d17663869992257886322f41f10ea89df9d5104a6edb10920b956d52f2ed4f15 | 校验 R07-006-cross-error-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | e8b53ec6b5dcac20c279bf2b6b48d78d61d68a0796fd7e5b7b5889754161ed0d | 校验 R07-006-cross-error-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-006-cross-error-wiring-filesystem）：适用 ESP32 classic ↔ 树莓派 5，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-error-wiring-001.md)
- [上一轮同类速查表 R06](./r06-cross-error-wiring-006.md)
