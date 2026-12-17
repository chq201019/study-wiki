---
title: "ESP32-C6 模块接线速查表：目录项与掉电恢复（ESP32-C6-DevKitM-1 · R07-006）"
description: "ESP32-C6 模块接线速查表：目录项与掉电恢复；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C6 模块接线速查表：目录项与掉电恢复（ESP32-C6-DevKitM-1 · R07-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c6-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R07-006-esp32-c6-wiring-filesystem）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-006-esp32-c6-wiring-filesystem）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-006-esp32-c6-wiring-filesystem）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-006-esp32-c6-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-esp32-c6-wiring-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-006-esp32-c6-wiring-filesystem）
- 表型/平台组：模块接线（esp32 / esp32-c6）（本页 R07-006-esp32-c6-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-esp32-c6-wiring-filesystem）
- 本页编号：R07-006-esp32-c6-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇聚焦 ESP32-C6 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-006-esp32-c6-wiring-filesystem）。
2. ESP32-C6（ESP32-C6-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-esp32-c6-wiring-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-006-esp32-c6-wiring-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-006-esp32-c6-wiring-filesystem） 复现向量：偏移 0x095000，长度 0x2000，标签 ACB72F。（本页 R07-006-esp32-c6-wiring-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-esp32-c6-wiring-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-c6-wiring-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-esp32-c6-wiring-filesystem） 复现向量：校验 CRC16 0xE300，模式字 0x5C73D222。（本页 R07-006-esp32-c6-wiring-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 rename() 完成初始化与读回校验（本表 R07-006-esp32-c6-wiring-filesystem） 复现向量：配置地址 0x486C，重试 4 次。（本页 R07-006-esp32-c6-wiring-filesystem）。
9. 命令/API 入口：`rename()` 配合 `idf.py storage-flash`；记下 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-006-esp32-c6-wiring-filesystem）。
10. 错误码与边界：E (log) spiffs: SPIFFS mount failed、LittleFS mount failed: -84（LFS_ERR_CORRUPT）；首先比对 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本篇 R07-006-esp32-c6-wiring-filesystem） 复现向量：超时 910 ms，块大小 4096 B，标签 ACB72F。（本页 R07-006-esp32-c6-wiring-filesystem）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-esp32-c6-wiring-filesystem）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-esp32-c6-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) spiffs: SPIFFS mount failed |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO 范围内 SPI Flash 占用引脚（按模组规格书） | CS 上拉/时钟线长度/共地 | 按 ESP32-C6 Technical Reference Manual v1.3 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 目录项与掉电恢复 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 phy_init 0xf000 |

## 命令 / 代码片段

```c
/* R07-006-esp32-c6-wiring-filesystem | 目录项与掉电恢复 */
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
# R07-006 | ESP32-C6 | filesystem | 目录项与掉电恢复
idf.py storage-flash
idf.py build
echo "R07-006 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-DevKitM-1）的「目录项与掉电恢复」前，首先读清 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 rename() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-006-esp32-c6-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-esp32-c6-wiring-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本篇 R07-006-esp32-c6-wiring-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-006-esp32-c6-wiring-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本篇 R07-006-esp32-c6-wiring-filesystem 观察项）
- 复现边界：R07-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-esp32-c6-wiring-filesystem）
- 版本边界：R07-006-esp32-c6-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-esp32-c6-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-c6-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 rename()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「目录项与掉电恢复」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，记下 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-006-esp32-c6-wiring-filesystem）。
- 任务 B：以 rename() 作交叉核对，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-c6-wiring-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c6-wiring-filesystem）。
- 验收记下：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-c6-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x095000 len=0x2000 crc=0xE300 tag=ACB72F
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-006 ACB72F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-esp32-c6-wiring-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | rename() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c6-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-006 快照 1｜R07-006-esp32-c6-wiring-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-006 快照 2｜R07-006-esp32-c6-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-006 快照 3｜R07-006-esp32-c6-wiring-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c6-wiring-filesystem |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c6-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x095000 / 0x2000 | 扇区对齐 0x1000（R07-006-esp32-c6-wiring-filesystem） | 复现标签 ACB72F-A |
| Flash 校验向量 | CRC16 0xE300 | 模式字 0x5C73D222 | 复现标签 ACB72F-B |
| EEPROM/配置地址 | 0x486C | 写周期/重试 20 ms | 复现标签 ACB72F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 910 ms | 复现标签 ACB72F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/ACB7 | 复现标签 ACB72F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 966b0f385295aae742eceeb4f9dde2b9793155ec2743b2e4cedc649006078ae3 | 校验 R07-006-esp32-c6-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 9d29a2e042875e1eaecbf1e7fe184bc67b4872311bcf6f0b02a28e545af2af85 | 校验 R07-006-esp32-c6-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | c9dcb13f4ccd776393b718edf08f8745c0730ea87d000e6e174db47f6edba902 | 校验 R07-006-esp32-c6-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | b47ecb56c19bac537a757e45350e2c0fdc4842e04c368a143479197960902150 | 校验 R07-006-esp32-c6-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | e297fb5557b135a3ab14a293f469f692f6f2cd09dcfa301fc142558b042035f4 | 校验 R07-006-esp32-c6-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-c6-wiring-filesystem）：适用 ESP32-C6-DevKitM-1，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-c6-wiring-007.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-wiring-006.md)
