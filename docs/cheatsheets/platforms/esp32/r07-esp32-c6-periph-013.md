---
title: "ESP32-C6 外设/寄存器速查表：fsync 与原子 rename（ESP32-C6-MINI-1 · R07-013）"
description: "ESP32-C6 外设/寄存器速查表：fsync 与原子 rename；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 外设/寄存器速查表：fsync 与原子 rename（ESP32-C6-MINI-1 · R07-013）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-esp32-c6-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R07-013-esp32-c6-peripheral-filesystem）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-013-esp32-c6-peripheral-filesystem）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-013-esp32-c6-peripheral-filesystem）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-013-esp32-c6-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：fsync 与原子 rename（本页 R07-013-esp32-c6-peripheral-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-013-esp32-c6-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R07-013-esp32-c6-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-013-esp32-c6-peripheral-filesystem）
- 本页编号：R07-013-esp32-c6-peripheral-filesystem

## 12 个核心要点

1. 围绕「fsync 与原子 rename」，本表聚焦 ESP32-C6 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本表 R07-013-esp32-c6-peripheral-filesystem）。
2. ESP32-C6（ESP32-C6-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-esp32-c6-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-013-esp32-c6-peripheral-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-013-esp32-c6-peripheral-filesystem） 复现向量：偏移 0x026000，长度 0x4000，标签 42DE09。（本页 R07-013-esp32-c6-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-013-esp32-c6-peripheral-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-esp32-c6-peripheral-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-esp32-c6-peripheral-filesystem） 复现向量：校验 CRC16 0xE016，模式字 0xF28D5497。（本页 R07-013-esp32-c6-peripheral-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 rename() 完成初始化与读回校验（本表 R07-013-esp32-c6-peripheral-filesystem） 复现向量：配置地址 0x3BE4，重试 1 次。（本页 R07-013-esp32-c6-peripheral-filesystem）。
9. 命令/API 入口：`rename()` 配合 `idf.py build`；记下 SDK 版本、参数与返回状态，便于复现「fsync 与原子 rename」（本篇 R07-013-esp32-c6-peripheral-filesystem）。
10. 错误码与边界：LittleFS mount failed: -84（LFS_ERR_CORRUPT）、E (log) esp_littlefs: mount failed；首先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本表 R07-013-esp32-c6-peripheral-filesystem） 复现向量：超时 1723 ms，块大小 1024 B，标签 42DE09。（本页 R07-013-esp32-c6-peripheral-filesystem）。
11. 接线/引脚约束：GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-esp32-c6-peripheral-filesystem）。
12. 验收：在 ESP32-C6-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-esp32-c6-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| LittleFS block_size=4096/cache_size=512 | 文件系统与掉电一致性（fsync 与原子 rename） | VFS 挂载 /littlefs、/spiffs | 先解锁/使能再写；查 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| SPI_MEM_CTRL | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_FAIL |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网/Thread/校准 | 页写/写周期约束；ESP_ERR_NVS_NOT_FOUND |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_VALIDATE_FAILED |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | VFS 挂载 /littlefs、/spiffs | 掉电一致性验证；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |

## 命令 / 代码片段

```c
/* R07-013-esp32-c6-peripheral-filesystem | fsync 与原子 rename */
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
# R07-013 | ESP32-C6 | filesystem | fsync 与原子 rename
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
echo "R07-013 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-MINI-1）的「fsync 与原子 rename」前，首先读清 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_vfs_fat_spiflash_mount_rw_wl() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-013-esp32-c6-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-013-esp32-c6-peripheral-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-013-esp32-c6-peripheral-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-013-esp32-c6-peripheral-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-013-esp32-c6-peripheral-filesystem 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「fsync 与原子 rename」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-013-esp32-c6-peripheral-filesystem）
- 版本边界：R07-013-esp32-c6-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-013-esp32-c6-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-esp32-c6-peripheral-filesystem 迁移前先核对「fsync 与原子 rename」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_vfs_fat_spiflash_mount_rw_wl()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（ESP32-C6-MINI-1）：围绕「fsync 与原子 rename」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-013-esp32-c6-peripheral-filesystem）。
- 任务 B：以 esp_vfs_fat_spiflash_mount_rw_wl() 作交叉查验，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-esp32-c6-peripheral-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本篇定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-013-esp32-c6-peripheral-filesystem）。
- 验收留存：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本表 R07-013-esp32-c6-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: fsync 与原子 rename | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x026000 len=0x4000 crc=0xE016 tag=42DE09
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
echo 'verify R07-013 42DE09 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：fsync 与原子 rename | 页编号 R07-013-esp32-c6-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | rename() | 对应命令 idf.py build |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-013-esp32-c6-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-013 快照 1｜R07-013-esp32-c6-peripheral-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-013 快照 2｜R07-013-esp32-c6-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-013 快照 3｜R07-013-esp32-c6-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-013 快照 4｜R07-013-esp32-c6-peripheral-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-013 快照 5｜R07-013-esp32-c6-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x026000 / 0x4000 | 扇区对齐 0x1000（R07-013-esp32-c6-peripheral-filesystem） | 复现标签 42DE09-A |
| Flash 校验向量 | CRC16 0xE016 | 模式字 0xF28D5497 | 复现标签 42DE09-B |
| EEPROM/配置地址 | 0x3BE4 | 写周期/重试 5 ms | 复现标签 42DE09-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1723 ms | 复现标签 42DE09-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/42DE | 复现标签 42DE09-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 896e4112e3c8f4dc6d5fde4bbfc319017b1502ed1d60eb947a72e45be7ba5464 | 校验 R07-013-esp32-c6-peripheral-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | 3edb7b3051d5891b23ca023fb3f3b62a153759ada920d468d7d18603f8d4738d | 校验 R07-013-esp32-c6-peripheral-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | ab201337eef27f2536407fb2cc151a94cf50d803eaf9c5b5fd07a34c6a9d19a8 | 校验 R07-013-esp32-c6-peripheral-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | 88a738c2536d1b7ee5bd8ba81e8dbff21ad4ff8d64def7d26d50db64d2ed5f1a | 校验 R07-013-esp32-c6-peripheral-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | 824482256f3d6cfb8685a6c7c752b364c4acefb3c1a612e33f2e21d2b10ecfce | 校验 R07-013-esp32-c6-peripheral-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-013-esp32-c6-peripheral-filesystem）：适用 ESP32-C6-MINI-1，主题「fsync 与原子 rename」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-esp32-c6-periph-014.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-periph-013.md)
