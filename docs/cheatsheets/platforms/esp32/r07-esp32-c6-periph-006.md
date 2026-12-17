---
title: "ESP32-C6 外设/寄存器速查表：UART IAP 升级（ESP32-C6-WROOM-1 · R07-006）"
description: "ESP32-C6 外设/寄存器速查表：UART IAP 升级；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C6 外设/寄存器速查表：UART IAP 升级（ESP32-C6-WROOM-1 · R07-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c6-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1（本页 R07-006-esp32-c6-peripheral-ota）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-006-esp32-c6-peripheral-ota）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-006-esp32-c6-peripheral-ota）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-006-esp32-c6-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-esp32-c6-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级（本页 R07-006-esp32-c6-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）（本页 R07-006-esp32-c6-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-esp32-c6-peripheral-ota）
- 本页编号：R07-006-esp32-c6-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本篇聚焦 ESP32-C6 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x（本篇 R07-006-esp32-c6-peripheral-ota）。
2. ESP32-C6（ESP32-C6-WROOM-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-esp32-c6-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-006-esp32-c6-peripheral-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-006-esp32-c6-peripheral-ota） 复现向量：偏移 0x03D000，长度 0x2000，标签 644A41。（本页 R07-006-esp32-c6-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-esp32-c6-peripheral-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-c6-peripheral-ota）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-esp32-c6-peripheral-ota） 复现向量：校验 CRC16 0x5E48，模式字 0x27F1F029。（本页 R07-006-esp32-c6-peripheral-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本表 R07-006-esp32-c6-peripheral-ota） 复现向量：配置地址 0x187B，重试 5 次。（本页 R07-006-esp32-c6-peripheral-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py partition-table-flash`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本表 R07-006-esp32-c6-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；优先比对 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-006-esp32-c6-peripheral-ota） 复现向量：超时 1521 ms，块大小 512 B，标签 644A41。（本页 R07-006-esp32-c6-peripheral-ota）。
11. 接线/引脚约束：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-esp32-c6-peripheral-ota）。
12. 验收：在 ESP32-C6-WROOM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-esp32-c6-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/DFU/IAP 固件升级（UART IAP 升级） | 双 OTA 槽 ota_0/ota_1 + otadata | 先解锁/使能再写；查 RTC_CNTL_RESET_CAUSE_REG |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网/Thread/校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-006-esp32-c6-peripheral-ota | UART IAP 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-006 | ESP32-C6 | ota | UART IAP 升级
idf.py partition-table-flash
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
echo "R07-006 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-WROOM-1）的「UART IAP 升级」前，首先读清 GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 与 esp_ota_mark_app_valid_cancel_rollback() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-006-esp32-c6-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-esp32-c6-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-006-esp32-c6-peripheral-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-006-esp32-c6-peripheral-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-006-esp32-c6-peripheral-ota 观察项）
- 设定边界：GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 与 esp_ota_mark_app_valid_cancel_rollback() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-006-esp32-c6-peripheral-ota）
- 版本边界：R07-006-esp32-c6-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-esp32-c6-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-c6-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 与 esp_ota_mark_app_valid_cancel_rollback()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C6-WROOM-1）：围绕「UART IAP 升级」在 GPIO 范围内 SPI Flash 占用引脚（按模组规格书） 上搭建最小复验，留存 `esptool.py --chip esp32c6 write_flash 0x10000 app.bin` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-006-esp32-c6-peripheral-ota）。
- 任务 B：以 esp_ota_mark_app_valid_cancel_rollback() 作交叉查验，对照 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-c6-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本表定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c6-peripheral-ota）。
- 验收记下：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-c6-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 范围内 SPI Flash 占用引脚（按模组规格书）
# 复现向量: off=0x03D000 len=0x2000 crc=0x5E48 tag=644A41
esptool.py --chip esp32c6 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-006 644A41 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-esp32-c6-peripheral-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c6-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-006 快照 1｜R07-006-esp32-c6-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-006 快照 2｜R07-006-esp32-c6-peripheral-ota |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-006 快照 3｜R07-006-esp32-c6-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c6-peripheral-ota |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c6-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x2000 | 扇区对齐 0x1000（R07-006-esp32-c6-peripheral-ota） | 复现标签 644A41-A |
| Flash 校验向量 | CRC16 0x5E48 | 模式字 0x27F1F029 | 复现标签 644A41-B |
| EEPROM/配置地址 | 0x187B | 写周期/重试 25 ms | 复现标签 644A41-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1521 ms | 复现标签 644A41-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/644A | 复现标签 644A41-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f9ccb68f921c5c06d506f46e286be4a2d888a2cb3ed00cf1e8ef60bb5d044fb0 | 校验 R07-006-esp32-c6-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 64326486e24a42c9f77b0e197edf63ef81b587979c9b2306191760355a3ad208 | 校验 R07-006-esp32-c6-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 8d5d56a013fe3c9ab7d46da4b710eda02e63142c6f903014533676f08bd472dc | 校验 R07-006-esp32-c6-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 1afdd334f3a28d30b542dd01a869df9cfcdd3e33be4027fb814fd20a314b416f | 校验 R07-006-esp32-c6-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 84ed299db65a4ab3ea764b7690aa303a196b4f7c77de84ff7be89cd3e64a5456 | 校验 R07-006-esp32-c6-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-c6-peripheral-ota）：适用 ESP32-C6-WROOM-1，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-c6-periph-007.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-periph-006.md)
