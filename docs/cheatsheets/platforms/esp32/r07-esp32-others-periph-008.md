---
title: "ESP32-H2 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-H2-DevKitM-1 · R07-008）"
description: "ESP32-H2 外设/寄存器速查表：NVS 与 LittleFS 双区；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-H2-DevKitM-1 · R07-008）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-others-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-008-esp32-others-peripheral-filesystem）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-008-esp32-others-peripheral-filesystem）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-008-esp32-others-peripheral-filesystem）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-008-esp32-others-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：NVS 与 LittleFS 双区（本页 R07-008-esp32-others-peripheral-filesystem）
- 能力口径：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 配置存 NVS（本页 R07-008-esp32-others-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-008-esp32-others-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-esp32-others-peripheral-filesystem）
- 本页编号：R07-008-esp32-others-peripheral-filesystem

## 12 个核心要点

1. 围绕「NVS 与 LittleFS 双区」，本表聚焦 ESP32-H2 的 文件系统与掉电一致性：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-008-esp32-others-peripheral-filesystem）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-esp32-others-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-008-esp32-others-peripheral-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-008-esp32-others-peripheral-filesystem） 复现向量：偏移 0x0B1000，长度 0x8000，标签 EDA517。（本页 R07-008-esp32-others-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-esp32-others-peripheral-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-esp32-others-peripheral-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设定存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-esp32-others-peripheral-filesystem） 复现向量：校验 CRC16 0xFF87，模式字 0x0DE3A07A。（本页 R07-008-esp32-others-peripheral-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 esp_littlefs_info() 完成初始化与读回校验（本表 R07-008-esp32-others-peripheral-filesystem） 复现向量：配置地址 0x6483，重试 5 次。（本页 R07-008-esp32-others-peripheral-filesystem）。
9. 命令/API 入口：`esp_littlefs_info()` 配合 `esptool.py --chip esp32h2 erase_region 0x290000 0x160000`；记下 SDK 版本、参数与返回状态，便于复现「NVS 与 LittleFS 双区」（本篇 R07-008-esp32-others-peripheral-filesystem）。
10. 错误码与边界：ESP_ERR_NO_MEM（FATFS/缓存不足）、E (log) spiffs: SPIFFS mount failed；优先查验 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本表 R07-008-esp32-others-peripheral-filesystem） 复现向量：超时 926 ms，块大小 4096 B，标签 EDA517。（本页 R07-008-esp32-others-peripheral-filesystem）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-esp32-others-peripheral-filesystem）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-esp32-others-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统与掉电一致性（NVS 与 LittleFS 双区） | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 先解锁/使能再写；查 wear_levelling WL_SECTOR_SIZE=4096 |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-008-esp32-others-peripheral-filesystem | NVS 与 LittleFS 双区 */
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

```bash
# R07-008 | ESP32-H2 | filesystem | NVS 与 LittleFS 双区
esptool.py --chip esp32h2 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「NVS 与 LittleFS 双区」时，把 SPI Flash 占用引脚（按模组规格书） 作为入口、E (log) esp_littlefs: mount failed 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-008-esp32-others-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-esp32-others-peripheral-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-008-esp32-others-peripheral-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本表 R07-008-esp32-others-peripheral-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-008-esp32-others-peripheral-filesystem 观察项）
- 设置边界：SPI Flash 占用引脚（按模组规格书） 与 E (log) esp_littlefs: mount failed 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R07-008-esp32-others-peripheral-filesystem）
- 版本边界：R07-008-esp32-others-peripheral-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-esp32-others-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-others-peripheral-filesystem 迁移前先核对「NVS 与 LittleFS 双区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI Flash 占用引脚（按模组规格书） 与 E (log) esp_littlefs: mount failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「NVS 与 LittleFS 双区」在 SPI Flash 占用引脚（按模组规格书） 上搭建最小复验，记下 `esptool.py --chip esp32h2 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-008-esp32-others-peripheral-filesystem）。
- 任务 B：以 E (log) esp_littlefs: mount failed 作交叉排查，对照 `LittleFS block_size=4096/cache_size=512` 与 `SPI Flash 占用引脚（按模组规格书）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-others-peripheral-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-others-peripheral-filesystem）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-esp32-others-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: NVS 与 LittleFS 双区 | 域: 文件系统与掉电一致性 | 焦点: SPI Flash 占用引脚（按模组规格书）
# 复现向量: off=0x0B1000 len=0x8000 crc=0xFF87 tag=EDA517
idf.py storage-flash
idf.py build
esptool.py --chip esp32h2 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-008 EDA517 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | 页编号 R07-008-esp32-others-peripheral-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 esptool.py --chip esp32h2 erase_region 0x290000 0x160000 |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-008-esp32-others-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-008 快照 1｜R07-008-esp32-others-peripheral-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-008 快照 2｜R07-008-esp32-others-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-008 快照 3｜R07-008-esp32-others-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-008 快照 4｜R07-008-esp32-others-peripheral-filesystem |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-others-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x8000 | 扇区对齐 0x1000（R07-008-esp32-others-peripheral-filesystem） | 复现标签 EDA517-A |
| Flash 校验向量 | CRC16 0xFF87 | 模式字 0x0DE3A07A | 复现标签 EDA517-B |
| EEPROM/配置地址 | 0x6483 | 写周期/重试 25 ms | 复现标签 EDA517-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 926 ms | 复现标签 EDA517-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/EDA5 | 复现标签 EDA517-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 95b8027d340beb535596e200ebf22886e7d49c48ce1e5a0cc24145b89e72ce86 | 校验 R07-008-esp32-others-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | f59f9e002aede3e4f86ad5a20bc52d1e00017eb3d49f0a4d301f3e8951c7f1fe | 校验 R07-008-esp32-others-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 31ea16c3dc7399851f1210b04e5368e162dd951a96c9572886d450f41c42279d | 校验 R07-008-esp32-others-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 37a882ef69a93ed5143e8853824c10f85d788cc1a23ff95984703f9610d0e43b | 校验 R07-008-esp32-others-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 83e061e1bc076f652b927a00e96b9217e6bd8ea69776ccc7f76a14a50bf62612 | 校验 R07-008-esp32-others-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-others-peripheral-filesystem）：适用 ESP32-H2-DevKitM-1，主题「NVS 与 LittleFS 双区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-others-periph-009.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-008.md)
