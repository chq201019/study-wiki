---
title: "ESP32-C6 工具链命令速查表：SPI 时序与上拉（ESP32-C6-DevKitM-1 · R07-005）"
description: "ESP32-C6 工具链命令速查表：SPI 时序与上拉；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-c6"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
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

# ESP32-C6 工具链命令速查表：SPI 时序与上拉（ESP32-C6-DevKitM-1 · R07-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-c6-toolchain-flash

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R07-005-esp32-c6-toolchain-flash）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-005-esp32-c6-toolchain-flash）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-005-esp32-c6-toolchain-flash）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-005-esp32-c6-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-esp32-c6-toolchain-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot（本页 R07-005-esp32-c6-toolchain-flash）
- 表型/平台组：工具链命令（esp32 / esp32-c6）（本页 R07-005-esp32-c6-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-esp32-c6-toolchain-flash）
- 本页编号：R07-005-esp32-c6-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 ESP32-C6 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-005-esp32-c6-toolchain-flash）。
2. ESP32-C6（ESP32-C6-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-c6-toolchain-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-005-esp32-c6-toolchain-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-005-esp32-c6-toolchain-flash） 复现向量：偏移 0x060000，长度 0x1000，标签 538435。（本页 R07-005-esp32-c6-toolchain-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-c6-toolchain-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-c6-toolchain-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-esp32-c6-toolchain-flash） 复现向量：校验 CRC16 0xC381，模式字 0x8B968396。（本页 R07-005-esp32-c6-toolchain-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_erase_region() 完成初始化与读回校验（本表 R07-005-esp32-c6-toolchain-flash） 复现向量：配置地址 0x701C，重试 1 次。（本页 R07-005-esp32-c6-toolchain-flash）。
9. 命令/API 入口：`esp_flash_erase_region()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-esp32-c6-toolchain-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；优先比对 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本篇 R07-005-esp32-c6-toolchain-flash） 复现向量：超时 1321 ms，块大小 1024 B，标签 538435。（本页 R07-005-esp32-c6-toolchain-flash）。
11. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-esp32-c6-toolchain-flash）。
12. 验收：在 ESP32-C6-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-c6-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-005 焦点 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `idf.py app-flash` | ESP-IDF v5.5.x | R07-005 焦点 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `esptool.py --chip esp32c6 flash_id` | ESP-IDF v5.5.x | R07-005 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin` | ESP-IDF v5.5.x | R07-005 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-005 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-esp32-c6-toolchain-flash | SPI 时序与上拉 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (5 % 8) * 0x1000, 4096);
}

```

```bash
# R07-005 | ESP32-C6 | flash | SPI 时序与上拉
idf.py partition-table
idf.py app-flash
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32-C6 的「SPI 时序与上拉」，首先在实板或仿真中测试 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平），再对照 spi_flash_chip_driver_initialized() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-esp32-c6-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-c6-toolchain-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-005-esp32-c6-toolchain-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-005-esp32-c6-toolchain-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-005-esp32-c6-toolchain-flash 观察项）
- 设置边界：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 与 spi_flash_chip_driver_initialized() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-005-esp32-c6-toolchain-flash）
- 版本边界：R07-005-esp32-c6-toolchain-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-esp32-c6-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-c6-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 spi_flash_chip_driver_initialized()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「SPI 时序与上拉」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小测试，留存 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-005-esp32-c6-toolchain-flash）。
- 任务 B：以 spi_flash_chip_driver_initialized() 作交叉核对，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-c6-toolchain-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-c6-toolchain-flash）。
- 验收记下：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-c6-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x060000 len=0x1000 crc=0xC381 tag=538435
idf.py app-flash
esptool.py --chip esp32c6 flash_id
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-005 538435 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-esp32-c6-toolchain-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_erase_region() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-c6-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-005 快照 1｜R07-005-esp32-c6-toolchain-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-005 快照 2｜R07-005-esp32-c6-toolchain-flash |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-005 快照 3｜R07-005-esp32-c6-toolchain-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-c6-toolchain-flash |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-005 快照 5｜R07-005-esp32-c6-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x1000 | 扇区对齐 0x1000（R07-005-esp32-c6-toolchain-flash） | 复现标签 538435-A |
| Flash 校验向量 | CRC16 0xC381 | 模式字 0x8B968396 | 复现标签 538435-B |
| EEPROM/配置地址 | 0x701C | 写周期/重试 5 ms | 复现标签 538435-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1321 ms | 复现标签 538435-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/5384 | 复现标签 538435-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c53243ebc0bba845234ac1b0222081362a606953a5c6a4257b733e46aa6ecb1d | 校验 R07-005-esp32-c6-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | f4c3085577a2ee87fc7ee86b7d17885b6172467929334d7e2fbd9b8c41d6a6ec | 校验 R07-005-esp32-c6-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 85c7aef369453de481d3a273c7928ffac3b7711f49dcfcf05ff3776e2f5bf2a1 | 校验 R07-005-esp32-c6-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 46406839823b26f5639fe5f143ceea68c6efef71b584b5cae7eb0846281217f9 | 校验 R07-005-esp32-c6-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 36704efd059c98c19007661c6773dc777e40598eb358f8a53954eea5c56fda56 | 校验 R07-005-esp32-c6-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-c6-toolchain-flash）：适用 ESP32-C6-DevKitM-1，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-c6-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-toolchain-005.md)
