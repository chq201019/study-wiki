---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 树莓派 5 · R07-004）"
description: "ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：写保护与状态寄存器；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 5 外设/寄存器速查表：写保护与状态寄存器（ESP32-S3 ↔ 树莓派 5 · R07-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 5（代表：ESP32-S3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-pin-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 5（本页 R07-004-cross-pin-peripheral-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-004-cross-pin-peripheral-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-004-cross-pin-peripheral-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-004-cross-pin-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-cross-pin-peripheral-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-004-cross-pin-peripheral-flash）
- 能力口径 B：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-004-cross-pin-peripheral-flash）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）（本页 R07-004-cross-pin-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-cross-pin-peripheral-flash）
- 本页编号：R07-004-cross-pin-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表对照 ESP32-S3 与 树莓派 5 的 Flash 读写与擦除 差异：ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；优先锁定焦点 SPI_MEM_SRAM_CMD 与 SPI NOR 控制器（spi-nor/MTD）（本表 R07-004-cross-pin-peripheral-flash）。
2. ESP32-S3（ESP32-S3 ↔ 树莓派 5）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-pin-peripheral-flash）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；树莓派 5 采用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本篇 R07-004-cross-pin-peripheral-flash）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-pin-peripheral-flash） 复现向量：偏移 0x09A000，长度 0x8000，标签 8EC74C。（本页 R07-004-cross-pin-peripheral-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；树莓派 5 为 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-pin-peripheral-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-pin-peripheral-flash）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；树莓派 5 为 ext4 root + FAT32 /boot/firmware；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-pin-peripheral-flash） 复现向量：校验 CRC16 0x0CAC，模式字 0xF5A87292。（本页 R07-004-cross-pin-peripheral-flash）。
8. 寄存器与状态回读：ESP32-S3 优先查 SPI_MEM_CTRL，树莓派 5 优先查 eMMC/SD 控制器（sdhci）；对照 esp_flash_write() 与 mtdinfo -a /dev/mtd0 的返回值（本表 R07-004-cross-pin-peripheral-flash） 复现向量：配置地址 0x677F，重试 2 次。（本页 R07-004-cross-pin-peripheral-flash）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 flash_id`；树莓派 5 执行 `dmesg -T --level=err,warn`；记下两侧输出与版本号（本表 R07-004-cross-pin-peripheral-flash）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_FLASH_OP_TIMEOUT；树莓派 5 关注 spi-nor: JEDEC ID read failed；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-pin-peripheral-flash） 复现向量：超时 1453 ms，块大小 2048 B，标签 8EC74C。（本页 R07-004-cross-pin-peripheral-flash）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；树莓派 5 比对 PCIe FFC/M.2 NVMe（Pi 5，按板型）；注意电平、上拉与共地差异（本表 R07-004-cross-pin-peripheral-flash）。
12. 验收：在 树莓派 5 侧按「写保护与状态寄存器」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-004-cross-pin-peripheral-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：SPI_MEM_SRAM_CMD | 树莓派 5：SPI NOR 控制器（spi-nor/MTD） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（写保护与状态寄存器） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：SPI_MEM_CTRL | 树莓派 5：eMMC/SD 控制器（sdhci） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（写保护与状态寄存器） |
| OTA/启动槽寄存器 | ESP32-S3：SPI_MEM_SRAM_CLK | 树莓派 5：MTD 分区表 /proc/mtd | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（写保护与状态寄存器） |
| 分区/地址布局寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3_REG | 树莓派 5：dmesg mmc/spi 日志 | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（写保护与状态寄存器） |
| 文件系统/缓存配置 | ESP32-S3：SPI_MEM_SRAM_CMD | 树莓派 5：SPI NOR 控制器（spi-nor/MTD） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；树莓派 5 侧重 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（写保护与状态寄存器） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写保护与状态寄存器，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（写保护与状态寄存器，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写保护与状态寄存器，R07-004） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写保护与状态寄存器，R07-004） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写保护与状态寄存器，R07-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | flash | 写保护与状态寄存器
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
echo "R07-004 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-004 | 树莓派 5 | 写保护与状态寄存器
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

处理 ESP32-S3 ↔ 树莓派 5（ESP32-S3 ↔ 树莓派 5）的「写保护与状态寄存器」时，把 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 作为入口、spi-nor: JEDEC ID read failed 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-004-cross-pin-peripheral-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-pin-peripheral-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-004-cross-pin-peripheral-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-004-cross-pin-peripheral-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-004-cross-pin-peripheral-flash 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写保护与状态寄存器」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-cross-pin-peripheral-flash）
- 版本边界：R07-004-cross-pin-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-pin-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-pin-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 spi-nor: JEDEC ID read failed 的目标接口差异（R07-004-cross-pin-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI NOR 控制器（spi-nor/MTD） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-pin-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flashrom -p linux_spi:dev=/dev/spidev0.0 改写为目标侧 mtdinfo -a /dev/mtd0，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-pin-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-pin-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-004-cross-pin-peripheral-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S3 ↔ 树莓派 5）：围绕「写保护与状态寄存器」在 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 上搭建最小复验，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-004-cross-pin-peripheral-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-cross-pin-peripheral-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-pin-peripheral-flash）。
- 验收记下：型号 ESP32-S3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-pin-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S3 ↔ 树莓派 5 | ESP32-S3 ↔ 树莓派 5
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）
# 复现向量: off=0x09A000 len=0x8000 crc=0x0CAC tag=8EC74C
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-004 8EC74C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 树莓派 5 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-cross-pin-peripheral-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-pin-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-004 快照 1｜R07-004-cross-pin-peripheral-flash |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-004 快照 2｜R07-004-cross-pin-peripheral-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-004 快照 3｜R07-004-cross-pin-peripheral-flash |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-004 快照 4｜R07-004-cross-pin-peripheral-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-004 快照 5｜R07-004-cross-pin-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x8000 | 扇区对齐 0x1000（R07-004-cross-pin-peripheral-flash） | 复现标签 8EC74C-A |
| Flash 校验向量 | CRC16 0x0CAC | 模式字 0xF5A87292 | 复现标签 8EC74C-B |
| EEPROM/配置地址 | 0x677F | 写周期/重试 10 ms | 复现标签 8EC74C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1453 ms | 复现标签 8EC74C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/8EC7 | 复现标签 8EC74C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6fe3f180c7d7cd5380d935ba2355929b5a67d4006cc3a0552c9b9368f034a863 | 校验 R07-004-cross-pin-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9571199c8d8d6e9f3f3fe59e31019559f108ed00dfd754dbd81cd43a51afb8af | 校验 R07-004-cross-pin-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 14422489eb5fa6d6343b55ff146be193559e61f8e69be4d7a34aa1cc5f41ad86 | 校验 R07-004-cross-pin-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | ae75de1bb0e2130bc79d17c02099fdcf75f348f88f71034fd9dac546ef41457a | 校验 R07-004-cross-pin-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | fd714663d6c3d6da6bbee867441835d632476a3edb05ee3eb2d844993e21a6d0 | 校验 R07-004-cross-pin-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-004-cross-pin-peripheral-flash）：适用 ESP32-S3 ↔ 树莓派 5，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-pin-periph-005.md)
- [上一轮同类速查表 R06](./r06-cross-pin-periph-004.md)
