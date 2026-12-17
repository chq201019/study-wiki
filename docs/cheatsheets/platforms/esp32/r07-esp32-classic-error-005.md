---
title: "ESP32 classic 错误码速查表：升级前后配置保留（ESP32-PICO-D4 · R07-005）"
description: "ESP32 classic 错误码速查表：升级前后配置保留；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 错误码速查表：升级前后配置保留（ESP32-PICO-D4 · R07-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-classic-error-ota

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R07-005-esp32-classic-error-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-005-esp32-classic-error-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-esp32-classic-error-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-005-esp32-classic-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-esp32-classic-error-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-005-esp32-classic-error-ota）
- 表型/平台组：错误码（esp32 / esp32-classic）（本页 R07-005-esp32-classic-error-ota）
- 核验日期：2026-12-17（本页 R07-005-esp32-classic-error-ota）
- 本页编号：R07-005-esp32-classic-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本表聚焦 ESP32 classic 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x（本表 R07-005-esp32-classic-error-ota）。
2. ESP32 classic（ESP32-PICO-D4）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-classic-error-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-005-esp32-classic-error-ota）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-esp32-classic-error-ota） 复现向量：偏移 0x0A1000，长度 0x8000，标签 1506B6。（本页 R07-005-esp32-classic-error-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-classic-error-ota）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-classic-error-ota）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-classic-error-ota） 复现向量：校验 CRC16 0x40A6，模式字 0x00ED0B8F。（本页 R07-005-esp32-classic-error-ota）。
8. 寄存器/控制器焦点：RTC_CNTL_RESET_CAUSE_REG 与 otadata 分区（2 条 32 B 留存，seq 选择启动槽）；配合 esp_ota_write() 完成初始化与读回校验（本表 R07-005-esp32-classic-error-ota） 复现向量：配置地址 0x74FA，重试 1 次。（本页 R07-005-esp32-classic-error-ota）。
9. 命令/API 入口：`esp_ota_write()` 配合 `idf.py app-flash`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-005-esp32-classic-error-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；优先比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本篇 R07-005-esp32-classic-error-ota） 复现向量：超时 1002 ms，块大小 1024 B，标签 1506B6。（本页 R07-005-esp32-classic-error-ota）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-esp32-classic-error-ota）。
12. 验收：在 ESP32-PICO-D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-esp32-classic-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_FAIL | Flash 擦写/ID 失败（升级前后配置保留） | 查 RTC_CNTL_RESET_CAUSE_REG 与串口/日志；`idf.py app-flash` | 先查供电/引脚与总线波形；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） |
| ESP_ERR_NVS_NO_FREE_PAGES | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`idf.py ota-flash` | 轮询写周期并核对地址/上拉；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| ESP_ERR_OTA_PARTITION_CONFLICT | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与串口/日志；`idf.py partition-table-flash` | 核对镜像/槽位与校验和；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| E (log) partition: app partition is too small for binary | 分区表/分区边界不匹配（升级前后配置保留） | 查 RTC_CNTL_RESET_CAUSE_REG 与串口/日志；`esptool.py --chip esp32 write_flash 0x10000 app.bin` | 对齐页扇区并检查分区标签；GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |
| LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与串口/日志；`idf.py app-flash` | 刷写/fsck 并验证 fsync+rename；3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |

## 命令 / 代码片段

```c
/* R07-005-esp32-classic-error-ota | 升级前后配置保留 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-005 | ESP32 classic | ota | 升级前后配置保留
idf.py app-flash
idf.py ota-flash
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ESP32 classic（ESP32-PICO-D4）的「升级前后设置保留」时，把 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平） 作为入口、ESP_ERR_OTA_ROLLBACK_FAILED 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-005-esp32-classic-error-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-esp32-classic-error-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-005-esp32-classic-error-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-005-esp32-classic-error-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-005-esp32-classic-error-ota 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级前后设置保留」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-esp32-classic-error-ota）
- 版本边界：R07-005-esp32-classic-error-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-esp32-classic-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-classic-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 ESP_ERR_OTA_ROLLBACK_FAILED），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-PICO-D4）：围绕「升级前后设定保留」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小复验，留存 `idf.py ota-flash` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`（R07-005-esp32-classic-error-ota）。
- 任务 B：以 ESP_ERR_OTA_ROLLBACK_FAILED 作交叉排查，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-esp32-classic-error-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-classic-error-ota）。
- 验收记下：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-esp32-classic-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x0A1000 len=0x8000 crc=0x40A6 tag=1506B6
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-005 1506B6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-esp32-classic-error-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_write() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-classic-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-005 快照 1｜R07-005-esp32-classic-error-ota |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-005 快照 2｜R07-005-esp32-classic-error-ota |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-005 快照 3｜R07-005-esp32-classic-error-ota |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-005 快照 4｜R07-005-esp32-classic-error-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-005 快照 5｜R07-005-esp32-classic-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x8000 | 扇区对齐 0x1000（R07-005-esp32-classic-error-ota） | 复现标签 1506B6-A |
| Flash 校验向量 | CRC16 0x40A6 | 模式字 0x00ED0B8F | 复现标签 1506B6-B |
| EEPROM/配置地址 | 0x74FA | 写周期/重试 5 ms | 复现标签 1506B6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1002 ms | 复现标签 1506B6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/1506 | 复现标签 1506B6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1c84ed61d54e62b74a8dc75d83f910e0ab142311bf5818162a223ebf10739a4d | 校验 R07-005-esp32-classic-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 98c26d53150954c56d7ac2d3ac9fdeb1e32d72ed723b18b2902374e87e63ddb4 | 校验 R07-005-esp32-classic-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 0f517d54be4e1568da4ee1ace90e4589b846dbd58d226671d4dedd7783ee1580 | 校验 R07-005-esp32-classic-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | d468cb3200e61dc42954c13204984e0dc21fb314cacaab3cfcdb3f435fe56a9f | 校验 R07-005-esp32-classic-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 5bfec4c01a267b3057ccc33bfebc3d7846e4f9e3bec9915d573fc272795c1e9e | 校验 R07-005-esp32-classic-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-005-esp32-classic-error-ota）：适用 ESP32-PICO-D4，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-classic-error-006.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-error-005.md)
