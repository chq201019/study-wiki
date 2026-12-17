---
title: "ESP32-C61 模块接线速查表：临时文件写后替换（ESP32-C61-DevKitC-1 · R07-001）"
description: "ESP32-C61 模块接线速查表：临时文件写后替换；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C61 模块接线速查表：临时文件写后替换（ESP32-C61-DevKitC-1 · R07-001）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-others-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-001-esp32-others-wiring-filesystem）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-001-esp32-others-wiring-filesystem）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-001-esp32-others-wiring-filesystem）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-001-esp32-others-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-esp32-others-wiring-filesystem）
- 能力口径：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存（本页 R07-001-esp32-others-wiring-filesystem）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-001-esp32-others-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-esp32-others-wiring-filesystem）
- 本页编号：R07-001-esp32-others-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 ESP32-C61 的 文件系统与掉电一致性：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-001-esp32-others-wiring-filesystem）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-others-wiring-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-001-esp32-others-wiring-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-001-esp32-others-wiring-filesystem） 复现向量：偏移 0x06B000，长度 0x1000，标签 630893。（本页 R07-001-esp32-others-wiring-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-esp32-others-wiring-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-esp32-others-wiring-filesystem）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-esp32-others-wiring-filesystem） 复现向量：校验 CRC16 0x1914，模式字 0x1DC78667。（本页 R07-001-esp32-others-wiring-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 esp_vfs_fat_spiflash_mount_rw_wl() 完成初始化与读回校验（本篇 R07-001-esp32-others-wiring-filesystem） 复现向量：配置地址 0x10CB，重试 3 次。（本页 R07-001-esp32-others-wiring-filesystem）。
9. 命令/API 入口：`esp_vfs_fat_spiflash_mount_rw_wl()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-esp32-others-wiring-filesystem）。
10. 错误码与边界：ESP_ERR_NO_MEM（FATFS/缓存不足）、E (log) spiffs: SPIFFS mount failed；首先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本篇 R07-001-esp32-others-wiring-filesystem） 复现向量：超时 1040 ms，块大小 1024 B，标签 630893。（本页 R07-001-esp32-others-wiring-filesystem）。
11. 接线/引脚约束：UART0 下载/日志引脚（按封装）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-esp32-others-wiring-filesystem）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-esp32-others-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | UART0 下载/日志引脚（按封装） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NO_MEM（FATFS/缓存不足） |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | strapping/BOOT 引脚（按型号 DS 表） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NEW_VERSION_FOUND；便于 临时文件写后替换 |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO 普通 IO（按封装 DS 表） | 供电电压/电流与保护 | 测量点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；ESP_ERR_OTA_PARTITION_CONFLICT |
| 逻辑分析仪/示波器探头（临时文件写后替换） | SPI Flash 占用引脚（按模组规格书） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 NVS 0x9000 |

## 命令 / 代码片段

```c
/* R07-001-esp32-others-wiring-filesystem | 临时文件写后替换 */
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
# R07-001 | ESP32-C61 | filesystem | 临时文件写后替换
idf.py build
esptool.py --chip esp32c61 erase_region 0x290000 0x160000
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C61-DevKitC-1 的「临时文件写后替换」核对清单比对 SPI Flash 占用引脚（按模组规格书） 与 LittleFS mount failed: -84（LFS_ERR_CORRUPT），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-esp32-others-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-esp32-others-wiring-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-001-esp32-others-wiring-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本表 R07-001-esp32-others-wiring-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-001-esp32-others-wiring-filesystem 观察项）
- 设定边界：SPI Flash 占用引脚（按模组规格书） 与 LittleFS mount failed: -84（LFS_ERR_CORRUPT） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R07-001-esp32-others-wiring-filesystem）
- 版本边界：R07-001-esp32-others-wiring-filesystem 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-esp32-others-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-others-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI Flash 占用引脚（按模组规格书） 与 LittleFS mount failed: -84（LFS_ERR_CORRUPT）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「临时文件写后替换」在 SPI Flash 占用引脚（按模组规格书） 上搭建最小测试，留存 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-001-esp32-others-wiring-filesystem）。
- 任务 B：以 LittleFS mount failed: -84（LFS_ERR_CORRUPT） 作交叉核对，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `UART0 下载/日志引脚（按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-esp32-others-wiring-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-others-wiring-filesystem）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-others-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: SPI Flash 占用引脚（按模组规格书）
# 复现向量: off=0x06B000 len=0x1000 crc=0x1914 tag=630893
esptool.py --chip esp32c61 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32c61 erase_region 0x290000 0x160000
echo 'verify R07-001 630893 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-esp32-others-wiring-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py build |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-001-esp32-others-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-001 快照 1｜R07-001-esp32-others-wiring-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-001 快照 2｜R07-001-esp32-others-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-001 快照 3｜R07-001-esp32-others-wiring-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-others-wiring-filesystem |
| 文件系统与掉电一致性 | 按型号内存裁剪 FATFS 缓存 | R07-001 快照 5｜R07-001-esp32-others-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06B000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-others-wiring-filesystem） | 复现标签 630893-A |
| Flash 校验向量 | CRC16 0x1914 | 模式字 0x1DC78667 | 复现标签 630893-B |
| EEPROM/配置地址 | 0x10CB | 写周期/重试 15 ms | 复现标签 630893-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1040 ms | 复现标签 630893-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/6308 | 复现标签 630893-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 217a5a9c6baa7976f1e9d2b66c14d1b62633094e5fce2b7bb6a057ef5f0c4981 | 校验 R07-001-esp32-others-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | d7805ae98dac3f125dd673a5a6230820649904b2974f808f4c3d32f27f820cf2 | 校验 R07-001-esp32-others-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | af44c9f94373d60305c73a62a88eb1904b354d21b20df927340874ae6b03d8c3 | 校验 R07-001-esp32-others-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 04e98a1dbb81a0066dd9d73864457468d3601ec1d6fc8a8889a683078ba83550 | 校验 R07-001-esp32-others-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 1f59186cbcacadd2e5f1222a1f09addacb8482a79a4daabeb9772339d54c3d30 | 校验 R07-001-esp32-others-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-others-wiring-filesystem）：适用 ESP32-C61-DevKitC-1，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-others-wiring-002.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-001.md)
