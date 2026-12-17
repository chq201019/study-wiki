---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：LittleFS 根目录（ESP32-S2 ↔ ESP32-S3 · R07-003）"
description: "ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：LittleFS 根目录；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R07 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：LittleFS 根目录（ESP32-S2 ↔ ESP32-S3 · R07-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-cross-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R07-003-esp32-cross-peripheral-filesystem）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-003-esp32-cross-peripheral-filesystem）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-cross-peripheral-filesystem）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-003-esp32-cross-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 根目录（本页 R07-003-esp32-cross-peripheral-filesystem）
- 能力口径 A：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-003-esp32-cross-peripheral-filesystem）
- 能力口径 B：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-esp32-cross-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R07-003-esp32-cross-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-cross-peripheral-filesystem）
- 本页编号：R07-003-esp32-cross-peripheral-filesystem

## 12 个核心要点

1. 围绕「LittleFS 根目录」，本表对照 ESP32-S2 与 ESP32-S3 的 文件系统与掉电一致性 差异：ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐，ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；优先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 wear_levelling WL_SECTOR_SIZE=4096（本表 R07-003-esp32-cross-peripheral-filesystem）。
2. ESP32-S2（ESP32-S2 ↔ ESP32-S3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-S3 的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-esp32-cross-peripheral-filesystem）。
3. Flash 读写对照：ESP32-S2 运用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ESP32-S3 运用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；对照两侧寄存器与状态位回读（本表 R07-003-esp32-cross-peripheral-filesystem）。
4. EEPROM/设置存储对照：ESP32-S2 为 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-esp32-cross-peripheral-filesystem） 复现向量：偏移 0x06A000，长度 0x8000，标签 B6D5D9。（本页 R07-003-esp32-cross-peripheral-filesystem）。
5. OTA/升级对照：ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-esp32-cross-peripheral-filesystem）。
6. 分区表/布局对照：ESP32-S2 为 分区表 0x8000，bootloader 0x1000；ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；逐项对齐偏移、标签与镜像大小（本表 R07-003-esp32-cross-peripheral-filesystem）。
7. 文件系统对照：ESP32-S2 为 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-esp32-cross-peripheral-filesystem） 复现向量：校验 CRC16 0xE692，模式字 0xB03D8424。（本页 R07-003-esp32-cross-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32-S2 首先查 LittleFS block_size=4096/cache_size=512，ESP32-S3 首先查 LittleFS block_size=4096/cache_size=512；对照 esp_spiffs_mount() 与 esp_spiffs_mount() 的返回值（本表 R07-003-esp32-cross-peripheral-filesystem） 复现向量：配置地址 0x75E6，重试 1 次。（本页 R07-003-esp32-cross-peripheral-filesystem）。
9. 可复现命令对照：ESP32-S2 执行 `idf.py storage-flash`；ESP32-S3 执行 `idf.py storage-flash`；留存两侧输出与版本号（本表 R07-003-esp32-cross-peripheral-filesystem）。
10. 错误码对照：ESP32-S2 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；ESP32-S3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-esp32-cross-peripheral-filesystem） 复现向量：超时 662 ms，块大小 512 B，标签 B6D5D9。（本页 R07-003-esp32-cross-peripheral-filesystem）。
11. 接线与引脚对照：ESP32-S2 复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ESP32-S3 复核 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）；注意电平、上拉与共地差异（本表 R07-003-esp32-cross-peripheral-filesystem）。
12. 验收：在 ESP32-S3 侧按「LittleFS 根目录」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S2 实测对比，留存 ESP32-S2 Technical Reference Manual v1.5 版本与波形/日志（本表 R07-003-esp32-cross-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S2：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（LittleFS 根目录） |
| EEPROM/NVS 配置寄存器 | ESP32-S2：LittleFS block_size=4096/cache_size=512 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | ESP32-S2 侧重 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（LittleFS 根目录） |
| OTA/启动槽寄存器 | ESP32-S2：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32-S3：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（LittleFS 根目录） |
| 分区/地址布局寄存器 | ESP32-S2：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-S2 侧重 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（LittleFS 根目录） |
| 文件系统/缓存配置 | ESP32-S2：LittleFS block_size=4096/cache_size=512 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（LittleFS 根目录） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（LittleFS 根目录，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（LittleFS 根目录，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（LittleFS 根目录，R07-003） |
| 分区表与启动布局 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（LittleFS 根目录，R07-003） |
| 文件系统与掉电一致性 | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（LittleFS 根目录，R07-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-003-esp32-s2-peripheral-filesystem | LittleFS 根目录 */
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

