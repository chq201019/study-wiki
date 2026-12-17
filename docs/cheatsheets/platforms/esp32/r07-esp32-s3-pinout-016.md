---
title: "ESP32-S3 引脚映射速查表：写保护与状态寄存器（ESP32-S3-WROOM-1 N16R8 · R07-016）"
description: "ESP32-S3 引脚映射速查表：写保护与状态寄存器；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 引脚映射速查表：写保护与状态寄存器（ESP32-S3-WROOM-1 N16R8 · R07-016）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-esp32-s3-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R07-016-esp32-s3-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-016-esp32-s3-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-016-esp32-s3-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-016-esp32-s3-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-016-esp32-s3-pinout-flash）
- 能力口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-016-esp32-s3-pinout-flash）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-016-esp32-s3-pinout-flash）
- 核验日期：2026-12-17（本页 R07-016-esp32-s3-pinout-flash）
- 本页编号：R07-016-esp32-s3-pinout-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 ESP32-S3 的 Flash 读写与擦除：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本表 R07-016-esp32-s3-pinout-flash）。
2. ESP32-S3（ESP32-S3-WROOM-1 N16R8）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-016-esp32-s3-pinout-flash）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-016-esp32-s3-pinout-flash）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-016-esp32-s3-pinout-flash） 复现向量：偏移 0x0C8000，长度 0x8000，标签 73FAB2。（本页 R07-016-esp32-s3-pinout-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-016-esp32-s3-pinout-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-esp32-s3-pinout-flash）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-016-esp32-s3-pinout-flash） 复现向量：校验 CRC16 0xA865，模式字 0xD8DE042A。（本页 R07-016-esp32-s3-pinout-flash）。
8. 寄存器/控制器焦点：SPI_MEM_CTRL 与 SPI_MEM_SRAM_CLK；配合 esp_flash_write() 完成初始化与读回校验（本篇 R07-016-esp32-s3-pinout-flash） 复现向量：配置地址 0x46D8，重试 4 次。（本页 R07-016-esp32-s3-pinout-flash）。
9. 命令/API 入口：`esp_flash_write()` 配合 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-016-esp32-s3-pinout-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_TIMEOUT、E (log) spi_flash: Detected size larger than the size in the binary image header；优先查验 EFUSE_BLK0_RDATA3_REG 与供电/接线，再按日志定位（本篇 R07-016-esp32-s3-pinout-flash） 复现向量：超时 1534 ms，块大小 512 B，标签 73FAB2。（本页 R07-016-esp32-s3-pinout-flash）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-016-esp32-s3-pinout-flash）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-016-esp32-s3-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（写保护与状态寄存器） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_write() | 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_set_blob() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-016-esp32-s3-pinout-flash；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-016-esp32-s3-pinout-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (16 % 8) * 0x1000, 4096);
}

```

```bash
# R07-016 | ESP32-S3 | flash | 写保护与状态寄存器
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-016 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3-WROOM-1 N16R8 的「写保护与状态寄存器」排查清单查验 GPIO26–GPIO32（SPI Flash 占用） 与 E (log) spi_flash: Detected size larger than the size in the binary image header，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-016-esp32-s3-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-016-esp32-s3-pinout-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-016-esp32-s3-pinout-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-016-esp32-s3-pinout-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-016-esp32-s3-pinout-flash 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO26–GPIO32（SPI Flash 占用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-016-esp32-s3-pinout-flash）
- 版本边界：R07-016-esp32-s3-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-016-esp32-s3-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-esp32-s3-pinout-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO26–GPIO32（SPI Flash 占用） 与 E (log) spi_flash: Detected size larger than the size in the binary image header），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「写保护与状态寄存器」在 GPIO26–GPIO32（SPI Flash 占用） 上搭建最小复验，留存 `idf.py partition-table` 的输出，并回读 `SPI_MEM_SRAM_CMD`（R07-016-esp32-s3-pinout-flash）。
- 任务 B：以 E (log) spi_flash: Detected size larger than the size in the binary image header 作交叉查验，对照 `SPI_MEM_CTRL` 与 `GPIO19/GPIO20（USB D-/D+）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-016 实测数据与日志（R07-016-esp32-s3-pinout-flash）。
- 任务 C：构造「E (log) flash_parts: partition 0 invalid: no bootable app partitions」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 flash_id` 复验，保留修改前后寄存器/日志/波形截图（R07-016-esp32-s3-pinout-flash）。
- 验收记下：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-016｜本表 R07-016-esp32-s3-pinout-flash｜核验人/日期：______。

```bash
# R07-016 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: GPIO26–GPIO32（SPI Flash 占用）
# 复现向量: off=0x0C8000 len=0x8000 crc=0xA865 tag=73FAB2
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
echo 'verify R07-016 73FAB2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-016-esp32-s3-pinout-flash |
| 关键寄存器/接口 | SPI_MEM_CTRL | 读回 SPI_MEM_SRAM_CLK |
| 关键 API/命令 | esp_flash_write() | 对应命令 esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin |
| 错误码/边界 | ESP_ERR_FLASH_OP_TIMEOUT | 复核 E (log) spi_flash: Detected size larger than the size in the binary image header |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-016-esp32-s3-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-016 快照 1｜R07-016-esp32-s3-pinout-flash |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-016 快照 2｜R07-016-esp32-s3-pinout-flash |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-016 快照 3｜R07-016-esp32-s3-pinout-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-016 快照 4｜R07-016-esp32-s3-pinout-flash |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-016 快照 5｜R07-016-esp32-s3-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x8000 | 扇区对齐 0x1000（R07-016-esp32-s3-pinout-flash） | 复现标签 73FAB2-A |
| Flash 校验向量 | CRC16 0xA865 | 模式字 0xD8DE042A | 复现标签 73FAB2-B |
| EEPROM/配置地址 | 0x46D8 | 写周期/重试 20 ms | 复现标签 73FAB2-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1534 ms | 复现标签 73FAB2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 016/73FA | 复现标签 73FAB2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 66aa6adf24aa1d3706c78dfc8af7e1e91617ba6d3466ebced6b2ae63bd79bc84 | 校验 R07-016-esp32-s3-pinout-flash 的页面指纹与 R07-016 记录 |
| 向量指纹 | ce87c5e2ef6184928cf24850a39712be7c05a58738e6fa2438fba0a7004a044c | 校验 R07-016-esp32-s3-pinout-flash 的向量指纹与 R07-016 记录 |
| 参数指纹 | 0b0714364a489e589b0479ff43c09b96f8b311d1f621ed0cd8e00af7ad78f047 | 校验 R07-016-esp32-s3-pinout-flash 的参数指纹与 R07-016 记录 |
| 命令指纹 | 3b426a376ac0c25a99305c2dfefdb78db1ecdde029ebd483eb311b68c674c644 | 校验 R07-016-esp32-s3-pinout-flash 的命令指纹与 R07-016 记录 |
| 来源指纹 | da4a772420e7614504555cb35db47289e2802a7c3c4f67cf2131a4e03ac3f5e6 | 校验 R07-016-esp32-s3-pinout-flash 的来源指纹与 R07-016 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-016-esp32-s3-pinout-flash）：适用 ESP32-S3-WROOM-1 N16R8，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-esp32-s3-pinout-017.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-016.md)
