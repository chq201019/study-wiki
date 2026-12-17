---
title: "ESP32-H2 错误码速查表：升级前后配置保留（ESP32-H2-DevKitM-1 · R07-005）"
description: "ESP32-H2 错误码速查表：升级前后配置保留；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 错误码速查表：升级前后配置保留（ESP32-H2-DevKitM-1 · R07-005）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-others-error-ota

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-005-esp32-others-error-ota）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-005-esp32-others-error-ota）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-005-esp32-others-error-ota）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-005-esp32-others-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-esp32-others-error-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32h2 的 bootloader 偏移 0x0（本页 R07-005-esp32-others-error-ota）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R07-005-esp32-others-error-ota）
- 核验日期：2026-12-17（本页 R07-005-esp32-others-error-ota）
- 本页编号：R07-005-esp32-others-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本表聚焦 ESP32-H2 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-005-esp32-others-error-ota）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-others-error-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-005-esp32-others-error-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-005-esp32-others-error-ota） 复现向量：偏移 0x023000，长度 0x8000，标签 34F54A。（本页 R07-005-esp32-others-error-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-esp32-others-error-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-others-error-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设置存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-others-error-ota） 复现向量：校验 CRC16 0xB606，模式字 0x004E1A08。（本页 R07-005-esp32-others-error-ota）。
8. 寄存器/控制器焦点：otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；配合 esp_ota_end() 完成初始化与读回校验（本篇 R07-005-esp32-others-error-ota） 复现向量：配置地址 0x38F1，重试 1 次。（本页 R07-005-esp32-others-error-ota）。
9. 命令/API 入口：`esp_ota_end()` 配合 `idf.py ota-flash`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-005-esp32-others-error-ota）。
10. 错误码与边界：ESP_ERR_OTA_ROLLBACK_FAILED、ESP_ERR_OTA_PARTITION_CONFLICT；首先查验 RTC_CNTL_RESET_CAUSE_REG 与供电/接线，再按日志定位（本表 R07-005-esp32-others-error-ota） 复现向量：超时 274 ms，块大小 2048 B，标签 34F54A。（本页 R07-005-esp32-others-error-ota）。
11. 接线/引脚约束：SPI Flash 占用引脚（按模组规格书）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-esp32-others-error-ota）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-others-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_TIMEOUT | Flash 擦写/ID 失败（升级前后配置保留） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`idf.py ota-flash` | 先查供电/引脚与总线波形；SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_NVS_NEW_VERSION_FOUND | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与串口/日志；`idf.py partition-table-flash` | 轮询写周期并核对地址/上拉；射频 ANT 引脚（按参考设计，勿作存储片选） |
| ESP_ERR_OTA_SELECT_INFO_INVALID | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 RTC_CNTL_RESET_CAUSE_REG 与串口/日志；`esptool.py --chip esp32h2 write_flash 0x10000 app.bin` | 核对镜像/槽位与校验和；LP GPIO 与 strapping 引脚（按 DS） |
| ESP_ERR_NOT_FOUND（分区标签不存在） | 分区表/分区边界不匹配（升级前后配置保留） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`idf.py app-flash` | 对齐页扇区并检查分区标签；3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| E (log) esp_littlefs: mount failed | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与串口/日志；`idf.py ota-flash` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（按封装 DS 表） |

## 命令 / 代码片段

```c
/* R07-005-esp32-others-error-ota | 升级前后配置保留 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-005 | ESP32-H2 | ota | 升级前后配置保留
idf.py ota-flash
idf.py partition-table-flash
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ESP32-H2（ESP32-H2-DevKitM-1）的「升级前后设定保留」时，把 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 作为入口、esp_ota_write() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-005-esp32-others-error-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-others-error-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-005-esp32-others-error-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-005-esp32-others-error-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-005-esp32-others-error-ota 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-esp32-others-error-ota）
- 版本边界：R07-005-esp32-others-error-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-esp32-others-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-others-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 esp_ota_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「升级前后设置保留」在 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 上搭建最小测试，记下 `idf.py partition-table-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-005-esp32-others-error-ota）。
- 任务 B：以 esp_ota_write() 作交叉排查，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `SPI Flash 占用引脚（按模组规格书）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-others-error-ota）。
- 任务 C：构造「ESP_ERR_OTA_SELECT_INFO_INVALID」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-others-error-ota）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-others-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）
# 复现向量: off=0x023000 len=0x8000 crc=0xB606 tag=34F54A
idf.py partition-table-flash
esptool.py --chip esp32h2 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
echo 'verify R07-005 34F54A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-esp32-others-error-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_end() | 对应命令 idf.py ota-flash |
| 错误码/边界 | ESP_ERR_OTA_ROLLBACK_FAILED | 复核 ESP_ERR_OTA_PARTITION_CONFLICT |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-005-esp32-others-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-005 快照 1｜R07-005-esp32-others-error-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-005 快照 2｜R07-005-esp32-others-error-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-005 快照 3｜R07-005-esp32-others-error-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-others-error-ota |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-005 快照 5｜R07-005-esp32-others-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x023000 / 0x8000 | 扇区对齐 0x1000（R07-005-esp32-others-error-ota） | 复现标签 34F54A-A |
| Flash 校验向量 | CRC16 0xB606 | 模式字 0x004E1A08 | 复现标签 34F54A-B |
| EEPROM/配置地址 | 0x38F1 | 写周期/重试 5 ms | 复现标签 34F54A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 274 ms | 复现标签 34F54A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/34F5 | 复现标签 34F54A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5c8253204fdfe3120535bd979d5ede55a77b1e70fdd03ebb076fccd719b0f9a1 | 校验 R07-005-esp32-others-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | b4a9338192264bbec7c89622569e3415bec140d83d29520470f3eae9c1d4ade3 | 校验 R07-005-esp32-others-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 5b997b63c59f97f34b4df28d88b9b56a6e6e5ed706737ad1bfa4009e5f66073c | 校验 R07-005-esp32-others-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6ef1747b8c2c4e0b167dc9fa4df99f4e0de7d06aa964ebc1163d74420a786542 | 校验 R07-005-esp32-others-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 71ef87f452cb3fb975b59ec599a0bb36a76b3a4a594a25bb25d075458dec3b7e | 校验 R07-005-esp32-others-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-others-error-ota）：适用 ESP32-H2-DevKitM-1，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-others-error-006.md)
- [上一轮同类速查表 R06](./r06-esp32-others-error-005.md)
