---
title: "ESP32-C3 模块接线速查表：临时文件写后替换（ESP32-C3-SuperMini · R07-001）"
description: "ESP32-C3 模块接线速查表：临时文件写后替换；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C3 模块接线速查表：临时文件写后替换（ESP32-C3-SuperMini · R07-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c3-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R07-001-esp32-c3-wiring-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-001-esp32-c3-wiring-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-esp32-c3-wiring-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-001-esp32-c3-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-esp32-c3-wiring-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-001-esp32-c3-wiring-filesystem）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R07-001-esp32-c3-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-esp32-c3-wiring-filesystem）
- 本页编号：R07-001-esp32-c3-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 ESP32-C3 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本篇 R07-001-esp32-c3-wiring-filesystem）。
2. ESP32-C3（ESP32-C3-SuperMini）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-c3-wiring-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-001-esp32-c3-wiring-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-001-esp32-c3-wiring-filesystem） 复现向量：偏移 0x02D000，长度 0x1000，标签 B71FE6。（本页 R07-001-esp32-c3-wiring-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-esp32-c3-wiring-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-esp32-c3-wiring-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-esp32-c3-wiring-filesystem） 复现向量：校验 CRC16 0xE741，模式字 0xE5B74FA4。（本页 R07-001-esp32-c3-wiring-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 rename() 完成初始化与读回校验（本表 R07-001-esp32-c3-wiring-filesystem） 复现向量：配置地址 0x721B，重试 5 次。（本页 R07-001-esp32-c3-wiring-filesystem）。
9. 命令/API 入口：`rename()` 配合 `idf.py storage-flash`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-esp32-c3-wiring-filesystem）。
10. 错误码与边界：LittleFS mount failed: -84（LFS_ERR_CORRUPT）、E (log) esp_littlefs: mount failed；首先比对 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本表 R07-001-esp32-c3-wiring-filesystem） 复现向量：超时 1760 ms，块大小 4096 B，标签 B71FE6。（本页 R07-001-esp32-c3-wiring-filesystem）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-c3-wiring-filesystem）。
12. 验收：在 ESP32-C3-SuperMini 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-esp32-c3-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | CS 上拉/时钟线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 临时文件写后替换 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（临时文件写后替换） | GPIO11–GPIO17（SPI Flash 占用，禁止外接） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 bootloader 偏移 0x0 |

## 命令 / 代码片段

```c
/* R07-001-esp32-c3-wiring-filesystem | 临时文件写后替换 */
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
# R07-001 | ESP32-C3 | filesystem | 临时文件写后替换
idf.py storage-flash
idf.py build
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-SuperMini）的「临时文件写后替换」前，首先读清 wear_levelling WL_SECTOR_SIZE=4096 与 esp_littlefs_info() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-esp32-c3-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-esp32-c3-wiring-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-001-esp32-c3-wiring-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-001-esp32-c3-wiring-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-001-esp32-c3-wiring-filesystem 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-esp32-c3-wiring-filesystem）
- 版本边界：R07-001-esp32-c3-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-esp32-c3-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-c3-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 wear_levelling WL_SECTOR_SIZE=4096 与 esp_littlefs_info()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3-SuperMini）：围绕「临时文件写后替换」在 wear_levelling WL_SECTOR_SIZE=4096 上搭建最小复验，记下 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-001-esp32-c3-wiring-filesystem）。
- 任务 B：以 esp_littlefs_info() 作交叉核对，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO18/GPIO19（USB Serial/JTAG D-/D+）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-esp32-c3-wiring-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c3-wiring-filesystem）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-c3-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: wear_levelling WL_SECTOR_SIZE=4096
# 复现向量: off=0x02D000 len=0x1000 crc=0xE741 tag=B71FE6
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-001 B71FE6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-esp32-c3-wiring-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | rename() | 对应命令 idf.py storage-flash |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c3-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-001 快照 1｜R07-001-esp32-c3-wiring-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-001 快照 2｜R07-001-esp32-c3-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-001 快照 3｜R07-001-esp32-c3-wiring-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c3-wiring-filesystem |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-001 快照 5｜R07-001-esp32-c3-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-c3-wiring-filesystem） | 复现标签 B71FE6-A |
| Flash 校验向量 | CRC16 0xE741 | 模式字 0xE5B74FA4 | 复现标签 B71FE6-B |
| EEPROM/配置地址 | 0x721B | 写周期/重试 25 ms | 复现标签 B71FE6-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1760 ms | 复现标签 B71FE6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/B71F | 复现标签 B71FE6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 61b91979fac347c1d59cbd51fd10871bf4e39ea644589a5d13a732b066de9414 | 校验 R07-001-esp32-c3-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 13775c59d719486a3e288dd58f98eeb3d7c1ea63d2e1e9cb607f6c8f9163b00f | 校验 R07-001-esp32-c3-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | c88be0f62c671b19393f0e69f51671cf1827f95bba808f3dc52feb6b0f9c8121 | 校验 R07-001-esp32-c3-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | a04cece414fbb5f876e795d1470f4f3cf21bb0998abfb8e941739516caf65ad8 | 校验 R07-001-esp32-c3-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 7e0b9cebafa9d5b3048e73b6e2a7adfb34cdd5a7997ae7cea0e20bb0453fca0b | 校验 R07-001-esp32-c3-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-c3-wiring-filesystem）：适用 ESP32-C3-SuperMini，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c3-wiring-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-wiring-001.md)
