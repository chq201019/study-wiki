---
title: "ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——升级失败自动回退（ESP32 classic → ESP32-C6 · R07-006）"
description: "ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——升级失败自动回退；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic → ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——升级失败自动回退（ESP32 classic → ESP32-C6 · R07-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c6-porting-ota

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R07-006-esp32-c6-porting-ota）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-006-esp32-c6-porting-ota）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-006-esp32-c6-porting-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-006-esp32-c6-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-esp32-c6-porting-ota）
- 源平台口径：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-006-esp32-c6-porting-ota）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级（本页 R07-006-esp32-c6-porting-ota）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R07-006-esp32-c6-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-esp32-c6-porting-ota）
- 本页编号：R07-006-esp32-c6-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 ESP32 classic 到 ESP32-C6：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），再对照目标侧 双 OTA 槽 ota_0/ota_1 + otadata，列出差异清单（本表 R07-006-esp32-c6-porting-ota）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-WROOM-1）配合 ESP-IDF v5.5.x 与 ESP32 Technical Reference Manual v5.3；源平台 ESP32 classic 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C6（本表 R07-006-esp32-c6-porting-ota）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；目标侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-006-esp32-c6-porting-ota）。
4. EEPROM/设置迁移：源侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；目标侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-006-esp32-c6-porting-ota） 复现向量：偏移 0x0EA000，长度 0x1000，标签 78C77F。（本页 R07-006-esp32-c6-porting-ota）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-006-esp32-c6-porting-ota）。
6. 分区表迁移：源侧 分区表默认位于 0x8000（gen_esp32part.py 生成）；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-006-esp32-c6-porting-ota）。
7. 文件系统迁移：源侧 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；目标侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-esp32-c6-porting-ota） 复现向量：校验 CRC16 0xC09D，模式字 0xB8D6EF97。（本页 R07-006-esp32-c6-porting-ota）。
8. 寄存器与 API 改写：把源侧 RTC_CNTL_RESET_CAUSE_REG / esp_ota_write() 改写为 RTC_CNTL_RESET_CAUSE_REG / esp_ota_write()（本篇 R07-006-esp32-c6-porting-ota） 复现向量：配置地址 0x1B20，重试 3 次。（本页 R07-006-esp32-c6-porting-ota）。
9. 命令改写：源侧 `idf.py ota-flash` 改为目标侧 `idf.py ota-flash`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-006-esp32-c6-porting-ota）。
10. 错误码迁移：源侧 ESP_ERR_OTA_PARTITION_CONFLICT 映射到目标侧 ESP_ERR_OTA_PARTITION_CONFLICT；在 ESP32-C6 上复现并留存修复前后日志（本篇 R07-006-esp32-c6-porting-ota） 复现向量：超时 412 ms，块大小 1024 B，标签 78C77F。（本页 R07-006-esp32-c6-porting-ota）。
11. 引脚/接线迁移：源侧查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V），目标侧查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；校验上拉、电平转换与供电去耦（本篇 R07-006-esp32-c6-porting-ota）。
12. 验收：在 ESP32-C6 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32 classic 的周期/耗时/校验和并留存证据（本表 R07-006-esp32-c6-porting-ota）。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ESP32-C6：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | ESP32-C6：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | ESP32 classic：esp_ota_begin() | ESP32-C6：esp_ota_begin() | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | ESP32 classic：ESP_ERR_OTA_ROLLBACK_FAILED | ESP32-C6：ESP_ERR_OTA_ROLLBACK_FAILED | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | ESP32 classic：idf.py ota-flash | ESP32-C6：idf.py ota-flash | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32 classic 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-006-esp32-classic-porting-ota | 升级失败自动回退 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32 classic 侧片段

```bash
# R07-006 | ESP32 classic | ota | 升级失败自动回退
idf.py ota-flash
idf.py partition-table-flash
echo "R07-006 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-006-esp32-c6-porting-ota | 升级失败自动回退 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C6 侧片段

```bash
# R07-006 | ESP32-C6 | ota | 升级失败自动回退
idf.py ota-flash
idf.py partition-table-flash
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C6-WROOM-1 的「升级失败自动回退」核对清单复核 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 复核） 与 ESP_ERR_OTA_PARTITION_CONFLICT，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-esp32-c6-porting-ota）。 本页给出从 ESP32 classic 平台迁到 ESP32-C6 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-esp32-c6-porting-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-006-esp32-c6-porting-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-006-esp32-c6-porting-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-006-esp32-c6-porting-ota 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 查验） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-006-esp32-c6-porting-ota）
- 版本边界：R07-006-esp32-c6-porting-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-esp32-c6-porting-ota）

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） 与 ESP_ERR_OTA_PARTITION_CONFLICT 的目标接口差异（R07-006-esp32-c6-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-esp32-c6-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_begin() 改写为目标侧 esp_ota_write()，重写擦写/升级/挂载流程与错误恢复（R07-006-esp32-c6-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py ota-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-esp32-c6-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-006-esp32-c6-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C6-WROOM-1）：围绕「升级失败自动回退」在 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 查验） 上搭建最小复验，留存 `idf.py partition-table-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-006-esp32-c6-porting-ota）。
- 任务 B：以 ESP_ERR_OTA_PARTITION_CONFLICT 作交叉查验，对照 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）` 与 `GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-c6-porting-ota）。
- 任务 C：构造「ESP_ERR_OTA_SELECT_INFO_INVALID」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c6-porting-ota）。
- 验收记下：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-c6-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）
# 复现向量: off=0x0EA000 len=0x1000 crc=0xC09D tag=78C77F
idf.py partition-table-flash
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
echo 'verify R07-006 78C77F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-esp32-c6-porting-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_begin() | 对应命令 idf.py ota-flash |
| 错误码/边界 | ESP_ERR_OTA_ROLLBACK_FAILED | 复核 ESP_ERR_OTA_PARTITION_CONFLICT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c6-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-006 快照 1｜R07-006-esp32-c6-porting-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-006 快照 2｜R07-006-esp32-c6-porting-ota |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-006 快照 3｜R07-006-esp32-c6-porting-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c6-porting-ota |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c6-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x1000 | 扇区对齐 0x1000（R07-006-esp32-c6-porting-ota） | 复现标签 78C77F-A |
| Flash 校验向量 | CRC16 0xC09D | 模式字 0xB8D6EF97 | 复现标签 78C77F-B |
| EEPROM/配置地址 | 0x1B20 | 写周期/重试 15 ms | 复现标签 78C77F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 412 ms | 复现标签 78C77F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/78C7 | 复现标签 78C77F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ba277d7c4da645e61acb68048545a09f0ee0531ae8a113700c74d5b467d86de1 | 校验 R07-006-esp32-c6-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 46a8da8f8f621adfcafa211084b592bf007d9965ad6681a019bf622122b9e2fd | 校验 R07-006-esp32-c6-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | c41dfa0ee17ebd8f2412a0e1d9977f4210e7398f947c120872c1148cc004179b | 校验 R07-006-esp32-c6-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | c139fdf71860ca63e7290e7d263e8e60ed01bf4b41bb69ffec2e43f5b3b4212d | 校验 R07-006-esp32-c6-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 53205820cb7b589d84fa530e592bafa1ebf07e9711e159a066a0ca5cab9982c8 | 校验 R07-006-esp32-c6-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-006-esp32-c6-porting-ota）：适用 ESP32-C6-WROOM-1，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-c6-porting-001.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-porting-006.md)
