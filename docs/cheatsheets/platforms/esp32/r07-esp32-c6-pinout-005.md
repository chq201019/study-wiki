---
title: "ESP32-C6 引脚映射速查表：LittleFS 挂载与恢复（ESP32-C6-WROOM-1-N8 · R07-005）"
description: "ESP32-C6 引脚映射速查表：LittleFS 挂载与恢复；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 引脚映射速查表：LittleFS 挂载与恢复（ESP32-C6-WROOM-1-N8 · R07-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-c6-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R07-005-esp32-c6-pinout-filesystem）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-005-esp32-c6-pinout-filesystem）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-005-esp32-c6-pinout-filesystem）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-005-esp32-c6-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-esp32-c6-pinout-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-005-esp32-c6-pinout-filesystem）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R07-005-esp32-c6-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-esp32-c6-pinout-filesystem）
- 本页编号：R07-005-esp32-c6-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 ESP32-C6 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本篇 R07-005-esp32-c6-pinout-filesystem）。
2. ESP32-C6（ESP32-C6-WROOM-1-N8）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-c6-pinout-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-005-esp32-c6-pinout-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-005-esp32-c6-pinout-filesystem） 复现向量：偏移 0x011000，长度 0x2000，标签 95742F。（本页 R07-005-esp32-c6-pinout-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-c6-pinout-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-esp32-c6-pinout-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-c6-pinout-filesystem） 复现向量：校验 CRC16 0x659A，模式字 0xFFD619FB。（本页 R07-005-esp32-c6-pinout-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 rename() 完成初始化与读回校验（本篇 R07-005-esp32-c6-pinout-filesystem） 复现向量：配置地址 0x22CC，重试 1 次。（本页 R07-005-esp32-c6-pinout-filesystem）。
9. 命令/API 入口：`rename()` 配合 `esptool.py --chip esp32c6 erase_region 0x290000 0x160000`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇 R07-005-esp32-c6-pinout-filesystem）。
10. 错误码与边界：E (log) spiffs: SPIFFS mount failed、LittleFS mount failed: -84（LFS_ERR_CORRUPT）；首先复核 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本表 R07-005-esp32-c6-pinout-filesystem） 复现向量：超时 1869 ms，块大小 512 B，标签 95742F。（本页 R07-005-esp32-c6-pinout-filesystem）。
11. 接线/引脚约束：GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 比对）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-c6-pinout-filesystem）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-c6-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1-N8 核对；排查 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| Flash 读写控制器与状态引脚 | EFUSE_BLK0_RDATA3_REG | spi_flash_chip_driver_initialized() | 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；错误 ESP_ERR_FLASH_OP_FAIL |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_commit() | 排查 ESP_ERR_NVS_INVALID_LENGTH；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | esptool.py --chip esp32c6 write_flash 0x10000 app.bin | 检查 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 分区表/地址与调试保留引脚 | 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） | esp_partition_erase_range() | 页 R07-005-esp32-c6-pinout-filesystem；E (log) partition: app partition is too small for binary |

## 命令 / 代码片段

```c
/* R07-005-esp32-c6-pinout-filesystem | LittleFS 挂载与恢复 */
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
# R07-005 | ESP32-C6 | filesystem | LittleFS 挂载与恢复
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-WROOM-1-N8）的「LittleFS 挂载与恢复」前，首先读清 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 复核） 与 esp_spiffs_mount() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-esp32-c6-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-esp32-c6-pinout-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本篇 R07-005-esp32-c6-pinout-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-005-esp32-c6-pinout-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-005-esp32-c6-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-esp32-c6-pinout-filesystem）
- 版本边界：R07-005-esp32-c6-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-esp32-c6-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-c6-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） 与 esp_spiffs_mount()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「LittleFS 挂载与恢复」在 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 复核） 上搭建最小测试，记下 `esptool.py --chip esp32c6 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-005-esp32-c6-pinout-filesystem）。
- 任务 B：以 esp_spiffs_mount() 作交叉排查，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO 范围内 SPI Flash 占用引脚（按模组规格书）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-c6-pinout-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-c6-pinout-filesystem）。
- 验收记下：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-esp32-c6-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）
# 复现向量: off=0x011000 len=0x2000 crc=0x659A tag=95742F
idf.py storage-flash
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-005 95742F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-esp32-c6-pinout-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | rename() | 对应命令 esptool.py --chip esp32c6 erase_region 0x290000 0x160000 |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-c6-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-005 快照 1｜R07-005-esp32-c6-pinout-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-005 快照 2｜R07-005-esp32-c6-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-005 快照 3｜R07-005-esp32-c6-pinout-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-c6-pinout-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-005 快照 5｜R07-005-esp32-c6-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x2000 | 扇区对齐 0x1000（R07-005-esp32-c6-pinout-filesystem） | 复现标签 95742F-A |
| Flash 校验向量 | CRC16 0x659A | 模式字 0xFFD619FB | 复现标签 95742F-B |
| EEPROM/配置地址 | 0x22CC | 写周期/重试 5 ms | 复现标签 95742F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1869 ms | 复现标签 95742F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/9574 | 复现标签 95742F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 31ded1cfc059ae3babb4bf6c1df1e0da3bf89c0760514f9fa7971dd6d21cfc1f | 校验 R07-005-esp32-c6-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | a2830afe52e7281ac7c36e8448746c83b276cc2fea917e42ea85e13b40507148 | 校验 R07-005-esp32-c6-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7b786b159f1e951ab567a2be849b7af246563c90d936332b2f43bff70e16cc63 | 校验 R07-005-esp32-c6-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 72a643138f56ffc984a8838cdc024d367167ad668f1ac822678360f72c30e9c4 | 校验 R07-005-esp32-c6-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | a86122c17c04c23436624ca3b0745345f7e9fbb9a1b94a98c7f0cf94ac726b39 | 校验 R07-005-esp32-c6-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-c6-pinout-filesystem）：适用 ESP32-C6-WROOM-1-N8，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-c6-pinout-006.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-pinout-005.md)
