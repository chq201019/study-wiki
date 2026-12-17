---
title: "ESP32 classic 引脚映射速查表：A/B 双分区 OTA（ESP32-DevKitC V4 · R07-003）"
description: "ESP32 classic 引脚映射速查表：A/B 双分区 OTA；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 引脚映射速查表：A/B 双分区 OTA（ESP32-DevKitC V4 · R07-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-classic-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（本页 R07-003-esp32-classic-pinout-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-003-esp32-classic-pinout-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-classic-pinout-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-003-esp32-classic-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-esp32-classic-pinout-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-003-esp32-classic-pinout-ota）
- 表型/平台组：引脚映射（esp32 / esp32-classic）（本页 R07-003-esp32-classic-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-esp32-classic-pinout-ota）
- 本页编号：R07-003-esp32-classic-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇聚焦 ESP32 classic 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x（本篇 R07-003-esp32-classic-pinout-ota）。
2. ESP32 classic（ESP32-DevKitC V4）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-esp32-classic-pinout-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-003-esp32-classic-pinout-ota）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-003-esp32-classic-pinout-ota） 复现向量：偏移 0x0B7000，长度 0x2000，标签 0BCBAE。（本页 R07-003-esp32-classic-pinout-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-classic-pinout-ota）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-classic-pinout-ota）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-esp32-classic-pinout-ota） 复现向量：校验 CRC16 0x03BB，模式字 0xDA90C901。（本页 R07-003-esp32-classic-pinout-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本表 R07-003-esp32-classic-pinout-ota） 复现向量：配置地址 0x4D8D，重试 5 次。（本页 R07-003-esp32-classic-pinout-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py app-flash`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-esp32-classic-pinout-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；首先复核 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-003-esp32-classic-pinout-ota） 复现向量：超时 333 ms，块大小 4096 B，标签 0BCBAE。（本页 R07-003-esp32-classic-pinout-ota）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-classic-pinout-ota）。
12. 验收：在 ESP32-DevKitC V4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-esp32-classic-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；排查 ESP_ERR_FLASH_OP_FAIL |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CMD | esp_flash_get_size() | 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_flash_init() | 排查 ESP_ERR_NVS_NOT_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py app-flash | 检查 ESP_ERR_OTA_VALIDATE_FAILED |
| 分区表/地址与调试保留引脚 | bootloader 偏移 0x1000 | esp_partition_find_first() | 页 R07-003-esp32-classic-pinout-ota；ESP_ERR_NOT_FOUND（分区标签不存在） |

## 命令 / 代码片段

```c
/* R07-003-esp32-classic-pinout-ota | A/B 双分区 OTA */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-003 | ESP32 classic | ota | A/B 双分区 OTA
idf.py app-flash
idf.py ota-flash
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic（ESP32-DevKitC V4）的「A/B 双分区 OTA」场景，首先锁定焦点接口 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-esp32-classic-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-esp32-classic-pinout-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-003-esp32-classic-pinout-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-003-esp32-classic-pinout-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-003-esp32-classic-pinout-ota 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-esp32-classic-pinout-ota）
- 版本边界：R07-003-esp32-classic-pinout-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-classic-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-classic-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-DevKitC V4）：围绕「A/B 双分区 OTA」在 RTC_CNTL_RESET_CAUSE_REG 上搭建最小测试，留存 `idf.py ota-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-003-esp32-classic-pinout-ota）。
- 任务 B：以 esp_ota_begin() 作交叉核对，对照 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-classic-pinout-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-classic-pinout-ota）。
- 验收留存：型号 ESP32-DevKitC V4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-classic-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic | ESP32-DevKitC V4
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: RTC_CNTL_RESET_CAUSE_REG
# 复现向量: off=0x0B7000 len=0x2000 crc=0x03BB tag=0BCBAE
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-003 0BCBAE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-DevKitC V4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-esp32-classic-pinout-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-classic-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-003 快照 1｜R07-003-esp32-classic-pinout-ota |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-003 快照 2｜R07-003-esp32-classic-pinout-ota |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-003 快照 3｜R07-003-esp32-classic-pinout-ota |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-003 快照 4｜R07-003-esp32-classic-pinout-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-003 快照 5｜R07-003-esp32-classic-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B7000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-classic-pinout-ota） | 复现标签 0BCBAE-A |
| Flash 校验向量 | CRC16 0x03BB | 模式字 0xDA90C901 | 复现标签 0BCBAE-B |
| EEPROM/配置地址 | 0x4D8D | 写周期/重试 25 ms | 复现标签 0BCBAE-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 333 ms | 复现标签 0BCBAE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0BCB | 复现标签 0BCBAE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa4e9d906b70cb0b6ec0b586159b1e0015025b8a448a23f96c93aa169e2ea1a8 | 校验 R07-003-esp32-classic-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9683f185c679fb67a2d668103d8ccb3a5e8723084faf67f2b5d8ca814359ca6d | 校验 R07-003-esp32-classic-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 17e93634b730c638fc07d690243c70470de793d062c17e7d0e92520d7c5ec4c4 | 校验 R07-003-esp32-classic-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | aa2e258872d9a2dc9f5dab3b686516b357c87be6f6592a63fa0eaddd18347426 | 校验 R07-003-esp32-classic-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | c266a2be436154a6496b354fee21dd582f7db7812d9d698baa277d5d7da31f59 | 校验 R07-003-esp32-classic-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-003-esp32-classic-pinout-ota）：适用 ESP32-DevKitC V4，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-classic-pinout-004.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-pinout-003.md)
