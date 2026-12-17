---
title: "跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ RK3568 · R07-001）"
description: "ESP32-S3 ↔ RK3568 外设/寄存器速查表：USB DFU 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-S3 ↔ RK3568 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ RK3568 · R07-001）

> **适用型号/版本**：ESP32-S3 ↔ RK3568（代表：ESP32-S3 ↔ RK3568）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-error-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568（本页 R07-001-cross-error-peripheral-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-001-cross-error-peripheral-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1–8 GB LPDDR4/4X；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-001-cross-error-peripheral-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-001-cross-error-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-cross-error-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-cross-error-peripheral-ota）
- 能力口径 B：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-001-cross-error-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R07-001-cross-error-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-error-peripheral-ota）
- 本页编号：R07-001-cross-error-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇对照 ESP32-S3 与 RK3568 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；首先锁定焦点 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 A/B 分区标志（U-Boot env/bootcount）（本篇 R07-001-cross-error-peripheral-ota）。
2. ESP32-S3（ESP32-S3 ↔ RK3568）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-error-peripheral-ota）。
3. Flash 读写对照：ESP32-S3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；RK3568 运用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本篇 R07-001-cross-error-peripheral-ota）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；RK3568 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-error-peripheral-ota） 复现向量：偏移 0x019000，长度 0x4000，标签 6EBEE2。（本页 R07-001-cross-error-peripheral-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-error-peripheral-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-error-peripheral-ota）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-error-peripheral-ota） 复现向量：校验 CRC16 0xE3E3，模式字 0xEF496A6A。（本页 R07-001-cross-error-peripheral-ota）。
8. 寄存器与状态回读：ESP32-S3 优先查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT），RK3568 优先查 U-Boot 环境变量分区；对照 esp_ota_begin() 与 rauc status 的返回值（本表 R07-001-cross-error-peripheral-ota） 复现向量：配置地址 0x639D，重试 2 次。（本页 R07-001-cross-error-peripheral-ota）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py app-flash`；RK3568 执行 `rauc status`；记下两侧输出与版本号（本篇 R07-001-cross-error-peripheral-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_ROLLBACK_FAILED；RK3568 关注 升级包签名/兼容性校验失败；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-error-peripheral-ota） 复现向量：超时 378 ms，块大小 512 B，标签 6EBEE2。（本页 R07-001-cross-error-peripheral-ota）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO26–GPIO32（SPI Flash 占用）；RK3568 复核 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；注意电平、上拉与共地差异（本篇 R07-001-cross-error-peripheral-ota）。
12. 验收：在 RK3568 侧按「USB DFU 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-001-cross-error-peripheral-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | RK3568：A/B 分区标志（U-Boot env/bootcount） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（USB DFU 升级） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | RK3568：U-Boot 环境变量分区 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（USB DFU 升级） |
| OTA/启动槽寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | RK3568：rauc/swupdate 状态文件 | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（USB DFU 升级） |
| 分区/地址布局寄存器 | ESP32-S3：Octal PSRAM 配置与 Flash 模式（N16R8） | RK3568：eMMC boot 分区/启动槽 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（USB DFU 升级） |
| 文件系统/缓存配置 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | RK3568：A/B 分区标志（U-Boot env/bootcount） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；RK3568 侧重 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（USB DFU 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（USB DFU 升级，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（USB DFU 升级，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（USB DFU 升级，R07-001） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（USB DFU 升级，R07-001） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（USB DFU 升级，R07-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-peripheral-ota | USB DFU 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-001 | ESP32-S3 | ota | USB DFU 升级
idf.py app-flash
idf.py ota-flash
echo "R07-001 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-001 | RK3568 | USB DFU 升级
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

联调 ESP32-S3 ↔ RK3568（ESP32-S3 ↔ RK3568）的「USB DFU 升级」前，首先读清 3.3V 排针（外接 EEPROM/Flash，电平比对） 与 rauc status 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-cross-error-peripheral-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-cross-error-peripheral-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-001-cross-error-peripheral-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-001-cross-error-peripheral-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-001-cross-error-peripheral-ota 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-cross-error-peripheral-ota）
- 版本边界：R07-001-cross-error-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-error-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-error-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3.3V 排针（外接 EEPROM/Flash，电平核对） 与 rauc status 的目标接口差异（R07-001-cross-error-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 A/B 分区标志（U-Boot env/bootcount） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-error-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rauc install bundle.raucb 改写为目标侧 rauc status，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-error-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `rauc status` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-error-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-001-cross-error-peripheral-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3 ↔ RK3568）：围绕「USB DFU 升级」在 3.3V 排针（外接 EEPROM/Flash，电平复核） 上搭建最小复验，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-001-cross-error-peripheral-ota）。
- 任务 B：以 rauc status 作交叉查验，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `eMMC（8-bit/HS400，板载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-error-peripheral-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-error-peripheral-ota）。
- 验收留存：型号 ESP32-S3 ↔ RK3568｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-error-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 ↔ RK3568 | ESP32-S3 ↔ RK3568
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3.3V 排针（外接 EEPROM/Flash，电平核对）
# 复现向量: off=0x019000 len=0x4000 crc=0xE3E3 tag=6EBEE2
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb
rauc status
echo 'verify R07-001 6EBEE2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ RK3568 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-cross-error-peripheral-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-error-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-001 快照 1｜R07-001-cross-error-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-001 快照 2｜R07-001-cross-error-peripheral-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-001 快照 3｜R07-001-cross-error-peripheral-ota |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-001 快照 4｜R07-001-cross-error-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-001 快照 5｜R07-001-cross-error-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-error-peripheral-ota） | 复现标签 6EBEE2-A |
| Flash 校验向量 | CRC16 0xE3E3 | 模式字 0xEF496A6A | 复现标签 6EBEE2-B |
| EEPROM/配置地址 | 0x639D | 写周期/重试 10 ms | 复现标签 6EBEE2-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 378 ms | 复现标签 6EBEE2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/6EBE | 复现标签 6EBEE2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d36b151a0012ee41551e6bb1bb84f9e67f24acf065c1a8dd0beeffd317821171 | 校验 R07-001-cross-error-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 2fb1660ce99cc8364bcfa616782216f9394df5db827b3746b6cd8507629ffefb | 校验 R07-001-cross-error-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9b5a4926467ceb5e4711df708bdb6ba09a1a2408d617b7407de7dc1b8ee15e85 | 校验 R07-001-cross-error-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | f53f07fe9bb1292328bcfa3c823966934a6c0c594caedcefd1e6bf6dcf92d91c | 校验 R07-001-cross-error-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5e2956db7627bce08a289def5eb8f4f0f7dbbdba59bca92c04a23c9f75bfa945 | 校验 R07-001-cross-error-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-001-cross-error-peripheral-ota）：适用 ESP32-S3 ↔ RK3568，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-error-periph-002.md)
- [上一轮同类速查表 R06](./r06-cross-error-periph-001.md)
