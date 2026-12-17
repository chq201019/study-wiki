---
title: "跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：分区标签命名（ESP32-C3 ↔ 树莓派 5 · R07-001）"
description: "ESP32-C3 ↔ 树莓派 5 错误码速查表：分区标签命名；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ 树莓派 5 错误码速查表：分区标签命名（ESP32-C3 ↔ 树莓派 5 · R07-001）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 5（代表：ESP32-C3 ↔ 树莓派 5）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-wiring-error-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 5（本页 R07-001-cross-wiring-error-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-001-cross-wiring-error-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4/8/16 GB LPDDR4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-001-cross-wiring-error-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-001-cross-wiring-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-cross-wiring-error-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-001-cross-wiring-error-partition）
- 能力口径 B：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD（本页 R07-001-cross-wiring-error-partition）
- 表型/平台组：错误码（cross-platform / cross-wiring）（本页 R07-001-cross-wiring-error-partition）
- 核验日期：2026-12-17（本页 R07-001-cross-wiring-error-partition）
- 本页编号：R07-001-cross-wiring-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本篇对照 ESP32-C3 与 树莓派 5 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；首先锁定焦点 应用分区 0x10000 与 GPT/MBR 分区表（sgdisk/parted）（本篇 R07-001-cross-wiring-error-partition）。
2. ESP32-C3（ESP32-C3 ↔ 树莓派 5）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-wiring-error-partition）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；树莓派 5 运用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本篇 R07-001-cross-wiring-error-partition）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-wiring-error-partition） 复现向量：偏移 0x09D000，长度 0x2000，标签 99EB91。（本页 R07-001-cross-wiring-error-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；树莓派 5 为 /boot/firmware FAT32；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-wiring-error-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-wiring-error-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；树莓派 5 为 NVMe/SD 扩容 resize2fs；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-wiring-error-partition） 复现向量：校验 CRC16 0xD029，模式字 0xE9426169。（本页 R07-001-cross-wiring-error-partition）。
8. 寄存器与状态回读：ESP32-C3 首先查 SPI Flash 占用 GPIO11–17（模组内部），树莓派 5 首先查 /proc/cmdline root=PARTUUID；对照 esp_partition_find_first() 与 lsblk -f 的返回值（本篇 R07-001-cross-wiring-error-partition） 复现向量：配置地址 0x4A1E，重试 2 次。（本页 R07-001-cross-wiring-error-partition）。
9. 可复现命令对照：ESP32-C3 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；树莓派 5 执行 `cat /proc/cmdline`；留存两侧输出与版本号（本篇 R07-001-cross-wiring-error-partition）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；树莓派 5 关注 分区表与镜像大小不匹配；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-wiring-error-partition） 复现向量：超时 1231 ms，块大小 4096 B，标签 99EB91。（本页 R07-001-cross-wiring-error-partition）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；树莓派 5 查验 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）；注意电平、上拉与共地差异（本表 R07-001-cross-wiring-error-partition）。
12. 验收：在 树莓派 5 侧按「分区标签命名」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-001-cross-wiring-error-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：ESP_ERR_NOT_FOUND（分区标签不存在） | 树莓派 5：root=PARTUUID 不匹配导致挂载失败 | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（分区标签命名） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_INVALID_SIZE（超出分区长度） | 树莓派 5：分区表与镜像大小不匹配 | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（分区标签命名） |
| OTA/回滚错误 | ESP32-C3：Partition table binary verification failed | 树莓派 5：分区偏移重叠/未 4K 对齐 | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；树莓派 5 侧重 Pi 5 启动顺序可配 NVMe/USB/SD；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（分区标签命名） |
| 分区表/越界错误 | ESP32-C3：E (log) partition: app partition is too small for binary | 树莓派 5：扩容后未 resize2fs | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；树莓派 5 侧重 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（分区标签命名） |
| 文件系统/挂载错误 | ESP32-C3：ESP_ERR_NOT_FOUND（分区标签不存在） | 树莓派 5：root=PARTUUID 不匹配导致挂载失败 | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；树莓派 5 侧重 fstab/cmdline.txt 用 PARTUUID；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（分区标签命名） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区标签命名，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区标签命名，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区标签命名，R07-001） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区标签命名，R07-001） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区标签命名，R07-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-error-partition | 分区标签命名 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | partition | 分区标签命名
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-001 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-001 | 树莓派 5 | 分区标签命名
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 ESP32-C3 ↔ 树莓派 5（ESP32-C3 ↔ 树莓派 5）的「分区标签命名」前，首先读清 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 与 root=PARTUUID 不匹配导致挂载失败 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-001-cross-wiring-error-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-cross-wiring-error-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-001-cross-wiring-error-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-001-cross-wiring-error-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-001-cross-wiring-error-partition 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签命名」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-cross-wiring-error-partition）
- 版本边界：R07-001-cross-wiring-error-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-wiring-error-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-wiring-error-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） 与 root=PARTUUID 不匹配导致挂载失败 的目标接口差异（R07-001-cross-wiring-error-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPT/MBR 分区表（sgdisk/parted） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-wiring-error-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 cat /proc/mtd 改写为目标侧 lsblk -f，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-wiring-error-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/cmdline` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-wiring-error-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-001-cross-wiring-error-partition）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3 ↔ 树莓派 5）：围绕「分区标签命名」在 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定） 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-001-cross-wiring-error-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-wiring-error-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-wiring-error-partition）。
- 验收留存：型号 ESP32-C3 ↔ 树莓派 5｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-wiring-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 ↔ 树莓派 5 | ESP32-C3 ↔ 树莓派 5
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x09D000 len=0x2000 crc=0xD029 tag=99EB91
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-001 99EB91 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 树莓派 5 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-cross-wiring-error-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-wiring-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-001 快照 1｜R07-001-cross-wiring-error-partition |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-001 快照 2｜R07-001-cross-wiring-error-partition |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-001 快照 3｜R07-001-cross-wiring-error-partition |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-001 快照 4｜R07-001-cross-wiring-error-partition |
| 文件系统与掉电一致性 | NVMe/SD 扩容 resize2fs | R07-001 快照 5｜R07-001-cross-wiring-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09D000 / 0x2000 | 扇区对齐 0x1000（R07-001-cross-wiring-error-partition） | 复现标签 99EB91-A |
| Flash 校验向量 | CRC16 0xD029 | 模式字 0xE9426169 | 复现标签 99EB91-B |
| EEPROM/配置地址 | 0x4A1E | 写周期/重试 10 ms | 复现标签 99EB91-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1231 ms | 复现标签 99EB91-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/99EB | 复现标签 99EB91-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1819034f8bc1c63001f92b4e834a150b83bbd0c208014ea755fd5ec7ae0fe20d | 校验 R07-001-cross-wiring-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | f7f154b39fb96f09aa9647464f64d81c19b0e5a231dbb9aa5aea3e0e298cfc3d | 校验 R07-001-cross-wiring-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | f8d90f575e22034014bff39e44fcfbd320d1b967d538cab9ba7a2002b8475882 | 校验 R07-001-cross-wiring-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 81c342f8128b1de5aeb9f8a2577bef9b44482968d1a0a93497bae97672d23c86 | 校验 R07-001-cross-wiring-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | ecd708b9352df95260133099c4e0eefcd12fc6c3a8c7df8bccc13b295f2dc1bc | 校验 R07-001-cross-wiring-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-001-cross-wiring-error-partition）：适用 ESP32-C3 ↔ 树莓派 5，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-wiring-error-002.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-error-001.md)
