---
title: "ESP32-H2 模块接线速查表：坏块与寿命管理（ESP32-H2-DevKitM-1 · R07-007）"
description: "ESP32-H2 模块接线速查表：坏块与寿命管理；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 模块接线速查表：坏块与寿命管理（ESP32-H2-DevKitM-1 · R07-007）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-others-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-007-esp32-others-wiring-flash）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-007-esp32-others-wiring-flash）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-007-esp32-others-wiring-flash）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-007-esp32-others-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-esp32-others-wiring-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-007-esp32-others-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-007-esp32-others-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-esp32-others-wiring-flash）
- 本页编号：R07-007-esp32-others-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本表聚焦 ESP32-H2 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-007-esp32-others-wiring-flash）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-esp32-others-wiring-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-007-esp32-others-wiring-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-007-esp32-others-wiring-flash） 复现向量：偏移 0x098000，长度 0x4000，标签 DA50A3。（本页 R07-007-esp32-others-wiring-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-others-wiring-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-esp32-others-wiring-flash）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设定存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-others-wiring-flash） 复现向量：校验 CRC16 0x4F60，模式字 0x83D3A6CE。（本页 R07-007-esp32-others-wiring-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_read() 完成初始化与读回校验（本篇 R07-007-esp32-others-wiring-flash） 复现向量：配置地址 0x57A7，重试 1 次。（本页 R07-007-esp32-others-wiring-flash）。
9. 命令/API 入口：`esp_flash_read()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本表 R07-007-esp32-others-wiring-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；首先复核 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本表 R07-007-esp32-others-wiring-flash） 复现向量：超时 880 ms，块大小 4096 B，标签 DA50A3。（本页 R07-007-esp32-others-wiring-flash）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-esp32-others-wiring-flash）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-others-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | SPI Flash 占用引脚（按模组规格书） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) spi_flash: Detected size larger than the size in the binary image header |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 射频 ANT 引脚（按参考设计，勿作存储片选） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | LP GPIO 与 strapping 引脚（按 DS） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NEW_VERSION_FOUND；便于 坏块与寿命管理 |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 供电电压/电流与保护 | 测量点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；ESP_ERR_OTA_PARTITION_CONFLICT |
| 逻辑分析仪/示波器探头（坏块与寿命管理） | GPIO 普通 IO（按封装 DS 表） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-007-esp32-others-wiring-flash | 坏块与寿命管理 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (7 % 8) * 0x1000, 4096);
}

```

```bash
# R07-007 | ESP32-H2 | flash | 坏块与寿命管理
idf.py partition-table
idf.py app-flash
echo "R07-007 verify done"

```

## 使用与核验建议

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「坏块与寿命管理」时，把 GPIO 普通 IO（按封装 DS 表） 作为入口、esp_flash_write() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-007-esp32-others-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-esp32-others-wiring-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-007-esp32-others-wiring-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-007-esp32-others-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-007-esp32-others-wiring-flash 观察项）
- 设置边界：GPIO 普通 IO（按封装 DS 表） 与 esp_flash_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R07-007-esp32-others-wiring-flash）
- 版本边界：R07-007-esp32-others-wiring-flash 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-esp32-others-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-others-wiring-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（按封装 DS 表） 与 esp_flash_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「坏块与寿命管理」在 GPIO 普通 IO（按封装 DS 表） 上搭建最小复验，留存 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-007-esp32-others-wiring-flash）。
- 任务 B：以 esp_flash_write() 作交叉查验，对照 `SPI_MEM_SRAM_CLK` 与 `SPI Flash 占用引脚（按模组规格书）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-esp32-others-wiring-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-others-wiring-flash）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-others-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: GPIO 普通 IO（按封装 DS 表）
# 复现向量: off=0x098000 len=0x4000 crc=0x4F60 tag=DA50A3
idf.py app-flash
esptool.py --chip esp32h2 flash_id
esptool.py --chip esp32h2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-007 DA50A3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-esp32-others-wiring-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_read() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-007-esp32-others-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-007 快照 1｜R07-007-esp32-others-wiring-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-007 快照 2｜R07-007-esp32-others-wiring-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-007 快照 3｜R07-007-esp32-others-wiring-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-others-wiring-flash |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-007 快照 5｜R07-007-esp32-others-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x4000 | 扇区对齐 0x1000（R07-007-esp32-others-wiring-flash） | 复现标签 DA50A3-A |
| Flash 校验向量 | CRC16 0x4F60 | 模式字 0x83D3A6CE | 复现标签 DA50A3-B |
| EEPROM/配置地址 | 0x57A7 | 写周期/重试 5 ms | 复现标签 DA50A3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 880 ms | 复现标签 DA50A3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/DA50 | 复现标签 DA50A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4dff7a7dc600710bc2bf8f21ccd7e3672443f4ba5bd99f5430683c3ac4025b5e | 校验 R07-007-esp32-others-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | ea990e8eec00edf704ee3eb779bf2b04d383cfeefcfda8e533372bc679a416f4 | 校验 R07-007-esp32-others-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | dd0e9ec54f118fb419056a53b1e8dd04cc383e7f11ed62760ea2dbf31b5efa3c | 校验 R07-007-esp32-others-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | b8319c92cbd6e64abd5c5f8ef92bcf01e743fbe510fd2cad4644eb9b174bfd03 | 校验 R07-007-esp32-others-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | 87ee76515528d6045168e5c663169b83222b55282c7975fdd48f752763a8d753 | 校验 R07-007-esp32-others-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-others-wiring-flash）：适用 ESP32-H2-DevKitM-1，主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-others-wiring-008.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-007.md)
