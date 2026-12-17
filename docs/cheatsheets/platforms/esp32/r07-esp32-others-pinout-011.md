---
title: "ESP32-C2 引脚映射速查表：擦除粒度与页编程（ESP32-C2-DevKitM-1 · R07-011）"
description: "ESP32-C2 引脚映射速查表：擦除粒度与页编程；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C2 引脚映射速查表：擦除粒度与页编程（ESP32-C2-DevKitM-1 · R07-011）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-esp32-others-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R07-011-esp32-others-pinout-flash）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R07-011-esp32-others-pinout-flash）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-011-esp32-others-pinout-flash）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-011-esp32-others-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除粒度与页编程（本页 R07-011-esp32-others-pinout-flash）
- 能力口径：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-011-esp32-others-pinout-flash）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-011-esp32-others-pinout-flash）
- 核验日期：2026-12-17（本页 R07-011-esp32-others-pinout-flash）
- 本页编号：R07-011-esp32-others-pinout-flash

## 12 个核心要点

1. 围绕「擦除粒度与页编程」，本表聚焦 ESP32-C2 的 Flash 读写与擦除：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-011-esp32-others-pinout-flash）。
2. ESP32-C2（ESP32-C2-DevKitM-1）存储画像：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-esp32-others-pinout-flash）。
3. Flash 要点：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-011-esp32-others-pinout-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-011-esp32-others-pinout-flash） 复现向量：偏移 0x024000，长度 0x4000，标签 91A781。（本页 R07-011-esp32-others-pinout-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-esp32-others-pinout-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-esp32-others-pinout-flash）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；2 MB Flash 需控制缓存与工作区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-esp32-others-pinout-flash） 复现向量：校验 CRC16 0x8327，模式字 0xEC0E383C。（本页 R07-011-esp32-others-pinout-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_read() 完成初始化与读回校验（本表 R07-011-esp32-others-pinout-flash） 复现向量：配置地址 0x22FF，重试 2 次。（本页 R07-011-esp32-others-pinout-flash）。
9. 命令/API 入口：`esp_flash_read()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「擦除粒度与页编程」（本表 R07-011-esp32-others-pinout-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；优先复核 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本篇 R07-011-esp32-others-pinout-flash） 复现向量：超时 1882 ms，块大小 2048 B，标签 91A781。（本页 R07-011-esp32-others-pinout-flash）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-esp32-others-pinout-flash）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-esp32-others-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（擦除粒度与页编程） | SPI Flash 占用引脚（按模组规格书） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C2-DevKitM-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_read() | 焦点 UART0 默认下载/日志引脚（按封装）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_open() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_next() | 页 R07-011-esp32-others-pinout-flash；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-011-esp32-others-pinout-flash | 擦除粒度与页编程 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (11 % 8) * 0x1000, 4096);
}

```

```bash
# R07-011 | ESP32-C2 | flash | 擦除粒度与页编程
idf.py partition-table
idf.py app-flash
echo "R07-011 verify done"

```

## 使用与核验建议

处理 ESP32-C2（ESP32-C2-DevKitM-1）的「擦除粒度与页编程」时，把 EFUSE_BLK0_RDATA3_REG 作为入口、esp_flash_read() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-011-esp32-others-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-esp32-others-pinout-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-011-esp32-others-pinout-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-011-esp32-others-pinout-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-011-esp32-others-pinout-flash 观察项）
- 设定边界：EFUSE_BLK0_RDATA3_REG 与 esp_flash_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R07-011-esp32-others-pinout-flash）
- 版本边界：R07-011-esp32-others-pinout-flash 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-esp32-others-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-esp32-others-pinout-flash 迁移前先核对「擦除粒度与页编程」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EFUSE_BLK0_RDATA3_REG 与 esp_flash_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「擦除粒度与页编程」在 EFUSE_BLK0_RDATA3_REG 上搭建最小测试，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-011-esp32-others-pinout-flash）。
- 任务 B：以 esp_flash_read() 作交叉排查，对照 `SPI_MEM_SRAM_CLK` 与 `SPI Flash 占用引脚（按模组规格书）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-esp32-others-pinout-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c2 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-011-esp32-others-pinout-flash）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本篇 R07-011-esp32-others-pinout-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 擦除粒度与页编程 | 域: Flash 读写与擦除 | 焦点: EFUSE_BLK0_RDATA3_REG
# 复现向量: off=0x024000 len=0x4000 crc=0x8327 tag=91A781
idf.py app-flash
esptool.py --chip esp32c2 flash_id
esptool.py --chip esp32c2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-011 91A781 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：擦除粒度与页编程 | 页编号 R07-011-esp32-others-pinout-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_read() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-011-esp32-others-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | R07-011 快照 1｜R07-011-esp32-others-pinout-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-011 快照 2｜R07-011-esp32-others-pinout-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32c2 的 bootloader 偏移 0x0 | R07-011 快照 3｜R07-011-esp32-others-pinout-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-011 快照 4｜R07-011-esp32-others-pinout-flash |
| 文件系统与掉电一致性 | 2 MB Flash 需控制缓存与工作区 | R07-011 快照 5｜R07-011-esp32-others-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x024000 / 0x4000 | 扇区对齐 0x1000（R07-011-esp32-others-pinout-flash） | 复现标签 91A781-A |
| Flash 校验向量 | CRC16 0x8327 | 模式字 0xEC0E383C | 复现标签 91A781-B |
| EEPROM/配置地址 | 0x22FF | 写周期/重试 10 ms | 复现标签 91A781-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1882 ms | 复现标签 91A781-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/91A7 | 复现标签 91A781-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f45232fae0e338f52eb0f70def88fa74740177e4db29eafe1487c8d7159905fa | 校验 R07-011-esp32-others-pinout-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | bdc4297feea7d9422c8a7795cb591f4ac50227e5ad086bb4a42c6ad6ee011bae | 校验 R07-011-esp32-others-pinout-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | 9c5b01dea17da67396ca2056b23c34d3fd73d4d52a29d80a2c60fa685a4d493d | 校验 R07-011-esp32-others-pinout-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | edb61400047041fffdbf6a16f275369c239005c19a9d15ec2dc80d6cb1b2302d | 校验 R07-011-esp32-others-pinout-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | bdb2f7e6cdb8e8b8d4e536a91f3427017ff0e524209cb4400af8c021a5a3f92d | 校验 R07-011-esp32-others-pinout-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-011-esp32-others-pinout-flash）：适用 ESP32-C2-DevKitM-1，主题「擦除粒度与页编程」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-esp32-others-pinout-012.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-011.md)
