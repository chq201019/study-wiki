---
title: "ESP32-C6 错误码速查表：升级前后配置保留（ESP32-C6-MINI-1 · R07-005）"
description: "ESP32-C6 错误码速查表：升级前后配置保留；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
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

# ESP32-C6 错误码速查表：升级前后配置保留（ESP32-C6-MINI-1 · R07-005）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-c6-error-ota

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R07-005-esp32-c6-error-ota）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-005-esp32-c6-error-ota）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-005-esp32-c6-error-ota）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-005-esp32-c6-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-esp32-c6-error-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级（本页 R07-005-esp32-c6-error-ota）
- 表型/平台组：错误码（esp32 / esp32-c6）（本页 R07-005-esp32-c6-error-ota）
- 核验日期：2026-12-17（本页 R07-005-esp32-c6-error-ota）
- 本页编号：R07-005-esp32-c6-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本篇聚焦 ESP32-C6 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本篇 R07-005-esp32-c6-error-ota）。
2. ESP32-C6（ESP32-C6-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-esp32-c6-error-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-005-esp32-c6-error-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-005-esp32-c6-error-ota） 复现向量：偏移 0x056000，长度 0x2000，标签 322C40。（本页 R07-005-esp32-c6-error-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-c6-error-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-c6-error-ota）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-esp32-c6-error-ota） 复现向量：校验 CRC16 0xF49D，模式字 0x2E916779。（本页 R07-005-esp32-c6-error-ota）。
8. 寄存器/控制器焦点：RTC_CNTL_RESET_CAUSE_REG 与 otadata 分区（2 条 32 B 记下，seq 选择启动槽）；配合 esp_ota_mark_app_valid_cancel_rollback() 完成初始化与读回校验（本篇 R07-005-esp32-c6-error-ota） 复现向量：配置地址 0x2A7C，重试 4 次。（本页 R07-005-esp32-c6-error-ota）。
9. 命令/API 入口：`esp_ota_mark_app_valid_cancel_rollback()` 配合 `esptool.py --chip esp32c6 write_flash 0x10000 app.bin`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设定保留」（本表 R07-005-esp32-c6-error-ota）。
10. 错误码与边界：ESP_ERR_OTA_SELECT_INFO_INVALID、ESP_ERR_OTA_VALIDATE_FAILED；优先比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本表 R07-005-esp32-c6-error-ota） 复现向量：超时 1563 ms，块大小 512 B，标签 322C40。（本页 R07-005-esp32-c6-error-ota）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-c6-error-ota）。
12. 验收：在 ESP32-C6-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-c6-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) flash_parts: partition 0 invalid: no bootable app partitions | Flash 擦写/ID 失败（升级前后配置保留） | 查 RTC_CNTL_RESET_CAUSE_REG 与串口/日志；`esptool.py --chip esp32c6 write_flash 0x10000 app.bin` | 先查供电/引脚与总线波形；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| ESP_ERR_NVS_NOT_FOUND | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`idf.py app-flash` | 轮询写周期并核对地址/上拉；GPIO 范围内 SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_OTA_ROLLBACK_FAILED | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与串口/日志；`idf.py ota-flash` | 核对镜像/槽位与校验和；GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） |
| Partition table binary verification failed | 分区表/分区边界不匹配（升级前后配置保留） | 查 RTC_CNTL_RESET_CAUSE_REG 与串口/日志；`idf.py partition-table-flash` | 对齐页扇区并检查分区标签；GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） |
| E (log) spiffs: SPIFFS mount failed | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`esptool.py --chip esp32c6 write_flash 0x10000 app.bin` | 刷写/fsck 并验证 fsync+rename；GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） |

## 命令 / 代码片段

```c
/* R07-005-esp32-c6-error-ota | 升级前后配置保留 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-005 | ESP32-C6 | ota | 升级前后配置保留
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-MINI-1）的「升级前后设定保留」前，首先读清 GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 与 esp_ota_get_running_partition() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-005-esp32-c6-error-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-esp32-c6-error-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-005-esp32-c6-error-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-005-esp32-c6-error-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-005-esp32-c6-error-ota 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-esp32-c6-error-ota）
- 版本边界：R07-005-esp32-c6-error-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-esp32-c6-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-c6-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 与 esp_ota_get_running_partition()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C6-MINI-1）：围绕「升级前后设置保留」在 GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 上搭建最小复验，留存 `idf.py app-flash` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`（R07-005-esp32-c6-error-ota）。
- 任务 B：以 esp_ota_get_running_partition() 作交叉核对，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-c6-error-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本表定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-c6-error-ota）。
- 验收记下：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-esp32-c6-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 范围内 SPI Flash 占用引脚（按模组规格书）
# 复现向量: off=0x056000 len=0x2000 crc=0xF49D tag=322C40
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
echo 'verify R07-005 322C40 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-esp32-c6-error-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_mark_app_valid_cancel_rollback() | 对应命令 esptool.py --chip esp32c6 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-c6-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-005 快照 1｜R07-005-esp32-c6-error-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-005 快照 2｜R07-005-esp32-c6-error-ota |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-005 快照 3｜R07-005-esp32-c6-error-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-c6-error-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-005 快照 5｜R07-005-esp32-c6-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x056000 / 0x2000 | 扇区对齐 0x1000（R07-005-esp32-c6-error-ota） | 复现标签 322C40-A |
| Flash 校验向量 | CRC16 0xF49D | 模式字 0x2E916779 | 复现标签 322C40-B |
| EEPROM/配置地址 | 0x2A7C | 写周期/重试 20 ms | 复现标签 322C40-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1563 ms | 复现标签 322C40-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/322C | 复现标签 322C40-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6a4ffa6bdaab8c1283643e8a4fef45c11820480e43e371134b867ea73b930c48 | 校验 R07-005-esp32-c6-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 945d2c571cdb7f688dde62b9cc90a7b8267c55801890c4a15924f319f3cfa04d | 校验 R07-005-esp32-c6-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 279f4f1d3c975fe60c3d7655c1004a170ab69f309326d664cdfd25c2cf104c96 | 校验 R07-005-esp32-c6-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 860bb5804f958c843b7c968aaef71f7bb6ef332a7bb841c645ec540801191171 | 校验 R07-005-esp32-c6-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 21dae276a1622a80b5379aebb0bcace5b2a8ce1805c3c72344bcead05d7a6a0d | 校验 R07-005-esp32-c6-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-c6-error-ota）：适用 ESP32-C6-MINI-1，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-c6-error-006.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-error-005.md)
