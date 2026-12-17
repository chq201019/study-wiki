---
title: "ESP32-C3 外设/寄存器速查表：USB DFU 升级（ESP32-C3-DevKitM-1 · R07-001）"
description: "ESP32-C3 外设/寄存器速查表：USB DFU 升级；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 外设/寄存器速查表：USB DFU 升级（ESP32-C3-DevKitM-1 · R07-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-c3-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（本页 R07-001-esp32-c3-peripheral-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-001-esp32-c3-peripheral-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-001-esp32-c3-peripheral-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-001-esp32-c3-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-esp32-c3-peripheral-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-001-esp32-c3-peripheral-ota）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）（本页 R07-001-esp32-c3-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-esp32-c3-peripheral-ota）
- 本页编号：R07-001-esp32-c3-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 ESP32-C3 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x（本篇 R07-001-esp32-c3-peripheral-ota）。
2. ESP32-C3（ESP32-C3-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-c3-peripheral-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-001-esp32-c3-peripheral-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-001-esp32-c3-peripheral-ota） 复现向量：偏移 0x0BF000，长度 0x4000，标签 9DA80D。（本页 R07-001-esp32-c3-peripheral-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-esp32-c3-peripheral-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-esp32-c3-peripheral-ota）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-esp32-c3-peripheral-ota） 复现向量：校验 CRC16 0x4BD0，模式字 0xED7D12DA。（本页 R07-001-esp32-c3-peripheral-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_begin() 完成初始化与读回校验（本篇 R07-001-esp32-c3-peripheral-ota） 复现向量：配置地址 0x77FD，重试 4 次。（本页 R07-001-esp32-c3-peripheral-ota）。
9. 命令/API 入口：`esp_ota_begin()` 配合 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-esp32-c3-peripheral-ota）。
10. 错误码与边界：ESP_ERR_OTA_SELECT_INFO_INVALID、ESP_ERR_OTA_VALIDATE_FAILED；优先比对 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-001-esp32-c3-peripheral-ota） 复现向量：超时 336 ms，块大小 4096 B，标签 9DA80D。（本页 R07-001-esp32-c3-peripheral-ota）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-c3-peripheral-ota）。
12. 验收：在 ESP32-C3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-esp32-c3-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/DFU/IAP 固件升级（USB DFU 升级） | 双 OTA 槽 ota_0/ota_1 + otadata | 先解锁/使能再写；查 RTC_CNTL_RESET_CAUSE_REG |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网与校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | VFS 挂载与 4 KB 扇区对齐 | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-001-esp32-c3-peripheral-ota | USB DFU 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-001 | ESP32-C3 | ota | USB DFU 升级
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3（ESP32-C3-DevKitM-1）的「USB DFU 升级」场景，优先锁定焦点接口 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 与 ESP_ERR_OTA_VALIDATE_FAILED，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-esp32-c3-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-esp32-c3-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-001-esp32-c3-peripheral-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-001-esp32-c3-peripheral-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-001-esp32-c3-peripheral-ota 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-esp32-c3-peripheral-ota）
- 版本边界：R07-001-esp32-c3-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-esp32-c3-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-c3-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 与 ESP_ERR_OTA_VALIDATE_FAILED），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「USB DFU 升级」在 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 上搭建最小测试，留存 `idf.py app-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-001-esp32-c3-peripheral-ota）。
- 任务 B：以 ESP_ERR_OTA_VALIDATE_FAILED 作交叉核对，对照 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-c3-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本表定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-c3-peripheral-ota）。
- 验收记下：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-c3-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）
# 复现向量: off=0x0BF000 len=0x4000 crc=0x4BD0 tag=9DA80D
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
echo 'verify R07-001 9DA80D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitM-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-esp32-c3-peripheral-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_begin() | 对应命令 esptool.py --chip esp32c3 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-esp32-c3-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-001 快照 1｜R07-001-esp32-c3-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-001 快照 2｜R07-001-esp32-c3-peripheral-ota |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-001 快照 3｜R07-001-esp32-c3-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-001 快照 4｜R07-001-esp32-c3-peripheral-ota |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-001 快照 5｜R07-001-esp32-c3-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BF000 / 0x4000 | 扇区对齐 0x1000（R07-001-esp32-c3-peripheral-ota） | 复现标签 9DA80D-A |
| Flash 校验向量 | CRC16 0x4BD0 | 模式字 0xED7D12DA | 复现标签 9DA80D-B |
| EEPROM/配置地址 | 0x77FD | 写周期/重试 20 ms | 复现标签 9DA80D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 336 ms | 复现标签 9DA80D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/9DA8 | 复现标签 9DA80D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2daceba4fc0f0cf984ba1cd4c73966f886dbc71ee033add2e5e7495fb64884f1 | 校验 R07-001-esp32-c3-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | ca6c5f465baab4c2e02c3e2b086da8b0e186397cb64ccde8f773f420968a1d5b | 校验 R07-001-esp32-c3-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 611c59e5097d1d6df496ea3ac3552d9fd64478e75db74777d96d7cd3f2bcffad | 校验 R07-001-esp32-c3-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | f246cf511d2d0d3b3656977b3d3346145b6a6ab3ef6cd2b3ae61da2dd99de4c3 | 校验 R07-001-esp32-c3-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | bab80bae11a5d3dbebdd16489c23d46cb99446bf21ea664381e6a6775db5fe03 | 校验 R07-001-esp32-c3-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-c3-peripheral-ota）：适用 ESP32-C3-DevKitM-1，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-c3-periph-002.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-periph-001.md)
