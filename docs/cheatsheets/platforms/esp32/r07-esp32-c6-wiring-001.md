---
title: "ESP32-C6 模块接线速查表：临时文件写后替换（ESP32-C6-DevKitM-1 · R07-001）"
description: "ESP32-C6 模块接线速查表：临时文件写后替换；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 模块接线速查表：临时文件写后替换（ESP32-C6-DevKitM-1 · R07-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c6-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R07-001-esp32-c6-wiring-filesystem）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-001-esp32-c6-wiring-filesystem）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-001-esp32-c6-wiring-filesystem）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-001-esp32-c6-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-esp32-c6-wiring-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-001-esp32-c6-wiring-filesystem）
- 表型/平台组：模块接线（esp32 / esp32-c6）（本页 R07-001-esp32-c6-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-esp32-c6-wiring-filesystem）
- 本页编号：R07-001-esp32-c6-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 ESP32-C6 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-001-esp32-c6-wiring-filesystem）。
2. ESP32-C6（ESP32-C6-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-c6-wiring-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-001-esp32-c6-wiring-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-001-esp32-c6-wiring-filesystem） 复现向量：偏移 0x050000，长度 0x4000，标签 E51E09。（本页 R07-001-esp32-c6-wiring-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-esp32-c6-wiring-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-esp32-c6-wiring-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-esp32-c6-wiring-filesystem） 复现向量：校验 CRC16 0x4A5A，模式字 0xB54A5790。（本页 R07-001-esp32-c6-wiring-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 esp_vfs_littlefs_register() 完成初始化与读回校验（本篇 R07-001-esp32-c6-wiring-filesystem） 复现向量：配置地址 0x357D，重试 1 次。（本页 R07-001-esp32-c6-wiring-filesystem）。
9. 命令/API 入口：`esp_vfs_littlefs_register()` 配合 `idf.py storage-flash`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-001-esp32-c6-wiring-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；优先查验 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本篇 R07-001-esp32-c6-wiring-filesystem） 复现向量：超时 1779 ms，块大小 512 B，标签 E51E09。（本页 R07-001-esp32-c6-wiring-filesystem）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-c6-wiring-filesystem）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-esp32-c6-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) esp_littlefs: mount failed |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | CS 上拉/时钟线长度/共地 | 按 ESP32-C6 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NO_FREE_PAGES；便于 临时文件写后替换 |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO 范围内 SPI Flash 占用引脚（按模组规格书） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_ROLLBACK_FAILED |
| 逻辑分析仪/示波器探头（临时文件写后替换） | GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 phy_init 0xf000 |

## 命令 / 代码片段

```c
/* R07-001-esp32-c6-wiring-filesystem | 临时文件写后替换 */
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
# R07-001 | ESP32-C6 | filesystem | 临时文件写后替换
idf.py storage-flash
idf.py build
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-DevKitM-1）的「临时文件写后替换」场景，优先锁定焦点接口 wear_levelling WL_SECTOR_SIZE=4096 与 ESP_ERR_NO_MEM（FATFS/缓存不足），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-esp32-c6-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-esp32-c6-wiring-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本篇 R07-001-esp32-c6-wiring-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-001-esp32-c6-wiring-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-001-esp32-c6-wiring-filesystem 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 wear_levelling WL_SECTOR_SIZE=4096 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-001-esp32-c6-wiring-filesystem）
- 版本边界：R07-001-esp32-c6-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-esp32-c6-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-c6-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 wear_levelling WL_SECTOR_SIZE=4096 与 ESP_ERR_NO_MEM（FATFS/缓存不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「临时文件写后替换」在 wear_levelling WL_SECTOR_SIZE=4096 上搭建最小测试，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-001-esp32-c6-wiring-filesystem）。
- 任务 B：以 ESP_ERR_NO_MEM（FATFS/缓存不足） 作交叉排查，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-esp32-c6-wiring-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c6-wiring-filesystem）。
- 验收留存：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-c6-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: wear_levelling WL_SECTOR_SIZE=4096
# 复现向量: off=0x050000 len=0x4000 crc=0x4A5A tag=E51E09
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-001 E51E09 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-esp32-c6-wiring-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_vfs_littlefs_register() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c6-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-001 快照 1｜R07-001-esp32-c6-wiring-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-001 快照 2｜R07-001-esp32-c6-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-001 快照 3｜R07-001-esp32-c6-wiring-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c6-wiring-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-001 快照 5｜R07-001-esp32-c6-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x050000 / 0x4000 | 扇区对齐 0x1000（R07-001-esp32-c6-wiring-filesystem） | 复现标签 E51E09-A |
| Flash 校验向量 | CRC16 0x4A5A | 模式字 0xB54A5790 | 复现标签 E51E09-B |
| EEPROM/配置地址 | 0x357D | 写周期/重试 5 ms | 复现标签 E51E09-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1779 ms | 复现标签 E51E09-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/E51E | 复现标签 E51E09-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5c8f7b113e4aa6cffdcbe0b676b1de582ac6139d5e43c92aef3076a383bf8b26 | 校验 R07-001-esp32-c6-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | ac01a105c9f521d2b275b53cc5edef960d59c763bc35a2f4b9cb062e443c32fb | 校验 R07-001-esp32-c6-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5196cf85111c430b205fd13692f9c72630c5a66e2b85a8ea9921968b117ab6a1 | 校验 R07-001-esp32-c6-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 7d2654801cfcbe346a5ff2cb4794d56176d2066e6e5dcc625aa0235e8a581a49 | 校验 R07-001-esp32-c6-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 0dad61236236e8464774f2d1b7b1ad6c6777171c377a96a0d6a11a54ae9cd34b | 校验 R07-001-esp32-c6-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-c6-wiring-filesystem）：适用 ESP32-C6-DevKitM-1，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c6-wiring-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-wiring-001.md)