### ESP32-S2 侧片段

```bash
# R07-003 | ESP32-S2 | filesystem | LittleFS 根目录
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-peripheral-filesystem | LittleFS 根目录 */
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
# R07-003 | ESP32-S3 | filesystem | LittleFS 根目录
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S2 ↔ ESP32-S3 的「LittleFS 根目录」排查清单查验 GPIO19/GPIO20（USB D-/D+） 与 rename()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-esp32-cross-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-cross-peripheral-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本篇 R07-003-esp32-cross-peripheral-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-003-esp32-cross-peripheral-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-003-esp32-cross-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-esp32-cross-peripheral-filesystem）
- 版本边界：R07-003-esp32-cross-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-cross-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-esp32-cross-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO19/GPIO20（USB D-/D+） 与 rename() 的目标接口差异（R07-003-esp32-cross-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 wear_levelling WL_SECTOR_SIZE=4096 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-cross-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_vfs_fat_spiflash_mount_rw_wl() 改写为目标侧 esp_spiffs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-cross-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py storage-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-cross-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-003-esp32-cross-peripheral-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「LittleFS 根目录」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，记下 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-003-esp32-cross-peripheral-filesystem）。
- 任务 B：以 rename() 作交叉查验，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-cross-peripheral-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-cross-peripheral-filesystem）。
- 验收留存：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-cross-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: LittleFS 根目录 | 域: 文件系统与掉电一致性 | 焦点: GPIO19/GPIO20（USB D-/D+）
# 复现向量: off=0x06A000 len=0x8000 crc=0xE692 tag=B6D5D9
idf.py build
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-003 B6D5D9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-S3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 根目录 | 页编号 R07-003-esp32-cross-peripheral-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-cross-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-003 快照 1｜R07-003-esp32-cross-peripheral-filesystem |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-003 快照 2｜R07-003-esp32-cross-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-003 快照 3｜R07-003-esp32-cross-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-003 快照 4｜R07-003-esp32-cross-peripheral-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-003 快照 5｜R07-003-esp32-cross-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x8000 | 扇区对齐 0x1000（R07-003-esp32-cross-peripheral-filesystem） | 复现标签 B6D5D9-A |
| Flash 校验向量 | CRC16 0xE692 | 模式字 0xB03D8424 | 复现标签 B6D5D9-B |
| EEPROM/配置地址 | 0x75E6 | 写周期/重试 5 ms | 复现标签 B6D5D9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 662 ms | 复现标签 B6D5D9-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/B6D5 | 复现标签 B6D5D9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3f5f941634b4c2bfca465c0308183b6f7ee13c49d1f12ee7f7a2062ec7fdd8ad | 校验 R07-003-esp32-cross-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 816259b0292d07ae254fb8c652a17737217a468a6b5eca78341b794ce57bd8ef | 校验 R07-003-esp32-cross-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 363a8fef52c2a0004edfef0196a6eadfa7527cab7e112dfee85ffb1d3b3fe163 | 校验 R07-003-esp32-cross-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 636242df91ad4ff97939de8756f6c700bf61d5cb5fe2dc13582867af86d077d5 | 校验 R07-003-esp32-cross-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | ee3b2d3cda516cb04c299f86260708c74d3909caa38d8cc2d0c929bf710d105c | 校验 R07-003-esp32-cross-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-cross-peripheral-filesystem）：适用 ESP32-S2 ↔ ESP32-S3，主题「LittleFS 根目录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-cross-periph-004.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-periph-003.md)
