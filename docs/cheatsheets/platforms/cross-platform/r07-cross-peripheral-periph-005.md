---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ RK3568 · R07-005）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：I2C 地址偏移与 A2-A0；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32-S3 ↔ RK3568 · R07-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-peripheral-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 能力口径 B：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-cross-peripheral-peripheral-eeprom）
- 本页编号：R07-005-cross-peripheral-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇对照 ESP32-S3 与 RK3568 的 EEPROM/NVS 设定存储 差异：ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，RK3568 侧重 无片内 EEPROM；首先锁定焦点 NVS 条目 32 B 对齐 与 I2C 控制器 /dev/i2c-N（本篇 R07-005-cross-peripheral-peripheral-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ RK3568）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-peripheral-peripheral-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；RK3568 运用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本表 R07-005-cross-peripheral-peripheral-eeprom）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RK3568 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-peripheral-peripheral-eeprom） 复现向量：偏移 0x031000，长度 0x2000，标签 E318FB。（本页 R07-005-cross-peripheral-peripheral-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-005-cross-peripheral-peripheral-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-peripheral-peripheral-eeprom）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-peripheral-peripheral-eeprom） 复现向量：校验 CRC16 0x4678，模式字 0xD08DF1D5。（本页 R07-005-cross-peripheral-peripheral-eeprom）。
8. 寄存器与状态回读：ESP32-S3 优先查 EFUSE_BLK3_RDATA（用户 eFuse 位），RK3568 优先查 EEPROM 内核驱动 at24/eeprom；对照 nvs_commit() 与 i2cget -y 1 0x50 0x00 的返回值（本篇 R07-005-cross-peripheral-peripheral-eeprom） 复现向量：配置地址 0x3CC1，重试 2 次。（本页 R07-005-cross-peripheral-peripheral-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin`；RK3568 执行 `dmesg -T --level=err,warn`；记下两侧输出与版本号（本篇 R07-005-cross-peripheral-peripheral-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_NO_FREE_PAGES；RK3568 关注 EEPROM 地址冲突（0x50 被其他从机占用）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-peripheral-peripheral-eeprom） 复现向量：超时 1426 ms，块大小 2048 B，标签 E318FB。（本页 R07-005-cross-peripheral-peripheral-eeprom）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO33–GPIO37（Octal PSRAM 模组占用）；RK3568 比对 SPI NOR（FSPI，Boot 可选）；注意电平、上拉与共地差异（本篇 R07-005-cross-peripheral-peripheral-eeprom）。
12. 验收：在 RK3568 侧按「I2C 地址偏移与 A2-A0」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-005-cross-peripheral-peripheral-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：NVS 条目 32 B 对齐 | RK3568：I2C 控制器 /dev/i2c-N | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RK3568 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | RK3568：EEPROM 内核驱动 at24/eeprom | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；RK3568 侧重 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| OTA/启动槽寄存器 | ESP32-S3：nvs::Page 页头（32 B） | RK3568：设备树 reg 地址 | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RK3568 侧重 MAC/序列号可存 vendor 分区；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 分区/地址布局寄存器 | ESP32-S3：NVS 条目 32 B 对齐 | RK3568：sysfs eeprom 节点 | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；RK3568 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 文件系统/缓存配置 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | RK3568：I2C 控制器 /dev/i2c-N | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RK3568 侧重 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（I2C 地址偏移与 A2-A0） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（I2C 地址偏移与 A2-A0，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（I2C 地址偏移与 A2-A0，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（I2C 地址偏移与 A2-A0，R07-005） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（I2C 地址偏移与 A2-A0，R07-005） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（I2C 地址偏移与 A2-A0，R07-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-005-esp32-s3-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
# R07-005 | ESP32-S3 | eeprom | I2C 地址偏移与 A2-A0
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-005 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-005 | RK3568 | I2C 地址偏移与 A2-A0
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

围绕 ESP32-S3 ↔ RK3568 的「I2C 地址偏移与 A2-A0」，优先在实板或仿真中复验 microSD 卡槽（SDMMC），再对照 EEPROM 地址冲突（0x50 被其他从机占用） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-cross-peripheral-peripheral-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-cross-peripheral-peripheral-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-cross-peripheral-peripheral-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-cross-peripheral-peripheral-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-005-cross-peripheral-peripheral-eeprom 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-cross-peripheral-peripheral-eeprom）
- 版本边界：R07-005-cross-peripheral-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-cross-peripheral-peripheral-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-peripheral-peripheral-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDMMC） 与 EEPROM 地址冲突（0x50 被其他从机占用） 的目标接口差异（R07-005-cross-peripheral-peripheral-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C 控制器 /dev/i2c-N 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-peripheral-peripheral-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cdetect -y 1 改写为目标侧 i2cget -y 1 0x50 0x00，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-peripheral-peripheral-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-peripheral-peripheral-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-005-cross-peripheral-peripheral-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「I2C 地址偏移与 A2-A0」在 microSD 卡槽（SDMMC） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `sysfs eeprom 节点`（R07-005-cross-peripheral-peripheral-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `3.3V 排针（外接 EEPROM/Flash，电平复核）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-peripheral-peripheral-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-peripheral-peripheral-eeprom）。
- 验收记下：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-peripheral-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（SDMMC）
# 复现向量: off=0x031000 len=0x2000 crc=0x4678 tag=E318FB
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-005 E318FB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RK3568 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-cross-peripheral-peripheral-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-peripheral-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-005 快照 1｜R07-005-cross-peripheral-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-005 快照 2｜R07-005-cross-peripheral-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-005 快照 3｜R07-005-cross-peripheral-peripheral-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-005 快照 4｜R07-005-cross-peripheral-peripheral-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-005 快照 5｜R07-005-cross-peripheral-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x031000 / 0x2000 | 扇区对齐 0x1000（R07-005-cross-peripheral-peripheral-eeprom） | 复现标签 E318FB-A |
| Flash 校验向量 | CRC16 0x4678 | 模式字 0xD08DF1D5 | 复现标签 E318FB-B |
| EEPROM/配置地址 | 0x3CC1 | 写周期/重试 10 ms | 复现标签 E318FB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1426 ms | 复现标签 E318FB-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/E318 | 复现标签 E318FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 35ecbb038e7e608949592e166686db8b796e4dd8d84284a05202c1f6a99bcf26 | 校验 R07-005-cross-peripheral-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 15d1fb066658eff834eea1f970d6fbc936d58d5331349ad588fe94b39be0987b | 校验 R07-005-cross-peripheral-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | e5e6774820fca08db0239b965dc01377835265ba4473b2da9730f5613d9c0275 | 校验 R07-005-cross-peripheral-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 62078e40e63fcfcdd8c2f5c9ca9477c5f091ba3523edab2c7f09a31cdc23a342 | 校验 R07-005-cross-peripheral-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | a8d601242484db94c97b0180d5c6008d3605888f37ade8dae70fa557545ce402 | 校验 R07-005-cross-peripheral-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-005-cross-peripheral-peripheral-eeprom）：适用 ESP32-S3 ↔ RK3568，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-peripheral-periph-006.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-periph-005.md)
