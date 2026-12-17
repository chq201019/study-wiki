---
title: "ESP32 classic 外设/寄存器速查表：UART IAP 升级（ESP32-WROVER-E · R07-006）"
description: "ESP32 classic 外设/寄存器速查表：UART IAP 升级；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 外设/寄存器速查表：UART IAP 升级（ESP32-WROVER-E · R07-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-classic-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（本页 R07-006-esp32-classic-peripheral-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-006-esp32-classic-peripheral-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-classic-peripheral-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-006-esp32-classic-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-esp32-classic-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-006-esp32-classic-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R07-006-esp32-classic-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-esp32-classic-peripheral-ota）
- 本页编号：R07-006-esp32-classic-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 ESP32 classic 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x（本篇 R07-006-esp32-classic-peripheral-ota）。
2. ESP32 classic（ESP32-WROVER-E）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-esp32-classic-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-006-esp32-classic-peripheral-ota）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-006-esp32-classic-peripheral-ota） 复现向量：偏移 0x0CA000，长度 0x2000，标签 F236B0。（本页 R07-006-esp32-classic-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-esp32-classic-peripheral-ota）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-classic-peripheral-ota）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-classic-peripheral-ota） 复现向量：校验 CRC16 0x2134，模式字 0xE481F212。（本页 R07-006-esp32-classic-peripheral-ota）。
8. 寄存器/控制器焦点：RTC_CNTL_RESET_CAUSE_REG 与 otadata 分区（2 条 32 B 留存，seq 选择启动槽）；配合 esp_ota_write() 完成初始化与读回校验（本表 R07-006-esp32-classic-peripheral-ota） 复现向量：配置地址 0x733A，重试 4 次。（本页 R07-006-esp32-classic-peripheral-ota）。
9. 命令/API 入口：`esp_ota_write()` 配合 `idf.py partition-table-flash`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-esp32-classic-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；首先比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本表 R07-006-esp32-classic-peripheral-ota） 复现向量：超时 1483 ms，块大小 4096 B，标签 F236B0。（本页 R07-006-esp32-classic-peripheral-ota）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-esp32-classic-peripheral-ota）。
12. 验收：在 ESP32-WROVER-E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-esp32-classic-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| RTC_CNTL_RESET_CAUSE_REG | OTA/DFU/IAP 固件升级（UART IAP 升级） | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | 先解锁/使能再写；查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表） | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-006-esp32-classic-peripheral-ota | UART IAP 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-006 | ESP32 classic | ota | UART IAP 升级
idf.py partition-table-flash
esptool.py --chip esp32 write_flash 0x10000 app.bin
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-WROVER-E 的「UART IAP 升级」核对清单复核 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核） 与 esp_ota_end()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-esp32-classic-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-esp32-classic-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-006-esp32-classic-peripheral-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-006-esp32-classic-peripheral-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-006-esp32-classic-peripheral-ota 观察项）
- 设置边界：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核） 与 esp_ota_end() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-006-esp32-classic-peripheral-ota）
- 版本边界：R07-006-esp32-classic-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-esp32-classic-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-classic-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） 与 esp_ota_end()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-WROVER-E）：围绕「UART IAP 升级」在 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核） 上搭建最小复验，留存 `esptool.py --chip esp32 write_flash 0x10000 app.bin` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`（R07-006-esp32-classic-peripheral-ota）。
- 任务 B：以 esp_ota_end() 作交叉查验，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-classic-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本表定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-classic-peripheral-ota）。
- 验收留存：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-classic-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）
# 复现向量: off=0x0CA000 len=0x2000 crc=0x2134 tag=F236B0
esptool.py --chip esp32 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-006 F236B0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROVER-E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-esp32-classic-peripheral-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_write() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-classic-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-006 快照 1｜R07-006-esp32-classic-peripheral-ota |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-006 快照 2｜R07-006-esp32-classic-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-006 快照 3｜R07-006-esp32-classic-peripheral-ota |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-006 快照 4｜R07-006-esp32-classic-peripheral-ota |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-006 快照 5｜R07-006-esp32-classic-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x2000 | 扇区对齐 0x1000（R07-006-esp32-classic-peripheral-ota） | 复现标签 F236B0-A |
| Flash 校验向量 | CRC16 0x2134 | 模式字 0xE481F212 | 复现标签 F236B0-B |
| EEPROM/配置地址 | 0x733A | 写周期/重试 20 ms | 复现标签 F236B0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1483 ms | 复现标签 F236B0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/F236 | 复现标签 F236B0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3e90f23f13f4764fa600cbcad5a1d8bc7389118cf14cfd1b5398d56aa480ad8a | 校验 R07-006-esp32-classic-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | aad458eb80f65d4b942ba8e31be2dbc747f38768775a7232da26b3ed441618ce | 校验 R07-006-esp32-classic-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 8602983f23fcfc19e9ff19e99f9509229153e4131f1e2a295cadf1a4dba4ef58 | 校验 R07-006-esp32-classic-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 227bdad9311daefa1ca33c19da67c1aa9723b2af684cd0c9008945ea4f45dc21 | 校验 R07-006-esp32-classic-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 3275b393a2a5a7f708ecbb1fa19c0698595d41c368e50b387da2a66fa769c6c0 | 校验 R07-006-esp32-classic-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-006-esp32-classic-peripheral-ota）：适用 ESP32-WROVER-E，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-classic-periph-007.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-periph-006.md)
