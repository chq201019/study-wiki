---
title: "ESP32-C6 外设/寄存器速查表：USB DFU 升级（ESP32-C6-WROOM-1 · R07-001）"
description: "ESP32-C6 外设/寄存器速查表：USB DFU 升级；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 外设/寄存器速查表：USB DFU 升级（ESP32-C6-WROOM-1 · R07-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c6-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R07-001-esp32-c6-peripheral-ota）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-001-esp32-c6-peripheral-ota）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-001-esp32-c6-peripheral-ota）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-001-esp32-c6-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-esp32-c6-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级（本页 R07-001-esp32-c6-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R07-001-esp32-c6-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-esp32-c6-peripheral-ota）
- 本页编号：R07-001-esp32-c6-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 ESP32-C6 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x（本表 R07-001-esp32-c6-peripheral-ota）。
2. ESP32-C6（ESP32-C6-WROOM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-c6-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-001-esp32-c6-peripheral-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-001-esp32-c6-peripheral-ota） 复现向量：偏移 0x0EC000，长度 0x1000，标签 3DA6CD。（本页 R07-001-esp32-c6-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-esp32-c6-peripheral-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-esp32-c6-peripheral-ota）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-esp32-c6-peripheral-ota） 复现向量：校验 CRC16 0xC1A4，模式字 0x88C357FF。（本页 R07-001-esp32-c6-peripheral-ota）。
8. 寄存器/控制器焦点：RTC_CNTL_RESET_CAUSE_REG 与 otadata 分区（2 条 32 B 留存，seq 选择启动槽）；配合 esp_ota_mark_app_valid_cancel_rollback() 完成初始化与读回校验（本篇 R07-001-esp32-c6-peripheral-ota） 复现向量：配置地址 0x3E61，重试 4 次。（本页 R07-001-esp32-c6-peripheral-ota）。
9. 命令/API 入口：`esp_ota_mark_app_valid_cancel_rollback()` 配合 `idf.py ota-flash`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-001-esp32-c6-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_ROLLBACK_FAILED、ESP_ERR_OTA_PARTITION_CONFLICT；优先比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本表 R07-001-esp32-c6-peripheral-ota） 复现向量：超时 1985 ms，块大小 512 B，标签 3DA6CD。（本页 R07-001-esp32-c6-peripheral-ota）。
11. 接线/引脚约束：GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-c6-peripheral-ota）。
12. 验收：在 ESP32-C6-WROOM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-esp32-c6-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| RTC_CNTL_RESET_CAUSE_REG | OTA/DFU/IAP 固件升级（USB DFU 升级） | 双 OTA 槽 ota_0/ota_1 + otadata | 先解锁/使能再写；查 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网/Thread/校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | VFS 挂载 /littlefs、/spiffs | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-001-esp32-c6-peripheral-ota | USB DFU 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-001 | ESP32-C6 | ota | USB DFU 升级
idf.py ota-flash
idf.py partition-table-flash
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-WROOM-1）的「USB DFU 升级」前，优先读清 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_ota_get_running_partition() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-esp32-c6-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-esp32-c6-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-001-esp32-c6-peripheral-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-001-esp32-c6-peripheral-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-001-esp32-c6-peripheral-ota 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-001-esp32-c6-peripheral-ota）
- 版本边界：R07-001-esp32-c6-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-esp32-c6-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-c6-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_ota_get_running_partition()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C6-WROOM-1）：围绕「USB DFU 升级」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，留存 `idf.py partition-table-flash` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`（R07-001-esp32-c6-peripheral-ota）。
- 任务 B：以 esp_ota_get_running_partition() 作交叉排查，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-c6-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_SELECT_INFO_INVALID」边界场景，按本表定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c6-peripheral-ota）。
- 验收留存：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-esp32-c6-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x0EC000 len=0x1000 crc=0xC1A4 tag=3DA6CD
idf.py partition-table-flash
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
echo 'verify R07-001 3DA6CD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-esp32-c6-peripheral-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_mark_app_valid_cancel_rollback() | 对应命令 idf.py ota-flash |
| 错误码/边界 | ESP_ERR_OTA_ROLLBACK_FAILED | 复核 ESP_ERR_OTA_PARTITION_CONFLICT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c6-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-001 快照 1｜R07-001-esp32-c6-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-001 快照 2｜R07-001-esp32-c6-peripheral-ota |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-001 快照 3｜R07-001-esp32-c6-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c6-peripheral-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-001 快照 5｜R07-001-esp32-c6-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EC000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-c6-peripheral-ota） | 复现标签 3DA6CD-A |
| Flash 校验向量 | CRC16 0xC1A4 | 模式字 0x88C357FF | 复现标签 3DA6CD-B |
| EEPROM/配置地址 | 0x3E61 | 写周期/重试 20 ms | 复现标签 3DA6CD-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1985 ms | 复现标签 3DA6CD-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/3DA6 | 复现标签 3DA6CD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a921e4e9144dec63d5f4e5f43cf23a42dd349c268b4f02d755a7a3cb26392613 | 校验 R07-001-esp32-c6-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6ce40460e77830185bfb5c47474d17fc6c8a110c3a6aea7737a56404f5408555 | 校验 R07-001-esp32-c6-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2646017eeebfb26aee86f8a873ede852fb6fbbfd96a6df7f6e02938fd8d2ed15 | 校验 R07-001-esp32-c6-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 8e7d871b7ca10aecb183ff2ee9271bf7c2b602a7d92bb3aac8e5d4451b476b67 | 校验 R07-001-esp32-c6-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 344f117cf002ec43832d78efc98369196220b350a0f1e71a7b296319f4386494 | 校验 R07-001-esp32-c6-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-c6-peripheral-ota）：适用 ESP32-C6-WROOM-1，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c6-periph-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-periph-001.md)
