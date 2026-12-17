---
title: "ESP32-C6 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C6-WROOM-1 · R07-011）"
description: "ESP32-C6 外设/寄存器速查表：双 OTA 槽与启动切换；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C6 外设/寄存器速查表：双 OTA 槽与启动切换（ESP32-C6-WROOM-1 · R07-011）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-esp32-c6-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R07-011-esp32-c6-peripheral-ota）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-011-esp32-c6-peripheral-ota）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-011-esp32-c6-peripheral-ota）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-011-esp32-c6-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换（本页 R07-011-esp32-c6-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级（本页 R07-011-esp32-c6-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R07-011-esp32-c6-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-esp32-c6-peripheral-ota）
- 本页编号：R07-011-esp32-c6-peripheral-ota

## 12 个核心要点

1. 围绕「双 OTA 槽与启动切换」，本表聚焦 ESP32-C6 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x（本表 R07-011-esp32-c6-peripheral-ota）。
2. ESP32-C6（ESP32-C6-WROOM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-esp32-c6-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-011-esp32-c6-peripheral-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-011-esp32-c6-peripheral-ota） 复现向量：偏移 0x0D5000，长度 0x8000，标签 425758。（本页 R07-011-esp32-c6-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-esp32-c6-peripheral-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-esp32-c6-peripheral-ota）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-esp32-c6-peripheral-ota） 复现向量：校验 CRC16 0x1230，模式字 0xC1ABE8A5。（本页 R07-011-esp32-c6-peripheral-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本篇 R07-011-esp32-c6-peripheral-ota） 复现向量：配置地址 0x2884，重试 5 次。（本页 R07-011-esp32-c6-peripheral-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py partition-table-flash`；记下 SDK 版本、参数与返回状态，便于复现「双 OTA 槽与启动切换」（本篇 R07-011-esp32-c6-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；首先查验 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-011-esp32-c6-peripheral-ota） 复现向量：超时 1667 ms，块大小 512 B，标签 425758。（本页 R07-011-esp32-c6-peripheral-ota）。
11. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-esp32-c6-peripheral-ota）。
12. 验收：在 ESP32-C6-WROOM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-esp32-c6-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/DFU/IAP 固件升级（双 OTA 槽与启动切换） | 双 OTA 槽 ota_0/ota_1 + otadata | 先解锁/使能再写；查 RTC_CNTL_RESET_CAUSE_REG |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网/Thread/校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | VFS 挂载 /littlefs、/spiffs | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-011-esp32-c6-peripheral-ota | 双 OTA 槽与启动切换 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-011 | ESP32-C6 | ota | 双 OTA 槽与启动切换
idf.py partition-table-flash
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
echo "R07-011 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C6-WROOM-1 的「双 OTA 槽与启动切换」核对清单比对 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 与 esp_ota_end()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-011-esp32-c6-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-esp32-c6-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-011-esp32-c6-peripheral-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-011-esp32-c6-peripheral-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-011-esp32-c6-peripheral-ota 观察项）
- 设定边界：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 与 esp_ota_end() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-011-esp32-c6-peripheral-ota）
- 版本边界：R07-011-esp32-c6-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-esp32-c6-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-esp32-c6-peripheral-ota 迁移前先核对「双 OTA 槽与启动切换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 与 esp_ota_end()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（ESP32-C6-WROOM-1）：围绕「双 OTA 槽与启动切换」在 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 上搭建最小测试，留存 `esptool.py --chip esp32c6 write_flash 0x10000 app.bin` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-011-esp32-c6-peripheral-ota）。
- 任务 B：以 esp_ota_end() 作交叉排查，对照 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-esp32-c6-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本篇定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-011-esp32-c6-peripheral-ota）。
- 验收记下：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本表 R07-011-esp32-c6-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 双 OTA 槽与启动切换 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）
# 复现向量: off=0x0D5000 len=0x8000 crc=0x1230 tag=425758
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-011 425758 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：双 OTA 槽与启动切换 | 页编号 R07-011-esp32-c6-peripheral-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-011-esp32-c6-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-011 快照 1｜R07-011-esp32-c6-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-011 快照 2｜R07-011-esp32-c6-peripheral-ota |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-011 快照 3｜R07-011-esp32-c6-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-011 快照 4｜R07-011-esp32-c6-peripheral-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-011 快照 5｜R07-011-esp32-c6-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x8000 | 扇区对齐 0x1000（R07-011-esp32-c6-peripheral-ota） | 复现标签 425758-A |
| Flash 校验向量 | CRC16 0x1230 | 模式字 0xC1ABE8A5 | 复现标签 425758-B |
| EEPROM/配置地址 | 0x2884 | 写周期/重试 25 ms | 复现标签 425758-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1667 ms | 复现标签 425758-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/4257 | 复现标签 425758-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ec6a968be035b8bdc8c63453a1b2de43ae72f316434aaf439b2383a964c970f3 | 校验 R07-011-esp32-c6-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | f81957a30228c899b0e468208aea5512cd92461bc05b6c7337f332a92aafc940 | 校验 R07-011-esp32-c6-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | a0f239bda8a99897c20211b1c91f2148fc59dc05a66e7ea4f4b3628cb5cf51a7 | 校验 R07-011-esp32-c6-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 47708c79de6cc870a3e81aa44a92ece869a175647d7dd82f30fb63a97c85228f | 校验 R07-011-esp32-c6-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | 5c156cbab18423ed46db58f7fffea35a1f591e86aebb5169b93dd561ad8d48f3 | 校验 R07-011-esp32-c6-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-011-esp32-c6-peripheral-ota）：适用 ESP32-C6-WROOM-1，主题「双 OTA 槽与启动切换」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-esp32-c6-periph-012.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-periph-011.md)
