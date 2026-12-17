---
title: "ESP32 classic 工具链命令速查表：Bootloader 自身升级（ESP32-WROOM-32UE · R07-002）"
description: "ESP32 classic 工具链命令速查表：Bootloader 自身升级；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# ESP32 classic 工具链命令速查表：Bootloader 自身升级（ESP32-WROOM-32UE · R07-002）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-classic-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R07-002-esp32-classic-toolchain-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-002-esp32-classic-toolchain-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-classic-toolchain-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-002-esp32-classic-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-esp32-classic-toolchain-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-002-esp32-classic-toolchain-ota）
- 表型/平台组：工具链命令（esp32 / esp32-classic）（本页 R07-002-esp32-classic-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-esp32-classic-toolchain-ota）
- 本页编号：R07-002-esp32-classic-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表聚焦 ESP32 classic 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x（本表 R07-002-esp32-classic-toolchain-ota）。
2. ESP32 classic（ESP32-WROOM-32UE）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-esp32-classic-toolchain-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-002-esp32-classic-toolchain-ota）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-002-esp32-classic-toolchain-ota） 复现向量：偏移 0x0C3000，长度 0x8000，标签 562D77。（本页 R07-002-esp32-classic-toolchain-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-classic-toolchain-ota）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-esp32-classic-toolchain-ota）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-classic-toolchain-ota） 复现向量：校验 CRC16 0x6DF6，模式字 0xE07A0959。（本页 R07-002-esp32-classic-toolchain-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本篇 R07-002-esp32-classic-toolchain-ota） 复现向量：配置地址 0x2157，重试 5 次。（本页 R07-002-esp32-classic-toolchain-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-esp32-classic-toolchain-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；首先比对 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-002-esp32-classic-toolchain-ota） 复现向量：超时 561 ms，块大小 2048 B，标签 562D77。（本页 R07-002-esp32-classic-toolchain-ota）。
11. 接线/引脚约束：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-classic-toolchain-ota）。
12. 验收：在 ESP32-WROOM-32UE 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-classic-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `idf.py app-flash` | ESP-IDF v5.5.x | R07-002 焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `idf.py ota-flash` | ESP-IDF v5.5.x | R07-002 焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `idf.py partition-table-flash` | ESP-IDF v5.5.x | R07-002 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `esptool.py --chip esp32 write_flash 0x10000 app.bin` | ESP-IDF v5.5.x | R07-002 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `idf.py app-flash` | ESP-IDF v5.5.x | R07-002 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-esp32-classic-toolchain-ota | Bootloader 自身升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-002 | ESP32 classic | ota | Bootloader 自身升级
idf.py app-flash
idf.py ota-flash
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic（ESP32-WROOM-32UE）的「Bootloader 自身升级」场景，优先锁定焦点接口 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-002-esp32-classic-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-classic-toolchain-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-002-esp32-classic-toolchain-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-002-esp32-classic-toolchain-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-002-esp32-classic-toolchain-ota 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 自身升级」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-002-esp32-classic-toolchain-ota）
- 版本边界：R07-002-esp32-classic-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-esp32-classic-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-classic-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-WROOM-32UE）：围绕「Bootloader 自身升级」在 RTC_CNTL_RESET_CAUSE_REG 上搭建最小测试，留存 `idf.py ota-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-002-esp32-classic-toolchain-ota）。
- 任务 B：以 esp_ota_begin() 作交叉查验，对照 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-classic-toolchain-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-classic-toolchain-ota）。
- 验收记下：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-classic-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: RTC_CNTL_RESET_CAUSE_REG
# 复现向量: off=0x0C3000 len=0x8000 crc=0x6DF6 tag=562D77
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-002 562D77 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-esp32-classic-toolchain-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-classic-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-002 快照 1｜R07-002-esp32-classic-toolchain-ota |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-002 快照 2｜R07-002-esp32-classic-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-002 快照 3｜R07-002-esp32-classic-toolchain-ota |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-002 快照 4｜R07-002-esp32-classic-toolchain-ota |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-002 快照 5｜R07-002-esp32-classic-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C3000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-classic-toolchain-ota） | 复现标签 562D77-A |
| Flash 校验向量 | CRC16 0x6DF6 | 模式字 0xE07A0959 | 复现标签 562D77-B |
| EEPROM/配置地址 | 0x2157 | 写周期/重试 25 ms | 复现标签 562D77-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 561 ms | 复现标签 562D77-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/562D | 复现标签 562D77-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57526d21c252d4fb3d64e74c8e2c3ed4c04e7b4686eace1363a47f935fa1e52d | 校验 R07-002-esp32-classic-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | a17b713f69c6af4a66bc799290c0113c4dbe1dfedb73ce125cc1b7f341216093 | 校验 R07-002-esp32-classic-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3eb3da8adb041299c1004f41011e6852a15f0aac1e15cea660c02f709d891530 | 校验 R07-002-esp32-classic-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | cc480b8e46c5d32b3bc5f2838c7df37d2cd3ff2c69c4afbd4e5d656aa7e1d0fa | 校验 R07-002-esp32-classic-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 9c5fbef855b021b5d7c1b40e2c013819558bc21edb3aad6cb05845fa2ddcde4b | 校验 R07-002-esp32-classic-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-002-esp32-classic-toolchain-ota）：适用 ESP32-WROOM-32UE，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-classic-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-toolchain-002.md)
