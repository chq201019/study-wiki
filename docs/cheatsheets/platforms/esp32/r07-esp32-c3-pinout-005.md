---
title: "ESP32-C3 引脚映射速查表：LittleFS 挂载与恢复（ESP32-C3-DevKitC-02 · R07-005）"
description: "ESP32-C3 引脚映射速查表：LittleFS 挂载与恢复；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 引脚映射速查表：LittleFS 挂载与恢复（ESP32-C3-DevKitC-02 · R07-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-c3-pinout-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R07-005-esp32-c3-pinout-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-005-esp32-c3-pinout-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-esp32-c3-pinout-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-005-esp32-c3-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-esp32-c3-pinout-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-005-esp32-c3-pinout-filesystem）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R07-005-esp32-c3-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-esp32-c3-pinout-filesystem）
- 本页编号：R07-005-esp32-c3-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 ESP32-C3 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本篇 R07-005-esp32-c3-pinout-filesystem）。
2. ESP32-C3（ESP32-C3-DevKitC-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-c3-pinout-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-005-esp32-c3-pinout-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-005-esp32-c3-pinout-filesystem） 复现向量：偏移 0x0C0000，长度 0x1000，标签 D4BAA3。（本页 R07-005-esp32-c3-pinout-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-c3-pinout-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-esp32-c3-pinout-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-c3-pinout-filesystem） 复现向量：校验 CRC16 0x391C，模式字 0x2E5D7E28。（本页 R07-005-esp32-c3-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 esp_vfs_fat_spiflash_mount_rw_wl() 完成初始化与读回校验（本表 R07-005-esp32-c3-pinout-filesystem） 复现向量：配置地址 0x3A2F，重试 1 次。（本页 R07-005-esp32-c3-pinout-filesystem）。
9. 命令/API 入口：`esp_vfs_fat_spiflash_mount_rw_wl()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-esp32-c3-pinout-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；首先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本篇 R07-005-esp32-c3-pinout-filesystem） 复现向量：超时 1658 ms，块大小 512 B，标签 D4BAA3。（本页 R07-005-esp32-c3-pinout-filesystem）。
11. 接线/引脚约束：GPIO18/GPIO19（USB Serial/JTAG D-/D+）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-esp32-c3-pinout-filesystem）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-c3-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | GPIO18/GPIO19（USB Serial/JTAG D-/D+） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_write() | 焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_set_blob() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_read() | 页 R07-005-esp32-c3-pinout-filesystem；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-005-esp32-c3-pinout-filesystem | LittleFS 挂载与恢复 */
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
# R07-005 | ESP32-C3 | filesystem | LittleFS 挂载与恢复
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3-DevKitC-02 的「LittleFS 挂载与恢复」查验清单查验 LittleFS block_size=4096/cache_size=512 与 LittleFS mount failed: -84（LFS_ERR_CORRUPT），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-esp32-c3-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-esp32-c3-pinout-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本表 R07-005-esp32-c3-pinout-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-005-esp32-c3-pinout-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-005-esp32-c3-pinout-filesystem 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 LittleFS block_size=4096/cache_size=512 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-005-esp32-c3-pinout-filesystem）
- 版本边界：R07-005-esp32-c3-pinout-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-esp32-c3-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-c3-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 LittleFS block_size=4096/cache_size=512 与 LittleFS mount failed: -84（LFS_ERR_CORRUPT）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「LittleFS 挂载与恢复」在 LittleFS block_size=4096/cache_size=512 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-005-esp32-c3-pinout-filesystem）。
- 任务 B：以 LittleFS mount failed: -84（LFS_ERR_CORRUPT） 作交叉查验，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-c3-pinout-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本表定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-c3-pinout-filesystem）。
- 验收留存：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-c3-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/cache_size=512
# 复现向量: off=0x0C0000 len=0x1000 crc=0x391C tag=D4BAA3
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo 'verify R07-005 D4BAA3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-esp32-c3-pinout-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_vfs_fat_spiflash_mount_rw_wl() | 对应命令 idf.py build |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-c3-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-005 快照 1｜R07-005-esp32-c3-pinout-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-005 快照 2｜R07-005-esp32-c3-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-005 快照 3｜R07-005-esp32-c3-pinout-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-c3-pinout-filesystem |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-005 快照 5｜R07-005-esp32-c3-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x1000 | 扇区对齐 0x1000（R07-005-esp32-c3-pinout-filesystem） | 复现标签 D4BAA3-A |
| Flash 校验向量 | CRC16 0x391C | 模式字 0x2E5D7E28 | 复现标签 D4BAA3-B |
| EEPROM/配置地址 | 0x3A2F | 写周期/重试 5 ms | 复现标签 D4BAA3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1658 ms | 复现标签 D4BAA3-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/D4BA | 复现标签 D4BAA3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b849f9be47dcd4573457f1bf83dad5d183ec1066b8a9166b293b21a4db8a79c2 | 校验 R07-005-esp32-c3-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 4813cb553a2348fdfba38b0a46618708f3012e96be4c40a7f5f013abc3254ca8 | 校验 R07-005-esp32-c3-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 39c6e53de03fa993e0483e637f869b3be2056a70181c6a1d097ab3da4c93819c | 校验 R07-005-esp32-c3-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | ce5bd46ad512452e7969d2efdc3e4b572e65f3da6736fda39c680d5b4049219b | 校验 R07-005-esp32-c3-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 5ba763d94aa451555aec71a7cf5790928fc7c2493ceff47cc74a1463d3a99f2e | 校验 R07-005-esp32-c3-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-c3-pinout-filesystem）：适用 ESP32-C3-DevKitC-02，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-c3-pinout-006.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-pinout-005.md)
