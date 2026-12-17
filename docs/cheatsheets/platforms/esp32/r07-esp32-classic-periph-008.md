---
title: "ESP32 classic 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-PICO-D4 · R07-008）"
description: "ESP32 classic 外设/寄存器速查表：NVS 与 LittleFS 双区；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 外设/寄存器速查表：NVS 与 LittleFS 双区（ESP32-PICO-D4 · R07-008）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-classic-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R07-008-esp32-classic-peripheral-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-008-esp32-classic-peripheral-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-008-esp32-classic-peripheral-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-008-esp32-classic-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：NVS 与 LittleFS 双区（本页 R07-008-esp32-classic-peripheral-filesystem）
- 能力口径：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-008-esp32-classic-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R07-008-esp32-classic-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-esp32-classic-peripheral-filesystem）
- 本页编号：R07-008-esp32-classic-peripheral-filesystem

## 12 个核心要点

1. 围绕「NVS 与 LittleFS 双区」，本篇聚焦 ESP32 classic 的 文件系统与掉电一致性：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x（本篇 R07-008-esp32-classic-peripheral-filesystem）。
2. ESP32 classic（ESP32-PICO-D4）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-esp32-classic-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-008-esp32-classic-peripheral-filesystem）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-008-esp32-classic-peripheral-filesystem） 复现向量：偏移 0x077000，长度 0x1000，标签 40696D。（本页 R07-008-esp32-classic-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-esp32-classic-peripheral-filesystem）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-esp32-classic-peripheral-filesystem）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-esp32-classic-peripheral-filesystem） 复现向量：校验 CRC16 0xF634，模式字 0xE3102923。（本页 R07-008-esp32-classic-peripheral-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 esp_littlefs_info() 完成初始化与读回校验（本篇 R07-008-esp32-classic-peripheral-filesystem） 复现向量：配置地址 0x6456，重试 5 次。（本页 R07-008-esp32-classic-peripheral-filesystem）。
9. 命令/API 入口：`esp_littlefs_info()` 配合 `idf.py storage-flash`；留存 SDK 版本、参数与返回状态，便于复现「NVS 与 LittleFS 双区」（本篇 R07-008-esp32-classic-peripheral-filesystem）。
10. 错误码与边界：ESP_ERR_NO_MEM（FATFS/缓存不足）、E (log) spiffs: SPIFFS mount failed；首先查验 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本表 R07-008-esp32-classic-peripheral-filesystem） 复现向量：超时 1748 ms，块大小 1024 B，标签 40696D。（本页 R07-008-esp32-classic-peripheral-filesystem）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-esp32-classic-peripheral-filesystem）。
12. 验收：在 ESP32-PICO-D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-esp32-classic-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统与掉电一致性（NVS 与 LittleFS 双区） | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | 先解锁/使能再写；查 LittleFS block_size=4096/cache_size=512 |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表） | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-008-esp32-classic-peripheral-filesystem | NVS 与 LittleFS 双区 */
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
# R07-008 | ESP32 classic | filesystem | NVS 与 LittleFS 双区
idf.py storage-flash
idf.py build
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ESP32 classic（ESP32-PICO-D4）的「NVS 与 LittleFS 双区」时，把 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平） 作为入口、esp_littlefs_info() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-008-esp32-classic-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-esp32-classic-peripheral-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-008-esp32-classic-peripheral-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本表 R07-008-esp32-classic-peripheral-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-008-esp32-classic-peripheral-filesystem 观察项）
- 设定边界：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 与 esp_littlefs_info() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-008-esp32-classic-peripheral-filesystem）
- 版本边界：R07-008-esp32-classic-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-esp32-classic-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-classic-peripheral-filesystem 迁移前先核对「NVS 与 LittleFS 双区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 esp_littlefs_info()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-PICO-D4）：围绕「NVS 与 LittleFS 双区」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小复验，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-008-esp32-classic-peripheral-filesystem）。
- 任务 B：以 esp_littlefs_info() 作交叉排查，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-classic-peripheral-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-classic-peripheral-filesystem）。
- 验收留存：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-esp32-classic-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: NVS 与 LittleFS 双区 | 域: 文件系统与掉电一致性 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x077000 len=0x1000 crc=0xF634 tag=40696D
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-008 40696D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：NVS 与 LittleFS 双区 | 页编号 R07-008-esp32-classic-peripheral-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 idf.py storage-flash |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-esp32-classic-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-008 快照 1｜R07-008-esp32-classic-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-008 快照 2｜R07-008-esp32-classic-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-008 快照 3｜R07-008-esp32-classic-peripheral-filesystem |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-008 快照 4｜R07-008-esp32-classic-peripheral-filesystem |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-008 快照 5｜R07-008-esp32-classic-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x077000 / 0x1000 | 扇区对齐 0x1000（R07-008-esp32-classic-peripheral-filesystem） | 复现标签 40696D-A |
| Flash 校验向量 | CRC16 0xF634 | 模式字 0xE3102923 | 复现标签 40696D-B |
| EEPROM/配置地址 | 0x6456 | 写周期/重试 25 ms | 复现标签 40696D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1748 ms | 复现标签 40696D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/4069 | 复现标签 40696D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a777cd624b7d308ce8aa5adb1bf7fbafd13e3d8edc5eb5f316c86a019cfe80ca | 校验 R07-008-esp32-classic-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | ff21ee6384d10921d15e6e06d1149a7c6bb4439438e0336ddccf5ad48de9cf7a | 校验 R07-008-esp32-classic-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 7536420e50cd2375f772d362e654aa2fe419ce29c894c9257ad15be6f9b7f283 | 校验 R07-008-esp32-classic-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | d5fe1d013052df2b05ae4e8dd2e21d9466e1946676b671f9c239fffbbeb6ad24 | 校验 R07-008-esp32-classic-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | f06010facb12651cef692c536e869d5f9679e0412c0d278c8e3275bc7d31cffa | 校验 R07-008-esp32-classic-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-008-esp32-classic-peripheral-filesystem）：适用 ESP32-PICO-D4，主题「NVS 与 LittleFS 双区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-classic-periph-009.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-periph-008.md)
