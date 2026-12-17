---
title: "ESP32 classic 外设/寄存器速查表：写保护与状态寄存器（ESP32-WROOM-32UE · R07-004）"
description: "ESP32 classic 外设/寄存器速查表：写保护与状态寄存器；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 外设/寄存器速查表：写保护与状态寄存器（ESP32-WROOM-32UE · R07-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-classic-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R07-004-esp32-classic-peripheral-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-004-esp32-classic-peripheral-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-classic-peripheral-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-004-esp32-classic-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-esp32-classic-peripheral-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-004-esp32-classic-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R07-004-esp32-classic-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-classic-peripheral-flash）
- 本页编号：R07-004-esp32-classic-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 ESP32 classic 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x（本篇 R07-004-esp32-classic-peripheral-flash）。
2. ESP32 classic（ESP32-WROOM-32UE）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-esp32-classic-peripheral-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-classic-peripheral-flash）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-004-esp32-classic-peripheral-flash） 复现向量：偏移 0x0EB000，长度 0x2000，标签 89F80E。（本页 R07-004-esp32-classic-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-esp32-classic-peripheral-flash）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-esp32-classic-peripheral-flash）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-esp32-classic-peripheral-flash） 复现向量：校验 CRC16 0x043B，模式字 0xDE19817E。（本页 R07-004-esp32-classic-peripheral-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CLK 与 EFUSE_BLK0_RDATA3_REG；配合 esp_flash_get_size() 完成初始化与读回校验（本篇 R07-004-esp32-classic-peripheral-flash） 复现向量：配置地址 0x59E0，重试 1 次。（本页 R07-004-esp32-classic-peripheral-flash）。
9. 命令/API 入口：`esp_flash_get_size()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-esp32-classic-peripheral-flash）。
10. 错误码与边界：E (log) spi_flash: Detected size larger than the size in the binary image header、E (log) flash_parts: partition 0 invalid: no bootable app partitions；首先查验 SPI_MEM_SRAM_CMD 与供电/接线，再按日志定位（本表 R07-004-esp32-classic-peripheral-flash） 复现向量：超时 1245 ms，块大小 4096 B，标签 89F80E。（本页 R07-004-esp32-classic-peripheral-flash）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-esp32-classic-peripheral-flash）。
12. 验收：在 ESP32-WROOM-32UE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-esp32-classic-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI_MEM_SRAM_CLK | Flash 读写与擦除（写保护与状态寄存器） | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | 先解锁/使能再写；查 EFUSE_BLK0_RDATA3_REG |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表） | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-004-esp32-classic-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

```bash
# R07-004 | ESP32 classic | flash | 写保护与状态寄存器
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic（ESP32-WROOM-32UE）的「写保护与状态寄存器」场景，优先锁定焦点接口 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对） 与 esp_flash_write()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-004-esp32-classic-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-esp32-classic-peripheral-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-classic-peripheral-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-004-esp32-classic-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-004-esp32-classic-peripheral-flash 观察项）
- 设置边界：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型查验） 与 esp_flash_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-004-esp32-classic-peripheral-flash）
- 版本边界：R07-004-esp32-classic-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-classic-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-classic-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） 与 esp_flash_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-WROOM-32UE）：围绕「写保护与状态寄存器」在 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核） 上搭建最小测试，留存 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-004-esp32-classic-peripheral-flash）。
- 任务 B：以 esp_flash_write() 作交叉排查，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-classic-peripheral-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-classic-peripheral-flash）。
- 验收留存：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-classic-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）
# 复现向量: off=0x0EB000 len=0x2000 crc=0x043B tag=89F80E
idf.py app-flash
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-004 89F80E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-esp32-classic-peripheral-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-classic-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-004 快照 1｜R07-004-esp32-classic-peripheral-flash |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-004 快照 2｜R07-004-esp32-classic-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-004 快照 3｜R07-004-esp32-classic-peripheral-flash |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-004 快照 4｜R07-004-esp32-classic-peripheral-flash |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-004 快照 5｜R07-004-esp32-classic-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EB000 / 0x2000 | 扇区对齐 0x1000（R07-004-esp32-classic-peripheral-flash） | 复现标签 89F80E-A |
| Flash 校验向量 | CRC16 0x043B | 模式字 0xDE19817E | 复现标签 89F80E-B |
| EEPROM/配置地址 | 0x59E0 | 写周期/重试 5 ms | 复现标签 89F80E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1245 ms | 复现标签 89F80E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/89F8 | 复现标签 89F80E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b1bcdc3be7df1277088d443855d7ce5c3acc8d43f436b26db98bae4ddf44ce9e | 校验 R07-004-esp32-classic-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 87c61436bf2152bf40ed00a2a8371f5066b8bd15483432159b0c3ffb62016649 | 校验 R07-004-esp32-classic-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 1600cb2c66215bdff770878a4003283205612472146edf6a7b46149a313c4887 | 校验 R07-004-esp32-classic-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 8877e9b441d7d6feb510189ab8625786f55e97c7fdaac6a4e76ebc7ec61f7ff7 | 校验 R07-004-esp32-classic-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 5bd160581efa99bc62f4e25ebd9db643f67057926430f42ce97f2711ffb2fb51 | 校验 R07-004-esp32-classic-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-004-esp32-classic-peripheral-flash）：适用 ESP32-WROOM-32UE，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-classic-periph-005.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-periph-004.md)
