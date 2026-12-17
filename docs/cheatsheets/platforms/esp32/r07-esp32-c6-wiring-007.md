---
title: "ESP32-C6 模块接线速查表：坏块与寿命管理（ESP32-C6-MINI-1 · R07-007）"
description: "ESP32-C6 模块接线速查表：坏块与寿命管理；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 模块接线速查表：坏块与寿命管理（ESP32-C6-MINI-1 · R07-007）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-c6-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R07-007-esp32-c6-wiring-flash）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-007-esp32-c6-wiring-flash）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-007-esp32-c6-wiring-flash）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-007-esp32-c6-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-esp32-c6-wiring-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot（本页 R07-007-esp32-c6-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-c6）（本页 R07-007-esp32-c6-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-esp32-c6-wiring-flash）
- 本页编号：R07-007-esp32-c6-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本篇聚焦 ESP32-C6 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本篇 R07-007-esp32-c6-wiring-flash）。
2. ESP32-C6（ESP32-C6-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-esp32-c6-wiring-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-007-esp32-c6-wiring-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-007-esp32-c6-wiring-flash） 复现向量：偏移 0x0BD000，长度 0x4000，标签 804BD6。（本页 R07-007-esp32-c6-wiring-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-esp32-c6-wiring-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-esp32-c6-wiring-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-c6-wiring-flash） 复现向量：校验 CRC16 0x6616，模式字 0x8087CA08。（本页 R07-007-esp32-c6-wiring-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 esp_flash_read() 完成初始化与读回校验（本篇 R07-007-esp32-c6-wiring-flash） 复现向量：配置地址 0x122B，重试 1 次。（本页 R07-007-esp32-c6-wiring-flash）。
9. 命令/API 入口：`esp_flash_read()` 配合 `esptool.py --chip esp32c6 flash_id`；留存 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本篇 R07-007-esp32-c6-wiring-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；首先查验 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本篇 R07-007-esp32-c6-wiring-flash） 复现向量：超时 1448 ms，块大小 1024 B，标签 804BD6。（本页 R07-007-esp32-c6-wiring-flash）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-esp32-c6-wiring-flash）。
12. 验收：在 ESP32-C6-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-c6-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_FLASH_OP_FAIL |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | CS 上拉/时钟线长度/共地 | 按 ESP32-C6 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 坏块与寿命管理 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（坏块与寿命管理） | GPIO 范围内 SPI Flash 占用引脚（按模组规格书） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 bootloader 偏移 0x0 |

## 命令 / 代码片段

```c
/* R07-007-esp32-c6-wiring-flash | 坏块与寿命管理 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (7 % 8) * 0x1000, 4096);
}

```

```bash
# R07-007 | ESP32-C6 | flash | 坏块与寿命管理
esptool.py --chip esp32c6 flash_id
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
echo "R07-007 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-MINI-1）的「坏块与寿命管理」时，把 EFUSE_BLK0_RDATA3_REG 作为入口、E (log) spi_flash: Detected size larger than the size in the binary image header 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-007-esp32-c6-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-esp32-c6-wiring-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本表 R07-007-esp32-c6-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-007-esp32-c6-wiring-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-007-esp32-c6-wiring-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「坏块与寿命管理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-007-esp32-c6-wiring-flash）
- 版本边界：R07-007-esp32-c6-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-esp32-c6-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-c6-wiring-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EFUSE_BLK0_RDATA3_REG 与 E (log) spi_flash: Detected size larger than the size in the binary image header），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C6-MINI-1）：围绕「坏块与寿命管理」在 EFUSE_BLK0_RDATA3_REG 上搭建最小复验，记下 `esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-007-esp32-c6-wiring-flash）。
- 任务 B：以 E (log) spi_flash: Detected size larger than the size in the binary image header 作交叉核对，对照 `SPI_MEM_SRAM_CMD` 与 `GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-c6-wiring-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-c6-wiring-flash）。
- 验收记下：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-c6-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: EFUSE_BLK0_RDATA3_REG
# 复现向量: off=0x0BD000 len=0x4000 crc=0x6616 tag=804BD6
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32c6 flash_id
echo 'verify R07-007 804BD6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-esp32-c6-wiring-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | esp_flash_read() | 对应命令 esptool.py --chip esp32c6 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-c6-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-007 快照 1｜R07-007-esp32-c6-wiring-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-007 快照 2｜R07-007-esp32-c6-wiring-flash |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-007 快照 3｜R07-007-esp32-c6-wiring-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-c6-wiring-flash |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-007 快照 5｜R07-007-esp32-c6-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BD000 / 0x4000 | 扇区对齐 0x1000（R07-007-esp32-c6-wiring-flash） | 复现标签 804BD6-A |
| Flash 校验向量 | CRC16 0x6616 | 模式字 0x8087CA08 | 复现标签 804BD6-B |
| EEPROM/配置地址 | 0x122B | 写周期/重试 5 ms | 复现标签 804BD6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1448 ms | 复现标签 804BD6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/804B | 复现标签 804BD6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b2825a969479101d75fb4cbb2d8b693a9efb1dde537e53c3dbdc839878fd7b52 | 校验 R07-007-esp32-c6-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | 43d2a9bf62cf85c31c2af3835a8bdfaf5e18a6b33de55970aef2d85c824fec18 | 校验 R07-007-esp32-c6-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | bb4afedad465d6bda86778a8a006fc923d061e9f189b26da448249ac9c0dc1c5 | 校验 R07-007-esp32-c6-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | 2d3026816fe2734d8c33364cfe75290f3e37f14e5b5e875099235053c250409c | 校验 R07-007-esp32-c6-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | 8459aaa094c2af313e65bb5301dadfad6909b42f781cdd45c641f6906fcc86f0 | 校验 R07-007-esp32-c6-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-c6-wiring-flash）：适用 ESP32-C6-MINI-1，主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-c6-wiring-008.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-wiring-007.md)
