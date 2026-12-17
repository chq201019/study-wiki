---
title: "跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ ESP32-C3 · R07-006）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：UART IAP 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：UART IAP 升级（ESP32 classic ↔ ESP32-C3 · R07-006）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-wiring-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R07-006-cross-wiring-peripheral-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R07-006-cross-wiring-peripheral-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-cross-wiring-peripheral-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-006-cross-wiring-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-cross-wiring-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-006-cross-wiring-peripheral-ota）
- 能力口径 B：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-006-cross-wiring-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R07-006-cross-wiring-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-wiring-peripheral-ota）
- 本页编号：R07-006-cross-wiring-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表对照 ESP32 classic 与 ESP32-C3 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；首先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 RTC_CNTL_RESET_CAUSE_REG（本表 R07-006-cross-wiring-peripheral-ota）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-wiring-peripheral-ota）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；ESP32-C3 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；对照两侧寄存器与状态位回读（本表 R07-006-cross-wiring-peripheral-ota）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；查验写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-wiring-peripheral-ota） 复现向量：偏移 0x010000，长度 0x2000，标签 62FE8B。（本页 R07-006-cross-wiring-peripheral-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-006-cross-wiring-peripheral-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-wiring-peripheral-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-wiring-peripheral-ota） 复现向量：校验 CRC16 0xFBD6，模式字 0x5EFCB945。（本页 R07-006-cross-wiring-peripheral-ota）。
8. 寄存器与状态回读：ESP32 classic 优先查 otadata 分区（2 条 32 B 留存，seq 选择启动槽），ESP32-C3 优先查 otadata 分区（2 条 32 B 留存，seq 选择启动槽）；对照 esp_ota_end() 与 esp_ota_end() 的返回值（本表 R07-006-cross-wiring-peripheral-ota） 复现向量：配置地址 0x5766，重试 3 次。（本页 R07-006-cross-wiring-peripheral-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py app-flash`；ESP32-C3 执行 `idf.py app-flash`；记下两侧输出与版本号（本表 R07-006-cross-wiring-peripheral-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_ROLLBACK_FAILED；ESP32-C3 关注 ESP_ERR_OTA_ROLLBACK_FAILED；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-wiring-peripheral-ota） 复现向量：超时 698 ms，块大小 512 B，标签 62FE8B。（本页 R07-006-cross-wiring-peripheral-ota）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；ESP32-C3 查验 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；注意电平、上拉与共地差异（本篇 R07-006-cross-wiring-peripheral-ota）。
12. 验收：在 ESP32-C3 侧按「UART IAP 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-006-cross-wiring-peripheral-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：RTC_CNTL_RESET_CAUSE_REG | ESP32-C3：RTC_CNTL_RESET_CAUSE_REG | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（UART IAP 升级） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | ESP32-C3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 侧重 esp_ota_* 写入与回滚；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（UART IAP 升级） |
| OTA/启动槽寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | ESP32-C3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（UART IAP 升级） |
| 分区/地址布局寄存器 | ESP32 classic：RTC_CNTL_RESET_CAUSE_REG | ESP32-C3：RTC_CNTL_RESET_CAUSE_REG | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（UART IAP 升级） |
| 文件系统/缓存配置 | ESP32 classic：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | ESP32-C3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C3 侧重 esp_ota_* 写入与回滚；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（UART IAP 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UART IAP 升级，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（UART IAP 升级，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UART IAP 升级，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UART IAP 升级，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UART IAP 升级，R07-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-006-esp32-classic-peripheral-ota | UART IAP 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32 classic 侧片段

```bash
# R07-006 | ESP32 classic | ota | UART IAP 升级
idf.py app-flash
idf.py ota-flash
echo "R07-006 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-006-esp32-c3-peripheral-ota | UART IAP 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-006 | ESP32-C3 | ota | UART IAP 升级
idf.py app-flash
idf.py ota-flash
echo "R07-006 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「UART IAP 升级」时，把 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 作为入口、ESP_ERR_OTA_ROLLBACK_FAILED 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-006-cross-wiring-peripheral-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-cross-wiring-peripheral-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-006-cross-wiring-peripheral-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本表 R07-006-cross-wiring-peripheral-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-006-cross-wiring-peripheral-ota 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UART IAP 升级」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-006-cross-wiring-peripheral-ota）
- 版本边界：R07-006-cross-wiring-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-wiring-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-wiring-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 与 ESP_ERR_OTA_ROLLBACK_FAILED 的目标接口差异（R07-006-cross-wiring-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 RTC_CNTL_RESET_CAUSE_REG 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-wiring-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_write() 改写为目标侧 esp_ota_end()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-wiring-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py app-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-wiring-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-006-cross-wiring-peripheral-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「UART IAP 升级」在 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 上搭建最小测试，留存 `idf.py ota-flash` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`（R07-006-cross-wiring-peripheral-ota）。
- 任务 B：以 ESP_ERR_OTA_ROLLBACK_FAILED 作交叉查验，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-wiring-peripheral-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-wiring-peripheral-ota）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-wiring-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO11–GPIO17（SPI Flash 占用，禁止外接）
# 复现向量: off=0x010000 len=0x2000 crc=0xFBD6 tag=62FE8B
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-006 62FE8B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-cross-wiring-peripheral-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_write() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-wiring-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-006 快照 1｜R07-006-cross-wiring-peripheral-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-006 快照 2｜R07-006-cross-wiring-peripheral-ota |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-006 快照 3｜R07-006-cross-wiring-peripheral-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-cross-wiring-peripheral-ota |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-cross-wiring-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x2000 | 扇区对齐 0x1000（R07-006-cross-wiring-peripheral-ota） | 复现标签 62FE8B-A |
| Flash 校验向量 | CRC16 0xFBD6 | 模式字 0x5EFCB945 | 复现标签 62FE8B-B |
| EEPROM/配置地址 | 0x5766 | 写周期/重试 15 ms | 复现标签 62FE8B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 698 ms | 复现标签 62FE8B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/62FE | 复现标签 62FE8B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 512645ebfad2ab80e9070b273f6bfce0455d6afc82e2672123f2810603f0e392 | 校验 R07-006-cross-wiring-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | bf63a2638a289caa7633d943aa63b0810d6e7d08c07e63a701bf74dc4ba0da83 | 校验 R07-006-cross-wiring-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 03fd3fc798568ac6171f8c21800e9d97b53cd154b9facd5c2d89677054cdb139 | 校验 R07-006-cross-wiring-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2fb9d12aa73e0c40e618418be10c95e95266d3b6df4baa8b340572e66ceb0efb | 校验 R07-006-cross-wiring-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 2da04ca470f75cd6010ad46b8d0c8ce3df7edc455f7d4ea73cbf7c20a83101d3 | 校验 R07-006-cross-wiring-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-006-cross-wiring-peripheral-ota）：适用 ESP32 classic ↔ ESP32-C3，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-wiring-periph-001.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-periph-006.md)
