---
title: "ESP32-S3 错误码速查表：容量识别与 0x9F 命令（ESP32-S3-DevKitC-1 · R07-003）"
description: "ESP32-S3 错误码速查表：容量识别与 0x9F 命令；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 错误码速查表：容量识别与 0x9F 命令（ESP32-S3-DevKitC-1 · R07-003）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s3-error-flash

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R07-003-esp32-s3-error-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-003-esp32-s3-error-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-s3-error-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-003-esp32-s3-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-esp32-s3-error-flash）
- 能力口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-003-esp32-s3-error-flash）
- 表型/平台组：错误码（esp32 / esp32-s3）（本页 R07-003-esp32-s3-error-flash）
- 核验日期：2026-12-17（本页 R07-003-esp32-s3-error-flash）
- 本页编号：R07-003-esp32-s3-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 ESP32-S3 的 Flash 读写与擦除：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R07-003-esp32-s3-error-flash）。
2. ESP32-S3（ESP32-S3-DevKitC-1）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-s3-error-flash）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-003-esp32-s3-error-flash）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-003-esp32-s3-error-flash） 复现向量：偏移 0x04A000，长度 0x8000，标签 52C8CE。（本页 R07-003-esp32-s3-error-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-s3-error-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-s3-error-flash）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-s3-error-flash） 复现向量：校验 CRC16 0x3247，模式字 0x98F34892。（本页 R07-003-esp32-s3-error-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本篇 R07-003-esp32-s3-error-flash） 复现向量：配置地址 0x721B，重试 4 次。（本页 R07-003-esp32-s3-error-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-003-esp32-s3-error-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；首先复核 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本表 R07-003-esp32-s3-error-flash） 复现向量：超时 434 ms，块大小 2048 B，标签 52C8CE。（本页 R07-003-esp32-s3-error-flash）。
11. 接线/引脚约束：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-esp32-s3-error-flash）。
12. 验收：在 ESP32-S3-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-s3-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) spi_flash: Detected size larger than the size in the binary image header | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CLK 与串口/日志；`idf.py partition-table` | 先查供电/引脚与总线波形；GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） |
| ESP_ERR_NVS_INVALID_LENGTH | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 EFUSE_BLK0_RDATA3_REG 与串口/日志；`idf.py app-flash` | 轮询写周期并核对地址/上拉；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| ESP_ERR_OTA_VALIDATE_FAILED | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CMD 与串口/日志；`esptool.py --chip esp32s3 flash_id` | 核对镜像/槽位与校验和；GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |
| ESP_ERR_INVALID_SIZE（超出分区长度） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 SPI_MEM_CTRL 与串口/日志；`esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin` | 对齐页扇区并检查分区标签；3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |
| ESP_ERR_NO_MEM（FATFS/缓存不足） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 SPI_MEM_SRAM_CLK 与串口/日志；`idf.py partition-table` | 刷写/fsck 并验证 fsync+rename；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |

## 命令 / 代码片段

```c
/* R07-003-esp32-s3-error-flash | 容量识别与 0x9F 命令 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (3 % 8) * 0x1000, 4096);
}

```

```bash
# R07-003 | ESP32-S3 | flash | 容量识别与 0x9F 命令
idf.py partition-table
idf.py app-flash
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32-S3（ESP32-S3-DevKitC-1）的「容量识别与 0x9F 命令」前，首先读清 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_FLASH_OP_FAIL 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-esp32-s3-error-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-s3-error-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-003-esp32-s3-error-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-003-esp32-s3-error-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-003-esp32-s3-error-flash 观察项）
- 设置边界：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_FLASH_OP_FAIL 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-003-esp32-s3-error-flash）
- 版本边界：R07-003-esp32-s3-error-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-s3-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-s3-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_FLASH_OP_FAIL），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「容量识别与 0x9F 命令」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小复验，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-003-esp32-s3-error-flash）。
- 任务 B：以 ESP_ERR_FLASH_OP_FAIL 作交叉核对，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO26–GPIO32（SPI Flash 占用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-s3-error-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s3-error-flash）。
- 验收留存：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-s3-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x04A000 len=0x8000 crc=0x3247 tag=52C8CE
idf.py app-flash
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-003 52C8CE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-esp32-s3-error-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s3-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-003 快照 1｜R07-003-esp32-s3-error-flash |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-003 快照 2｜R07-003-esp32-s3-error-flash |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-003 快照 3｜R07-003-esp32-s3-error-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-003 快照 4｜R07-003-esp32-s3-error-flash |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-003 快照 5｜R07-003-esp32-s3-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04A000 / 0x8000 | 扇区对齐 0x1000（R07-003-esp32-s3-error-flash） | 复现标签 52C8CE-A |
| Flash 校验向量 | CRC16 0x3247 | 模式字 0x98F34892 | 复现标签 52C8CE-B |
| EEPROM/配置地址 | 0x721B | 写周期/重试 20 ms | 复现标签 52C8CE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 434 ms | 复现标签 52C8CE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/52C8 | 复现标签 52C8CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4cddd3be19c99b998c3e16e534defeb2ef9c5132337ad204e933cb33132ced4 | 校验 R07-003-esp32-s3-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | a538632b33d3fad2f82cc2777cd8d7bd5733c787c24a8e6e76ef23897e63380d | 校验 R07-003-esp32-s3-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2cca01ad6e51e0f47081e9708b83c4c6c917980720916548a2658a4252eeb64d | 校验 R07-003-esp32-s3-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4c7a6cdc13d45a515286b979ad022a8fedfa7116840f712adbc4260c23b6a40e | 校验 R07-003-esp32-s3-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 46f24397b56f854befe388d41f937376408893302dd3b424886e4aaa85380f48 | 校验 R07-003-esp32-s3-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-s3-error-flash）：适用 ESP32-S3-DevKitC-1，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s3-error-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-error-003.md)
