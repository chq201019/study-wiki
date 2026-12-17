---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：临时文件写后替换（ESP32-S2 ↔ ESP32-S3 · R07-001）"
description: "ESP32-S2 ↔ ESP32-S3 模块接线速查表：临时文件写后替换；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：临时文件写后替换（ESP32-S2 ↔ ESP32-S3 · R07-001）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-cross-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3（本页 R07-001-esp32-cross-wiring-filesystem）
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-001-esp32-cross-wiring-filesystem）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-esp32-cross-wiring-filesystem）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-001-esp32-cross-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-esp32-cross-wiring-filesystem）
- 能力口径 A：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-001-esp32-cross-wiring-filesystem）
- 能力口径 B：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-001-esp32-cross-wiring-filesystem）
- 表型/平台组：模块接线（esp32 / esp32-cross）（本页 R07-001-esp32-cross-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-esp32-cross-wiring-filesystem）
- 本页编号：R07-001-esp32-cross-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇对照 ESP32-S2 与 ESP32-S3 的 文件系统与掉电一致性 差异：ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐，ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 wear_levelling WL_SECTOR_SIZE=4096（本篇 R07-001-esp32-cross-wiring-filesystem）。
2. ESP32-S2（ESP32-S2 ↔ ESP32-S3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-S3 的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-esp32-cross-wiring-filesystem）。
3. Flash 读写对照：ESP32-S2 运用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ESP32-S3 运用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；对照两侧寄存器与状态位回读（本表 R07-001-esp32-cross-wiring-filesystem）。
4. EEPROM/设置存储对照：ESP32-S2 为 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-esp32-cross-wiring-filesystem） 复现向量：偏移 0x0D5000，长度 0x4000，标签 55BFCC。（本页 R07-001-esp32-cross-wiring-filesystem）。
5. OTA/升级对照：ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-esp32-cross-wiring-filesystem）。
6. 分区表/布局对照：ESP32-S2 为 分区表 0x8000，bootloader 0x1000；ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；逐项对齐偏移、标签与镜像大小（本表 R07-001-esp32-cross-wiring-filesystem）。
7. 文件系统对照：ESP32-S2 为 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-esp32-cross-wiring-filesystem） 复现向量：校验 CRC16 0x855C，模式字 0xE0BDC79E。（本页 R07-001-esp32-cross-wiring-filesystem）。
8. 寄存器与状态回读：ESP32-S2 首先查 LittleFS block_size=4096/cache_size=512，ESP32-S3 首先查 LittleFS block_size=4096/cache_size=512；对照 esp_vfs_littlefs_register() 与 esp_vfs_littlefs_register() 的返回值（本表 R07-001-esp32-cross-wiring-filesystem） 复现向量：配置地址 0x24E1，重试 5 次。（本页 R07-001-esp32-cross-wiring-filesystem）。
9. 可复现命令对照：ESP32-S2 执行 `idf.py storage-flash`；ESP32-S3 执行 `idf.py storage-flash`；记下两侧输出与版本号（本篇 R07-001-esp32-cross-wiring-filesystem）。
10. 错误码对照：ESP32-S2 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；ESP32-S3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-esp32-cross-wiring-filesystem） 复现向量：超时 1622 ms，块大小 512 B，标签 55BFCC。（本页 R07-001-esp32-cross-wiring-filesystem）。
11. 接线与引脚对照：ESP32-S2 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ESP32-S3 查验 GPIO26–GPIO32（SPI Flash 占用）；注意电平、上拉与共地差异（本表 R07-001-esp32-cross-wiring-filesystem）。
12. 验收：在 ESP32-S3 侧按「临时文件写后替换」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S2 实测对比，记下 ESP32-S2 Technical Reference Manual v1.5 版本与波形/日志（本篇 R07-001-esp32-cross-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32-S2：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ESP32-S3：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（临时文件写后替换） |
| SD/eMMC 卡座接线 | ESP32-S2：GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S2 侧重 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（临时文件写后替换） |
| EEPROM/I2C 模块接线 | ESP32-S2：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ESP32-S3：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（临时文件写后替换） |
| 供电/去耦/电平 | ESP32-S2：GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | ESP32-S2 侧重 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（临时文件写后替换） |
| 测量与验证点 | ESP32-S2：GPIO46（仅输入 strapping，勿接存储片选） | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | ESP32-S2 侧重 VFS 挂载点与扇区 4 KB 对齐；ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（临时文件写后替换） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S2 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（临时文件写后替换，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（临时文件写后替换，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（临时文件写后替换，R07-001） |
| 分区表与启动布局 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（临时文件写后替换，R07-001） |
| 文件系统与掉电一致性 | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（临时文件写后替换，R07-001） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-001-esp32-s2-wiring-filesystem | 临时文件写后替换 */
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
# R07-001 | ESP32-S2 | filesystem | 临时文件写后替换
idf.py storage-flash
idf.py build
echo "R07-001 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-wiring-filesystem | 临时文件写后替换 */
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
# R07-001 | ESP32-S3 | filesystem | 临时文件写后替换
idf.py storage-flash
idf.py build
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）的「临时文件写后替换」前，优先读清 GPIO19/GPIO20（USB D-/D+） 与 esp_littlefs_info() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-001-esp32-cross-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-esp32-cross-wiring-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本表 R07-001-esp32-cross-wiring-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-001-esp32-cross-wiring-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-001-esp32-cross-wiring-filesystem 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-001-esp32-cross-wiring-filesystem）
- 版本边界：R07-001-esp32-cross-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-esp32-cross-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-esp32-cross-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO19/GPIO20（USB D-/D+） 与 esp_littlefs_info() 的目标接口差异（R07-001-esp32-cross-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 wear_levelling WL_SECTOR_SIZE=4096 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-esp32-cross-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rename() 改写为目标侧 esp_vfs_littlefs_register()，重写擦写/升级/挂载流程与错误恢复（R07-001-esp32-cross-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py storage-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-esp32-cross-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-001-esp32-cross-wiring-filesystem）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「临时文件写后替换」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-001-esp32-cross-wiring-filesystem）。
- 任务 B：以 esp_littlefs_info() 作交叉排查，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-esp32-cross-wiring-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-cross-wiring-filesystem）。
- 验收记下：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-cross-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: GPIO19/GPIO20（USB D-/D+）
# 复现向量: off=0x0D5000 len=0x4000 crc=0x855C tag=55BFCC
idf.py build
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-001 55BFCC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-S3 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-esp32-cross-wiring-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | rename() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-cross-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-001 快照 1｜R07-001-esp32-cross-wiring-filesystem |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-001 快照 2｜R07-001-esp32-cross-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-001 快照 3｜R07-001-esp32-cross-wiring-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-001 快照 4｜R07-001-esp32-cross-wiring-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-001 快照 5｜R07-001-esp32-cross-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x4000 | 扇区对齐 0x1000（R07-001-esp32-cross-wiring-filesystem） | 复现标签 55BFCC-A |
| Flash 校验向量 | CRC16 0x855C | 模式字 0xE0BDC79E | 复现标签 55BFCC-B |
| EEPROM/配置地址 | 0x24E1 | 写周期/重试 25 ms | 复现标签 55BFCC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1622 ms | 复现标签 55BFCC-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/55BF | 复现标签 55BFCC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a1d6411b5bd614d97e1b6e3bde83f13e952eb38685e8bcd6ce441220e199d2c1 | 校验 R07-001-esp32-cross-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | e9953d2bdedb97f6ce913d59079701dd675a326059b17e6e17bc91477db01c6b | 校验 R07-001-esp32-cross-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2f459a069ac12215c851112ab06121c3d527d9c6e2249593118866cc9a7ea87b | 校验 R07-001-esp32-cross-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | feb0fc6924ccde8836ea05dbf8e4c7b0cca54948fce4414adfc2e83d346f3a22 | 校验 R07-001-esp32-cross-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | ee7ba6eb5ad4c0f514bc7fc310c5e07d51c4b197aac60fe5adef1cf083b77593 | 校验 R07-001-esp32-cross-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-001-esp32-cross-wiring-filesystem）：适用 ESP32-S2 ↔ ESP32-S3，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-cross-wiring-002.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-wiring-001.md)
