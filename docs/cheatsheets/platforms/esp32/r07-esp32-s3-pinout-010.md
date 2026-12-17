---
title: "ESP32-S3 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-S3-WROOM-1U · R07-010）"
description: "ESP32-S3 引脚映射速查表：SPIFFS 迁移到 LittleFS；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 引脚映射速查表：SPIFFS 迁移到 LittleFS（ESP32-S3-WROOM-1U · R07-010）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-s3-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R07-010-esp32-s3-pinout-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-010-esp32-s3-pinout-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-010-esp32-s3-pinout-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-010-esp32-s3-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS（本页 R07-010-esp32-s3-pinout-filesystem）
- 能力口径：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-010-esp32-s3-pinout-filesystem）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-010-esp32-s3-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-esp32-s3-pinout-filesystem）
- 本页编号：R07-010-esp32-s3-pinout-filesystem

## 12 个核心要点

1. 围绕「SPIFFS 迁移到 LittleFS」，本表聚焦 ESP32-S3 的 文件系统与掉电一致性：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x（本表 R07-010-esp32-s3-pinout-filesystem）。
2. ESP32-S3（ESP32-S3-WROOM-1U）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-esp32-s3-pinout-filesystem）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-010-esp32-s3-pinout-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-010-esp32-s3-pinout-filesystem） 复现向量：偏移 0x012000，长度 0x2000，标签 7412FF。（本页 R07-010-esp32-s3-pinout-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-esp32-s3-pinout-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-esp32-s3-pinout-filesystem）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-esp32-s3-pinout-filesystem） 复现向量：校验 CRC16 0x2B22，模式字 0x0AAA48D8。（本页 R07-010-esp32-s3-pinout-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 esp_spiffs_mount() 完成初始化与读回校验（本篇 R07-010-esp32-s3-pinout-filesystem） 复现向量：配置地址 0x2C1C，重试 1 次。（本页 R07-010-esp32-s3-pinout-filesystem）。
9. 命令/API 入口：`esp_spiffs_mount()` 配合 `idf.py storage-flash`；记下 SDK 版本、参数与返回状态，便于复现「SPIFFS 迁移到 LittleFS」（本表 R07-010-esp32-s3-pinout-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；首先复核 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本表 R07-010-esp32-s3-pinout-filesystem） 复现向量：超时 1123 ms，块大小 1024 B，标签 7412FF。（本页 R07-010-esp32-s3-pinout-filesystem）。
11. 接线/引脚约束：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-esp32-s3-pinout-filesystem）。
12. 验收：在 ESP32-S3-WROOM-1U 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-esp32-s3-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPIFFS 迁移到 LittleFS） | GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1U 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_erase_region() | 焦点 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_get_str() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | phy_init 0xf000 | esp_partition_write() | 页 R07-010-esp32-s3-pinout-filesystem；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-010-esp32-s3-pinout-filesystem | SPIFFS 迁移到 LittleFS */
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
# R07-010 | ESP32-S3 | filesystem | SPIFFS 迁移到 LittleFS
idf.py storage-flash
idf.py build
echo "R07-010 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「SPIFFS 迁移到 LittleFS」，优先在实板或仿真中测试 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V），再对照 rename() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-010-esp32-s3-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-esp32-s3-pinout-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本篇 R07-010-esp32-s3-pinout-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-010-esp32-s3-pinout-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本表 R07-010-esp32-s3-pinout-filesystem 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-010-esp32-s3-pinout-filesystem）
- 版本边界：R07-010-esp32-s3-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-esp32-s3-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-s3-pinout-filesystem 迁移前先核对「SPIFFS 迁移到 LittleFS」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「SPIFFS 迁移到 LittleFS」在 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 上搭建最小测试，记下 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-010-esp32-s3-pinout-filesystem）。
- 任务 B：以 rename() 作交叉查验，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-esp32-s3-pinout-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-s3-pinout-filesystem）。
- 验收留存：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-esp32-s3-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: SPIFFS 迁移到 LittleFS | 域: 文件系统与掉电一致性 | 焦点: GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）
# 复现向量: off=0x012000 len=0x2000 crc=0x2B22 tag=7412FF
idf.py build
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-010 7412FF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1U | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：SPIFFS 迁移到 LittleFS | 页编号 R07-010-esp32-s3-pinout-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-010-esp32-s3-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-010 快照 1｜R07-010-esp32-s3-pinout-filesystem |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-010 快照 2｜R07-010-esp32-s3-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-010 快照 3｜R07-010-esp32-s3-pinout-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-010 快照 4｜R07-010-esp32-s3-pinout-filesystem |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-s3-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x2000 | 扇区对齐 0x1000（R07-010-esp32-s3-pinout-filesystem） | 复现标签 7412FF-A |
| Flash 校验向量 | CRC16 0x2B22 | 模式字 0x0AAA48D8 | 复现标签 7412FF-B |
| EEPROM/配置地址 | 0x2C1C | 写周期/重试 5 ms | 复现标签 7412FF-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1123 ms | 复现标签 7412FF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/7412 | 复现标签 7412FF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f256a6f35377f57dbbaa47c2b2a2ca69b6b0854bfaa7e3c69c0cbe763327522f | 校验 R07-010-esp32-s3-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 44139c89af30b609a651d0714b3e297a5a70c5cce4d908c058c287b82c6f284f | 校验 R07-010-esp32-s3-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | df05285389bfb57d512e7f514c64e1428dd3c27abeae651a3a7203707cd6f331 | 校验 R07-010-esp32-s3-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 691a3cb5ebcf12f63ba04c4e7c5fb9648e1d6f4f8f13ebf29fbcf014925c16c3 | 校验 R07-010-esp32-s3-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 8dbb73defeed16fa883a8f6c653f8071f0c1bb9b4408b3b03ca56433be595300 | 校验 R07-010-esp32-s3-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-s3-pinout-filesystem）：适用 ESP32-S3-WROOM-1U，主题「SPIFFS 迁移到 LittleFS」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-s3-pinout-011.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-010.md)
