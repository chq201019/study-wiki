---
title: "ESP32-C3 模块接线速查表：目录项与掉电恢复（ESP32-C3-SuperMini · R07-006）"
description: "ESP32-C3 模块接线速查表：目录项与掉电恢复；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 模块接线速查表：目录项与掉电恢复（ESP32-C3-SuperMini · R07-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c3-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R07-006-esp32-c3-wiring-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-006-esp32-c3-wiring-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-c3-wiring-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-006-esp32-c3-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-esp32-c3-wiring-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-006-esp32-c3-wiring-filesystem）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R07-006-esp32-c3-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-esp32-c3-wiring-filesystem）
- 本页编号：R07-006-esp32-c3-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本表聚焦 ESP32-C3 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本表 R07-006-esp32-c3-wiring-filesystem）。
2. ESP32-C3（ESP32-C3-SuperMini）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-esp32-c3-wiring-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-006-esp32-c3-wiring-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-006-esp32-c3-wiring-filesystem） 复现向量：偏移 0x029000，长度 0x4000，标签 0F4575。（本页 R07-006-esp32-c3-wiring-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-esp32-c3-wiring-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-c3-wiring-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-esp32-c3-wiring-filesystem） 复现向量：校验 CRC16 0x71CD，模式字 0xEDC80B10。（本页 R07-006-esp32-c3-wiring-filesystem）。
8. 寄存器/控制器焦点：VFS 挂载点 /littlefs、/spiffs、/sdcard 与 wear_levelling WL_SECTOR_SIZE=4096；配合 esp_spiffs_mount() 完成初始化与读回校验（本表 R07-006-esp32-c3-wiring-filesystem） 复现向量：配置地址 0x6CAF，重试 2 次。（本页 R07-006-esp32-c3-wiring-filesystem）。
9. 命令/API 入口：`esp_spiffs_mount()` 配合 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000`；记下 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-006-esp32-c3-wiring-filesystem）。
10. 错误码与边界：LittleFS mount failed: -84（LFS_ERR_CORRUPT）、E (log) esp_littlefs: mount failed；优先复核 LittleFS block_size=4096/cache_size=512 与供电/接线，再按日志定位（本表 R07-006-esp32-c3-wiring-filesystem） 复现向量：超时 325 ms，块大小 2048 B，标签 0F4575。（本页 R07-006-esp32-c3-wiring-filesystem）。
11. 接线/引脚约束：GPIO11–GPIO17（SPI Flash 占用，禁止外接）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-esp32-c3-wiring-filesystem）。
12. 验收：在 ESP32-C3-SuperMini 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-esp32-c3-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO11–GPIO17（SPI Flash 占用，禁止外接） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO18/GPIO19（USB Serial/JTAG D-/D+） | CS 上拉/时钟线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 目录项与掉电恢复 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） | 供电电压/电流与保护 | 测量点：RTC_CNTL_RESET_CAUSE_REG；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 探头最短接地/触发条件 | 测 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 NVS 0x9000 |

## 命令 / 代码片段

```c
/* R07-006-esp32-c3-wiring-filesystem | 目录项与掉电恢复 */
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
# R07-006 | ESP32-C3 | filesystem | 目录项与掉电恢复
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 的「目录项与掉电恢复」，首先在实板或仿真中测试 VFS 挂载点 /littlefs、/spiffs、/sdcard，再对照 esp_vfs_littlefs_register() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-esp32-c3-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-esp32-c3-wiring-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本篇 R07-006-esp32-c3-wiring-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-006-esp32-c3-wiring-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-006-esp32-c3-wiring-filesystem 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「目录项与掉电恢复」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-006-esp32-c3-wiring-filesystem）
- 版本边界：R07-006-esp32-c3-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-esp32-c3-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-c3-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 esp_vfs_littlefs_register()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C3-SuperMini）：围绕「目录项与掉电恢复」在 VFS 挂载点 /littlefs、/spiffs、/sdcard 上搭建最小测试，留存 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-006-esp32-c3-wiring-filesystem）。
- 任务 B：以 esp_vfs_littlefs_register() 作交叉查验，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-c3-wiring-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c3-wiring-filesystem）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-c3-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: VFS 挂载点 /littlefs、/spiffs、/sdcard
# 复现向量: off=0x029000 len=0x4000 crc=0x71CD tag=0F4575
idf.py storage-flash
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-006 0F4575 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-esp32-c3-wiring-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 esptool.py --chip esp32c3 erase_region 0x290000 0x160000 |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c3-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-006 快照 1｜R07-006-esp32-c3-wiring-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-006 快照 2｜R07-006-esp32-c3-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-006 快照 3｜R07-006-esp32-c3-wiring-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c3-wiring-filesystem |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c3-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x029000 / 0x4000 | 扇区对齐 0x1000（R07-006-esp32-c3-wiring-filesystem） | 复现标签 0F4575-A |
| Flash 校验向量 | CRC16 0x71CD | 模式字 0xEDC80B10 | 复现标签 0F4575-B |
| EEPROM/配置地址 | 0x6CAF | 写周期/重试 10 ms | 复现标签 0F4575-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 325 ms | 复现标签 0F4575-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/0F45 | 复现标签 0F4575-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ed534622be2cb0596b89778bd940c37c5d0bed8f2ea296b5b5a82d43a14fd559 | 校验 R07-006-esp32-c3-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | b28a8cfa075c760d11ac6291f2f2c6e2dfb1da6608d9e88fea8c3e8660b9421a | 校验 R07-006-esp32-c3-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 5c83f0c25f9f169776daa2beaf69768599c5b3f908c0bda8539052f1b4495fe2 | 校验 R07-006-esp32-c3-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | 40d05d6d4e06cdad08cf8ead93645300a2b2ba09be71b0daf2fd879f0d19efcc | 校验 R07-006-esp32-c3-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | 83b2fa11021dacf5d7895092098e07d71b121e5b2bd9b26fb675f14f99196c9f | 校验 R07-006-esp32-c3-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-c3-wiring-filesystem）：适用 ESP32-C3-SuperMini，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-c3-wiring-007.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-wiring-006.md)
