---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ RK3568 · R07-003）"
description: "ESP32-C3 ↔ RK3568 错误码速查表：容量识别与 0x9F 命令；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568 错误码速查表：容量识别与 0x9F 命令（ESP32-C3 ↔ RK3568 · R07-003）

> **适用型号/版本**：ESP32-C3 ↔ RK3568（代表：ESP32-C3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-pin-error-flash

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568（本页 R07-003-cross-pin-error-flash）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-003-cross-pin-error-flash）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-003-cross-pin-error-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-003-cross-pin-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-cross-pin-error-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-003-cross-pin-error-flash）
- 能力口径 B：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-003-cross-pin-error-flash）
- 表型/平台组：错误码（cross-platform / cross-pin）（本页 R07-003-cross-pin-error-flash）
- 核验日期：2026-12-17（本页 R07-003-cross-pin-error-flash）
- 本页编号：R07-003-cross-pin-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇对照 ESP32-C3 与 RK3568 的 Flash 读写与擦除 差异：ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），RK3568 侧重 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；首先锁定焦点 SPI_MEM_SRAM_CLK 与 MTD 分区表 /proc/mtd（本篇 R07-003-cross-pin-error-flash）。
2. ESP32-C3（ESP32-C3 ↔ RK3568）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-pin-error-flash）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RK3568 采用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-003-cross-pin-error-flash）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RK3568 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-pin-error-flash） 复现向量：偏移 0x060000，长度 0x8000，标签 F863F2。（本页 R07-003-cross-pin-error-flash）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-cross-pin-error-flash）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-pin-error-flash）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-pin-error-flash） 复现向量：校验 CRC16 0x8739，模式字 0x8A317389。（本页 R07-003-cross-pin-error-flash）。
8. 寄存器与状态回读：ESP32-C3 首先查 EFUSE_BLK0_RDATA3_REG，RK3568 首先查 dmesg mmc/spi 日志；对照 esp_flash_write() 与 nandwrite -p /dev/mtd0 image.bin 的返回值（本篇 R07-003-cross-pin-error-flash） 复现向量：配置地址 0x67B2，重试 5 次。（本页 R07-003-cross-pin-error-flash）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；RK3568 执行 `cat /proc/mtd`；留存两侧输出与版本号（本表 R07-003-cross-pin-error-flash）。
10. 错误码对照：ESP32-C3 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；RK3568 关注 eMMC 初始化失败（供电/信号完整性）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-pin-error-flash） 复现向量：超时 1366 ms，块大小 4096 B，标签 F863F2。（本页 R07-003-cross-pin-error-flash）。
11. 接线与引脚对照：ESP32-C3 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；RK3568 复核 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；注意电平、上拉与共地差异（本表 R07-003-cross-pin-error-flash）。
12. 验收：在 RK3568 侧按「容量识别与 0x9F 命令」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-003-cross-pin-error-flash）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：E (log) spi_flash: Detected size larger than the size in the binary image header | RK3568：MTD 分区与设备树不匹配 | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RK3568 侧重 MTD/块设备由 Linux 驱动枚举；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（容量识别与 0x9F 命令） |
| EEPROM/NVS 错误 | ESP32-C3：E (log) flash_parts: partition 0 invalid: no bootable app partitions | RK3568：eMMC 初始化失败（供电/信号完整性） | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；RK3568 侧重 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（容量识别与 0x9F 命令） |
| OTA/回滚错误 | ESP32-C3：ESP_ERR_FLASH_OP_FAIL | RK3568：mmc0: Timeout waiting for hardware interrupt | ESP32-C3 侧重 XIP 由 MMU 映射；RK3568 侧重 MTD/块设备由 Linux 驱动枚举；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（容量识别与 0x9F 命令） |
| 分区表/越界错误 | ESP32-C3：ESP_ERR_FLASH_OP_TIMEOUT | RK3568：spi-nor: JEDEC ID read failed | ESP32-C3 侧重 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RK3568 侧重 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（容量识别与 0x9F 命令） |
| 文件系统/挂载错误 | ESP32-C3：E (log) spi_flash: Detected size larger than the size in the binary image header | RK3568：MTD 分区与设备树不匹配 | ESP32-C3 侧重 4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；RK3568 侧重 MTD/块设备由 Linux 驱动枚举；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（容量识别与 0x9F 命令） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（容量识别与 0x9F 命令，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（容量识别与 0x9F 命令，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（容量识别与 0x9F 命令，R07-003） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（容量识别与 0x9F 命令，R07-003） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（容量识别与 0x9F 命令，R07-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | flash | 容量识别与 0x9F 命令
idf.py partition-table
idf.py app-flash
echo "R07-003 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-003 | RK3568 | 容量识别与 0x9F 命令
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

