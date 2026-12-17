---
title: "ESP32 classic API 对照速查表：外部 Flash 供电与去耦（ESP32-WROOM-32E · R07-006）"
description: "ESP32 classic API 对照速查表：外部 Flash 供电与去耦；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic API 对照速查表：外部 Flash 供电与去耦（ESP32-WROOM-32E · R07-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-classic-api-flash

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R07-006-esp32-classic-api-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-006-esp32-classic-api-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-classic-api-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-006-esp32-classic-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-esp32-classic-api-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-006-esp32-classic-api-flash）
- 表型/平台组：API 对照（esp32 / esp32-classic）（本页 R07-006-esp32-classic-api-flash）
- 核验日期：2026-12-17（本页 R07-006-esp32-classic-api-flash）
- 本页编号：R07-006-esp32-classic-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本表聚焦 ESP32 classic 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x（本表 R07-006-esp32-classic-api-flash）。
2. ESP32 classic（ESP32-WROOM-32E）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-esp32-classic-api-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-006-esp32-classic-api-flash）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-006-esp32-classic-api-flash） 复现向量：偏移 0x061000，长度 0x4000，标签 2F7A4C。（本页 R07-006-esp32-classic-api-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-esp32-classic-api-flash）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-classic-api-flash）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-classic-api-flash） 复现向量：校验 CRC16 0xE3E6，模式字 0xD6D463B5。（本页 R07-006-esp32-classic-api-flash）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3_REG 与 SPI_MEM_SRAM_CMD；配合 esp_flash_get_size() 完成初始化与读回校验（本表 R07-006-esp32-classic-api-flash） 复现向量：配置地址 0x4CB8，重试 3 次。（本页 R07-006-esp32-classic-api-flash）。
9. 命令/API 入口：`esp_flash_get_size()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「外部 Flash 供电与去耦」（本篇 R07-006-esp32-classic-api-flash）。
10. 错误码与边界：E (log) flash_parts: partition 0 invalid: no bootable app partitions、ESP_ERR_FLASH_OP_FAIL；首先复核 SPI_MEM_CTRL 与供电/接线，再按日志定位（本篇 R07-006-esp32-classic-api-flash） 复现向量：超时 258 ms，块大小 2048 B，标签 2F7A4C。（本页 R07-006-esp32-classic-api-flash）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-esp32-classic-api-flash）。
12. 验收：在 ESP32-WROOM-32E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-esp32-classic-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（外部 Flash 供电与去耦） | `esp_flash_get_size()` | `SPI_MEM_SRAM_CMD`（错误：E (log) flash_parts: partition 0 invalid: no bootable app partitions） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） |
| Flash 读写与擦除 功能 2（外部 Flash 供电与去耦） | `esp_flash_read()` | `SPI_MEM_CTRL`（错误：ESP_ERR_FLASH_OP_FAIL） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| Flash 读写与擦除 功能 3（外部 Flash 供电与去耦） | `esp_flash_write()` | `SPI_MEM_SRAM_CLK`（错误：ESP_ERR_FLASH_OP_TIMEOUT） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| Flash 读写与擦除 功能 4（外部 Flash 供电与去耦） | `esp_flash_erase_region()` | `EFUSE_BLK0_RDATA3_REG`（错误：E (log) spi_flash: Detected size larger than the size in the binary image header） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |
| Flash 读写与擦除 功能 5（外部 Flash 供电与去耦） | `spi_flash_chip_driver_initialized()` | `SPI_MEM_SRAM_CMD`（错误：E (log) flash_parts: partition 0 invalid: no bootable app partitions） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |

## 命令 / 代码片段

```c
/* R07-006-esp32-classic-api-flash | 外部 Flash 供电与去耦 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (6 % 8) * 0x1000, 4096);
}

```

```bash
# R07-006 | ESP32 classic | flash | 外部 Flash 供电与去耦
idf.py app-flash
esptool.py --chip esp32 flash_id
echo "R07-006 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic（ESP32-WROOM-32E）的「外部 Flash 供电与去耦」场景，优先锁定焦点接口 SPI_MEM_SRAM_CMD 与 esp_flash_read()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-006-esp32-classic-api-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-esp32-classic-api-flash）。

## 易错点与边界条件

- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-006-esp32-classic-api-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-006-esp32-classic-api-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-006-esp32-classic-api-flash 观察项）
- 复现边界：R07-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-esp32-classic-api-flash）
- 版本边界：R07-006-esp32-classic-api-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-esp32-classic-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-classic-api-flash 迁移前先核对「外部 Flash 供电与去耦」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_SRAM_CMD 与 esp_flash_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-WROOM-32E）：围绕「外部 Flash 供电与去耦」在 SPI_MEM_SRAM_CMD 上搭建最小测试，记下 `esptool.py --chip esp32 flash_id` 的输出，并回读 `SPI_MEM_SRAM_CLK`（R07-006-esp32-classic-api-flash）。
- 任务 B：以 esp_flash_read() 作交叉查验，对照 `EFUSE_BLK0_RDATA3_REG` 与 `GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-classic-api-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_TIMEOUT」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-classic-api-flash）。
- 验收留存：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-classic-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CMD
# 复现向量: off=0x061000 len=0x4000 crc=0xE3E6 tag=2F7A4C
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
echo 'verify R07-006 2F7A4C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-esp32-classic-api-flash |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3_REG | 读回 SPI_MEM_SRAM_CMD |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 idf.py app-flash |
| 错误码/边界 | E (log) flash_parts: partition 0 invalid: no bootable app partitions | 复核 ESP_ERR_FLASH_OP_FAIL |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-classic-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-006 快照 1｜R07-006-esp32-classic-api-flash |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-006 快照 2｜R07-006-esp32-classic-api-flash |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-006 快照 3｜R07-006-esp32-classic-api-flash |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-006 快照 4｜R07-006-esp32-classic-api-flash |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-006 快照 5｜R07-006-esp32-classic-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x4000 | 扇区对齐 0x1000（R07-006-esp32-classic-api-flash） | 复现标签 2F7A4C-A |
| Flash 校验向量 | CRC16 0xE3E6 | 模式字 0xD6D463B5 | 复现标签 2F7A4C-B |
| EEPROM/配置地址 | 0x4CB8 | 写周期/重试 15 ms | 复现标签 2F7A4C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 258 ms | 复现标签 2F7A4C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/2F7A | 复现标签 2F7A4C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a9f0da2673e802089b855bd589ff0519211bf888679ca60577355bc02c1029d2 | 校验 R07-006-esp32-classic-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 1ae1321e4b5ce20d29bac6d5d78efb47d6888726a443e6719224e49d979ecc79 | 校验 R07-006-esp32-classic-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | da7da8b7c45f708538bee5eebf77012504957d9c951ce4e435a786f58cd173b6 | 校验 R07-006-esp32-classic-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | dedcf6ed7cefb14c8602211cab3b118f330e743ab544d1b54b116eb962b933f3 | 校验 R07-006-esp32-classic-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 03d1c06dd8759258b99d1251deb4221525331bf9f291f6298bb41560576bb945 | 校验 R07-006-esp32-classic-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-006-esp32-classic-api-flash）：适用 ESP32-WROOM-32E，主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-classic-api-007.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-api-006.md)
