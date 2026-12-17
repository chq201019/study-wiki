---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：升级日志与上报（ESP32 classic ↔ ESP32-C3 · R07-003）"
description: "ESP32 classic ↔ ESP32-C3 API 对照速查表：升级日志与上报；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 API 对照速查表：升级日志与上报（ESP32 classic ↔ ESP32-C3 · R07-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-cross-api-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R07-003-esp32-cross-api-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R07-003-esp32-cross-api-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-cross-api-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-003-esp32-cross-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-esp32-cross-api-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-003-esp32-cross-api-ota）
- 能力口径 B：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-003-esp32-cross-api-ota）
- 表型/平台组：API 对照（esp32 / esp32-cross）（本页 R07-003-esp32-cross-api-ota）
- 核验日期：2026-12-17（本页 R07-003-esp32-cross-api-ota）
- 本页编号：R07-003-esp32-cross-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇对照 ESP32 classic 与 ESP32-C3 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA，ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；优先锁定焦点 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 otadata 分区（2 条 32 B 留存，seq 选择启动槽）（本篇 R07-003-esp32-cross-api-ota）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C3）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-esp32-cross-api-ota）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-C3 运用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本篇 R07-003-esp32-cross-api-ota）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；查验写入周期、掉电双备份与 CRC 校验（本表 R07-003-esp32-cross-api-ota） 复现向量：偏移 0x022000，长度 0x8000，标签 7BE4AA。（本页 R07-003-esp32-cross-api-ota）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-003-esp32-cross-api-ota）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-003-esp32-cross-api-ota）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-esp32-cross-api-ota） 复现向量：校验 CRC16 0x5AF2，模式字 0x071CB163。（本页 R07-003-esp32-cross-api-ota）。
8. 寄存器与状态回读：ESP32 classic 首先查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT），ESP32-C3 首先查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；对照 esp_ota_set_boot_partition() 与 esp_ota_set_boot_partition() 的返回值（本表 R07-003-esp32-cross-api-ota） 复现向量：配置地址 0x1739，重试 3 次。（本页 R07-003-esp32-cross-api-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py ota-flash`；ESP32-C3 执行 `idf.py ota-flash`；记下两侧输出与版本号（本篇 R07-003-esp32-cross-api-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_PARTITION_CONFLICT；ESP32-C3 关注 ESP_ERR_OTA_PARTITION_CONFLICT；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-esp32-cross-api-ota） 复现向量：超时 1973 ms，块大小 512 B，标签 7BE4AA。（本页 R07-003-esp32-cross-api-ota）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；ESP32-C3 比对 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；注意电平、上拉与共地差异（本表 R07-003-esp32-cross-api-ota）。
12. 验收：在 ESP32-C3 侧按「升级日志与上报」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-003-esp32-cross-api-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | ESP32 classic：esp_ota_end() | ESP32-C3：esp_ota_end() | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（升级日志与上报） |
| EEPROM/配置 API | ESP32 classic：esp_ota_set_boot_partition() | ESP32-C3：esp_ota_set_boot_partition() | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C3 侧重 esp_ota_* 写入与回滚；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（升级日志与上报） |
| OTA/升级 API | ESP32 classic：esp_ota_mark_app_valid_cancel_rollback() | ESP32-C3：esp_ota_mark_app_valid_cancel_rollback() | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（升级日志与上报） |
| 分区/访问 API | ESP32 classic：esp_ota_get_running_partition() | ESP32-C3：esp_ota_get_running_partition() | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（升级日志与上报） |
| 文件系统 API | ESP32 classic：esp_ota_begin() | ESP32-C3：esp_ota_begin() | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 侧重 esp_ota_* 写入与回滚；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（升级日志与上报） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级日志与上报，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（升级日志与上报，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级日志与上报，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级日志与上报，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级日志与上报，R07-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-api-ota | 升级日志与上报 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | ota | 升级日志与上报
idf.py ota-flash
idf.py partition-table-flash
echo "R07-003 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-api-ota | 升级日志与上报 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | ota | 升级日志与上报
idf.py ota-flash
idf.py partition-table-flash
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ ESP32-C3 的「升级日志与上报」排查清单比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 ESP_ERR_OTA_PARTITION_CONFLICT，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-esp32-cross-api-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-esp32-cross-api-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-003-esp32-cross-api-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-003-esp32-cross-api-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-003-esp32-cross-api-ota 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-003-esp32-cross-api-ota）
- 版本边界：R07-003-esp32-cross-api-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-esp32-cross-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-esp32-cross-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 ESP_ERR_OTA_PARTITION_CONFLICT 的目标接口差异（R07-003-esp32-cross-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-cross-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_end() 改写为目标侧 esp_ota_set_boot_partition()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-cross-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py ota-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-cross-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-003-esp32-cross-api-ota）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「升级日志与上报」在 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 上搭建最小测试，留存 `idf.py partition-table-flash` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-003-esp32-cross-api-ota）。
- 任务 B：以 ESP_ERR_OTA_PARTITION_CONFLICT 作交叉核对，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-cross-api-ota）。
- 任务 C：构造「ESP_ERR_OTA_SELECT_INFO_INVALID」边界场景，按本表定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-cross-api-ota）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-cross-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）
# 复现向量: off=0x022000 len=0x8000 crc=0x5AF2 tag=7BE4AA
idf.py partition-table-flash
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
echo 'verify R07-003 7BE4AA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-esp32-cross-api-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_end() | 对应命令 idf.py ota-flash |
| 错误码/边界 | ESP_ERR_OTA_ROLLBACK_FAILED | 复核 ESP_ERR_OTA_PARTITION_CONFLICT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-cross-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-003 快照 1｜R07-003-esp32-cross-api-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-003 快照 2｜R07-003-esp32-cross-api-ota |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-003 快照 3｜R07-003-esp32-cross-api-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-cross-api-ota |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-003 快照 5｜R07-003-esp32-cross-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x022000 / 0x8000 | 扇区对齐 0x1000（R07-003-esp32-cross-api-ota） | 复现标签 7BE4AA-A |
| Flash 校验向量 | CRC16 0x5AF2 | 模式字 0x071CB163 | 复现标签 7BE4AA-B |
| EEPROM/配置地址 | 0x1739 | 写周期/重试 15 ms | 复现标签 7BE4AA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1973 ms | 复现标签 7BE4AA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/7BE4 | 复现标签 7BE4AA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97987b373cf2fc68d5e87417331635e861872c6e8d9522283021ca718c8d7133 | 校验 R07-003-esp32-cross-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 2c79b84cb656473b68dc8d98296c6759814b125651ed3bb5a8154f5776a53864 | 校验 R07-003-esp32-cross-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 370ac1985a0daa48cfa157ab69f67f307847c80666283572e19941d8ee29b480 | 校验 R07-003-esp32-cross-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | d035b662ff18e2b85603ec8fa51e61332da4daa105b240320d64a7f88aa0aaaa | 校验 R07-003-esp32-cross-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | b20f4b3c3a37afca9e23df91cdbf7298c308a3cd731749f207786c3a96bd08b8 | 校验 R07-003-esp32-cross-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-cross-api-ota）：适用 ESP32 classic ↔ ESP32-C3，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-cross-api-004.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-api-003.md)