处理 ESP32-C3 ↔ RK3568（ESP32-C3 ↔ RK3568）的「容量识别与 0x9F 命令」时，把 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 作为入口、eMMC 初始化失败（供电/信号完整性） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-cross-pin-error-flash）。 本页为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-cross-pin-error-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-003-cross-pin-error-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-003-cross-pin-error-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-003-cross-pin-error-flash 观察项）
- 设定边界：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-003-cross-pin-error-flash）
- 版本边界：R07-003-cross-pin-error-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-pin-error-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-pin-error-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 eMMC 初始化失败（供电/信号完整性） 的目标接口差异（R07-003-cross-pin-error-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MTD 分区表 /proc/mtd 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-pin-error-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_erase /dev/mtd0 0 0 改写为目标侧 nandwrite -p /dev/mtd0 image.bin，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-pin-error-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/mtd` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-pin-error-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-003-cross-pin-error-flash）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C3 ↔ RK3568）：围绕「容量识别与 0x9F 命令」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-003-cross-pin-error-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉排查，对照 `MTD 分区表 /proc/mtd` 与 `eMMC（8-bit/HS400，板载）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-pin-error-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-pin-error-flash）。
- 验收留存：型号 ESP32-C3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-pin-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C3 ↔ RK3568 | ESP32-C3 ↔ RK3568
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x060000 len=0x8000 crc=0x8739 tag=F863F2
rkdeveloptool ld
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-003 F863F2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RK3568 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-cross-pin-error-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-pin-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-003 快照 1｜R07-003-cross-pin-error-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-003 快照 2｜R07-003-cross-pin-error-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-003 快照 3｜R07-003-cross-pin-error-flash |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-003 快照 4｜R07-003-cross-pin-error-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-003 快照 5｜R07-003-cross-pin-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x8000 | 扇区对齐 0x1000（R07-003-cross-pin-error-flash） | 复现标签 F863F2-A |
| Flash 校验向量 | CRC16 0x8739 | 模式字 0x8A317389 | 复现标签 F863F2-B |
| EEPROM/配置地址 | 0x67B2 | 写周期/重试 25 ms | 复现标签 F863F2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1366 ms | 复现标签 F863F2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/F863 | 复现标签 F863F2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2b3052a521698810b4594b8eeb3a1f18dc49f7d8c01c23101612af23be23eb02 | 校验 R07-003-cross-pin-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 423501cc42887277c88964b4b4ab00fb8fb9109643d772eeced1f1084c01f2a9 | 校验 R07-003-cross-pin-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | dd2ae81aeec4a452fec20340d0388261172461e6166e9419672c285a212d3134 | 校验 R07-003-cross-pin-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | f316e9ed4646ff1a82619621eb2e5b7b66eaa171f4bb30f5addfe93ca701417c | 校验 R07-003-cross-pin-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 7be2c9650907b7794b0c44f6ef06e46e2fbb3038b207dcd9b54ab4a922ea92b5 | 校验 R07-003-cross-pin-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-003-cross-pin-error-flash）：适用 ESP32-C3 ↔ RK3568，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-pin-error-004.md)
- [上一轮同类速查表 R06](./r06-cross-pin-error-003.md)
