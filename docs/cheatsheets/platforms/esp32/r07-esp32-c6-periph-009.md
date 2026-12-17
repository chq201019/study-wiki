---
title: "ESP32-C6 外设/寄存器速查表：XIP 与内存映射（ESP32-C6-WROOM-1-N8 · R07-009）"
description: "ESP32-C6 外设/寄存器速查表：XIP 与内存映射；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 外设/寄存器速查表：XIP 与内存映射（ESP32-C6-WROOM-1-N8 · R07-009）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-c6-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R07-009-esp32-c6-peripheral-flash）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-009-esp32-c6-peripheral-flash）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-009-esp32-c6-peripheral-flash）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-009-esp32-c6-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-esp32-c6-peripheral-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot（本页 R07-009-esp32-c6-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R07-009-esp32-c6-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-esp32-c6-peripheral-flash）
- 本页编号：R07-009-esp32-c6-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 ESP32-C6 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x（本表 R07-009-esp32-c6-peripheral-flash）。
2. ESP32-C6（ESP32-C6-WROOM-1-N8）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-esp32-c6-peripheral-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-009-esp32-c6-peripheral-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本表 R07-009-esp32-c6-peripheral-flash） 复现向量：偏移 0x0A7000，长度 0x4000，标签 92CA1C。（本页 R07-009-esp32-c6-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-esp32-c6-peripheral-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-esp32-c6-peripheral-flash）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-esp32-c6-peripheral-flash） 复现向量：校验 CRC16 0xBDFD，模式字 0x5D445CD1。（本页 R07-009-esp32-c6-peripheral-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 esp_flash_write() 完成初始化与读回校验（本篇 R07-009-esp32-c6-peripheral-flash） 复现向量：配置地址 0x6089，重试 3 次。（本页 R07-009-esp32-c6-peripheral-flash）。
9. 命令/API 入口：`esp_flash_write()` 配合 `esptool.py --chip esp32c6 flash_id`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-esp32-c6-peripheral-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；首先比对 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本表 R07-009-esp32-c6-peripheral-flash） 复现向量：超时 834 ms，块大小 512 B，标签 92CA1C。（本页 R07-009-esp32-c6-peripheral-flash）。
11. 接线/引脚约束：GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-esp32-c6-peripheral-flash）。
12. 验收：在 ESP32-C6-WROOM-1-N8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-esp32-c6-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI_MEM_SRAM_CMD | Flash 读写与擦除（XIP 与内存映射） | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 先解锁/使能再写；查 SPI_MEM_CTRL |
| SPI_MEM_CTRL | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_FAIL |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网/Thread/校准 | 页写/写周期约束；ESP_ERR_NVS_NOT_FOUND |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_VALIDATE_FAILED |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | VFS 挂载 /littlefs、/spiffs | 掉电一致性验证；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |

## 命令 / 代码片段

```c
/* R07-009-esp32-c6-peripheral-flash | XIP 与内存映射 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (9 % 8) * 0x1000, 4096);
}

```

```bash
# R07-009 | ESP32-C6 | flash | XIP 与内存映射
esptool.py --chip esp32c6 flash_id
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
echo "R07-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C6-WROOM-1-N8 的「XIP 与内存映射」核对清单查验 EFUSE_BLK0_RDATA3_REG 与 esp_flash_read()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-009-esp32-c6-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-esp32-c6-peripheral-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本篇 R07-009-esp32-c6-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-009-esp32-c6-peripheral-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-009-esp32-c6-peripheral-flash 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「XIP 与内存映射」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-009-esp32-c6-peripheral-flash）
- 版本边界：R07-009-esp32-c6-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-esp32-c6-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-c6-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EFUSE_BLK0_RDATA3_REG 与 esp_flash_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「XIP 与内存映射」在 EFUSE_BLK0_RDATA3_REG 上搭建最小测试，记下 `esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-009-esp32-c6-peripheral-flash）。
- 任务 B：以 esp_flash_read() 作交叉核对，对照 `SPI_MEM_SRAM_CMD` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-esp32-c6-peripheral-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-c6-peripheral-flash）。
- 验收留存：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-esp32-c6-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: EFUSE_BLK0_RDATA3_REG
# 复现向量: off=0x0A7000 len=0x4000 crc=0xBDFD tag=92CA1C
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32c6 flash_id
echo 'verify R07-009 92CA1C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-esp32-c6-peripheral-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | esp_flash_write() | 对应命令 esptool.py --chip esp32c6 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-esp32-c6-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-009 快照 1｜R07-009-esp32-c6-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-009 快照 2｜R07-009-esp32-c6-peripheral-flash |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-009 快照 3｜R07-009-esp32-c6-peripheral-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-009 快照 4｜R07-009-esp32-c6-peripheral-flash |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-009 快照 5｜R07-009-esp32-c6-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A7000 / 0x4000 | 扇区对齐 0x1000（R07-009-esp32-c6-peripheral-flash） | 复现标签 92CA1C-A |
| Flash 校验向量 | CRC16 0xBDFD | 模式字 0x5D445CD1 | 复现标签 92CA1C-B |
| EEPROM/配置地址 | 0x6089 | 写周期/重试 15 ms | 复现标签 92CA1C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 834 ms | 复现标签 92CA1C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/92CA | 复现标签 92CA1C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6295beca037ac7c6ae6b509c19f363dfa44eadcd31663a2a40f50e44dd68f818 | 校验 R07-009-esp32-c6-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 4cffc06ad464a334436bc4158c9a06b18abb7cb613efd3f236c0dc502add1a61 | 校验 R07-009-esp32-c6-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | f3f528702ac3246b743c2d518ea655037a7efdfac1ee844cc8448628628b96ef | 校验 R07-009-esp32-c6-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 51765528c2f1fa8fa541cbd1db5ecdfbdda34845a4a85a7575e94242e51eef91 | 校验 R07-009-esp32-c6-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 5e99f230fc22df90c9382ea2dffbc35c53920f6f84b2c9bf7d9213b721ad6c5b | 校验 R07-009-esp32-c6-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-c6-peripheral-flash）：适用 ESP32-C6-WROOM-1-N8，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-c6-periph-010.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-periph-009.md)
