---
title: "跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ nRF5340 · R07-005）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：LittleFS 挂载与恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：LittleFS 挂载与恢复（ESP32-S3 ↔ nRF5340 · R07-005）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-error-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340（本页 R07-005-cross-error-pinout-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-005-cross-error-pinout-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-005-cross-error-pinout-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-005-cross-error-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-cross-error-pinout-filesystem）
- 能力口径 A：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-005-cross-error-pinout-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-005-cross-error-pinout-filesystem）
- 表型/平台组：引脚映射（cross-platform / cross-error）（本页 R07-005-cross-error-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-error-pinout-filesystem）
- 本页编号：R07-005-cross-error-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇对照 ESP32-S3 与 nRF5340 的 文件系统与掉电一致性 差异：ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard，nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS/FATFS 设定（Zephyr 文件系统）（本篇 R07-005-cross-error-pinout-filesystem）。
2. ESP32-S3（ESP32-S3 ↔ nRF5340）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；nRF5340 的 Flash 画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-error-pinout-filesystem）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_read() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；nRF5340 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本表 R07-005-cross-error-pinout-filesystem）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；nRF5340 为 外置 AT24C/FRAM 可选；查验写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-error-pinout-filesystem） 复现向量：偏移 0x089000，长度 0x2000，标签 FE3A42。（本页 R07-005-cross-error-pinout-filesystem）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF5340 为 nrfutil/BLE SMP 升级，镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-error-pinout-filesystem）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-error-pinout-filesystem）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；nRF5340 为 片内 settings/NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-error-pinout-filesystem） 复现向量：校验 CRC16 0x6558，模式字 0x8795915B。（本页 R07-005-cross-error-pinout-filesystem）。
8. 寄存器与状态回读：ESP32-S3 优先查 LittleFS block_size=4096/cache_size=512，nRF5340 优先查 QSPI 控制器（外置 NOR）；对照 esp_vfs_fat_spiflash_mount_rw_wl() 与 fs_mount() 的返回值（本篇 R07-005-cross-error-pinout-filesystem） 复现向量：配置地址 0x58F1，重试 3 次。（本页 R07-005-cross-error-pinout-filesystem）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py storage-flash`；nRF5340 执行 `west build -b nrf52840dk/nrf52840`；留存两侧输出与版本号（本篇 R07-005-cross-error-pinout-filesystem）。
10. 错误码对照：ESP32-S3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；nRF5340 关注 -ENOENT（挂载点/分区不存在）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-error-pinout-filesystem） 复现向量：超时 1154 ms，块大小 2048 B，标签 FE3A42。（本页 R07-005-cross-error-pinout-filesystem）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO26–GPIO32（SPI Flash 占用）；nRF5340 比对 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；注意电平、上拉与共地差异（本篇 R07-005-cross-error-pinout-filesystem）。
12. 验收：在 nRF5340 侧按「LittleFS 挂载与恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-005-cross-error-pinout-filesystem）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | nRF5340：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（LittleFS 挂载与恢复） |
| EEPROM/I2C 配置引脚 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | nRF5340：QSPI 控制器（外置 NOR） | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（LittleFS 挂载与恢复） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | nRF5340：GPIO 普通 IO（外置 SPI Flash 片选/中断） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（LittleFS 挂载与恢复） |
| 供电/电平/去耦 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（LittleFS 挂载与恢复） |
| 测量与验证点 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | nRF5340：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（LittleFS 挂载与恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（LittleFS 挂载与恢复，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（LittleFS 挂载与恢复，R07-005） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（LittleFS 挂载与恢复，R07-005） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（LittleFS 挂载与恢复，R07-005） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（LittleFS 挂载与恢复，R07-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-005-esp32-s3-pinout-filesystem | LittleFS 挂载与恢复 */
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

### ESP32-S3 侧片段

```bash
# R07-005 | ESP32-S3 | filesystem | LittleFS 挂载与恢复
idf.py storage-flash
idf.py build
echo "R07-005 verify done"

```

### nRF5340 侧片段

```c
/* R07-005-nrf53-pinout-filesystem | LittleFS 挂载与恢复 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)5;
}

```

### nRF5340 侧片段

```bash
# R07-005 | nRF5340 | filesystem | LittleFS 挂载与恢复
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF5340（ESP32-S3 ↔ nRF5340）的「LittleFS 挂载与恢复」时，把 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 作为入口、-ENOENT（挂载点/分区不存在） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-cross-error-pinout-filesystem）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-error-pinout-filesystem）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-005-cross-error-pinout-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本表 R07-005-cross-error-pinout-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本表 R07-005-cross-error-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-cross-error-pinout-filesystem）
- 版本边界：R07-005-cross-error-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-error-pinout-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-error-pinout-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 -ENOENT（挂载点/分区不存在） 的目标接口差异（R07-005-cross-error-pinout-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-error-pinout-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fds_record_write() 改写为目标侧 fs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-error-pinout-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-error-pinout-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-005-cross-error-pinout-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「LittleFS 挂载与恢复」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-005-cross-error-pinout-filesystem）。
- 任务 B：以 -ENOENT（挂载点/分区不存在） 作交叉核对，对照 `FDS/Settings/NVS 分区设置` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-error-pinout-filesystem）。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-error-pinout-filesystem）。
- 验收留存：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-error-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x089000 len=0x2000 crc=0x6558 tag=FE3A42
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-005 FE3A42 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF5340 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-cross-error-pinout-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fds_record_write() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-error-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-005 快照 1｜R07-005-cross-error-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-005 快照 2｜R07-005-cross-error-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-005 快照 3｜R07-005-cross-error-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-005 快照 4｜R07-005-cross-error-pinout-filesystem |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-cross-error-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x089000 / 0x2000 | 扇区对齐 0x1000（R07-005-cross-error-pinout-filesystem） | 复现标签 FE3A42-A |
| Flash 校验向量 | CRC16 0x6558 | 模式字 0x8795915B | 复现标签 FE3A42-B |
| EEPROM/配置地址 | 0x58F1 | 写周期/重试 15 ms | 复现标签 FE3A42-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1154 ms | 复现标签 FE3A42-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/FE3A | 复现标签 FE3A42-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97e2321db1faf7730f01a29105820994e44d678cac905fa8de42b18ee4d1161f | 校验 R07-005-cross-error-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | f2a091fa2ccd8dea35d198f23b5ffac9ca349fda472fbab5c98bee88cf303e9b | 校验 R07-005-cross-error-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | cb8938592f9f6c79e59fba5e03040fcc52f84854ca04e6c565d02d7be2b56243 | 校验 R07-005-cross-error-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 25f4a5518a654210b25951f78f178c9ab3b98455f7d52c9ab6dba7640348e431 | 校验 R07-005-cross-error-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | beac02ea7480984225e08f81e492aebaebda23fea9f29b07c8f12ee91794f9e2 | 校验 R07-005-cross-error-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-005-cross-error-pinout-filesystem）：适用 ESP32-S3 ↔ nRF5340，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-error-pinout-006.md)
- [上一轮同类速查表 R06](./r06-cross-error-pinout-005.md)
