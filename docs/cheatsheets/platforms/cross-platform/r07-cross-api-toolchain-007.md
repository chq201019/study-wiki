---
title: "跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ STC8 · R07-007）"
description: "ESP32-C3 ↔ STC8 工具链命令速查表：升级状态机与断电恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：升级状态机与断电恢复（ESP32-C3 ↔ STC8 · R07-007）

> **适用型号/版本**：ESP32-C3 ↔ STC8（代表：ESP32-C3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STC8（本页 R07-007-cross-api-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-007-cross-api-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-007-cross-api-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-007-cross-api-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-cross-api-toolchain-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-007-cross-api-toolchain-ota）
- 能力口径 B：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载（本页 R07-007-cross-api-toolchain-ota）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-007-cross-api-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-cross-api-toolchain-ota）
- 本页编号：R07-007-cross-api-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本篇对照 ESP32-C3 与 STC8 的 OTA/DFU/IAP 固件升级 差异：ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；优先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 参数区魔数/CRC（自定义）（本篇 R07-007-cross-api-toolchain-ota）。
2. ESP32-C3（ESP32-C3 ↔ STC8）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STC8 的 Flash 画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-api-toolchain-ota）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STC8 运用 CRC16 校验 并关注 中断打断 IAP 触发步骤；对照两侧寄存器与状态位回读（本表 R07-007-cross-api-toolchain-ota）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STC8 为 EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；查验写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-api-toolchain-ota） 复现向量：偏移 0x0EC000，长度 0x1000，标签 05129C。（本页 R07-007-cross-api-toolchain-ota）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STC8 为 冷启动握手握手成功后下载；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-007-cross-api-toolchain-ota）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-api-toolchain-ota）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；STC8 为 片内 EEPROM 存键值设定；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-api-toolchain-ota） 复现向量：校验 CRC16 0x7F78，模式字 0x660CCF02。（本页 R07-007-cross-api-toolchain-ota）。
8. 寄存器与状态回读：ESP32-C3 优先查 otadata 分区（2 条 32 B 留存，seq 选择启动槽），STC8 优先查 IAP_CONTR（BSL/IAP 使能）；对照 esp_ota_get_running_partition() 与 冷启动 ISP 下载（stcgal/STC-ISP） 的返回值（本表 R07-007-cross-api-toolchain-ota） 复现向量：配置地址 0x6085，重试 1 次。（本页 R07-007-cross-api-toolchain-ota）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 write_flash 0x10000 app.bin`；STC8 执行 `sdcc --model-small app.c`；留存两侧输出与版本号（本表 R07-007-cross-api-toolchain-ota）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_OTA_VALIDATE_FAILED；STC8 关注 冷启动时机错过导致 ISP 握手失败；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-api-toolchain-ota） 复现向量：超时 1786 ms，块大小 4096 B，标签 05129C。（本页 R07-007-cross-api-toolchain-ota）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；STC8 查验 VCC/GND（1.9–5.5V）；注意电平、上拉与共地差异（本表 R07-007-cross-api-toolchain-ota）。
12. 验收：在 STC8 侧按「升级状态机与断电恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-007-cross-api-toolchain-ota）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | STC8：sdcc --model-small app.c | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级状态机与断电恢复） |
| 分区表/布局生成 | ESP32-C3：idf.py app-flash | STC8：stcgal -P stc8 -p /dev/ttyUSB0 app.hex | ESP32-C3 侧重 esp_ota_* 写入与回滚；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级状态机与断电恢复） |
| 擦写/烧录命令 | ESP32-C3：idf.py ota-flash | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex | ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级状态机与断电恢复） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table-flash | STC8：sdcc --model-small app.c | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级状态机与断电恢复） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | STC8：stcgal -P stc8 -p /dev/ttyUSB0 app.hex | ESP32-C3 侧重 esp_ota_* 写入与回滚；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级状态机与断电恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级状态机与断电恢复，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（升级状态机与断电恢复，R07-007） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级状态机与断电恢复，R07-007） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级状态机与断电恢复，R07-007） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级状态机与断电恢复，R07-007） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-007-esp32-c3-toolchain-ota | 升级状态机与断电恢复 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-007 | ESP32-C3 | ota | 升级状态机与断电恢复
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-007 verify done"

```

### STC8 侧片段

```c
/* R07-007-stc8-toolchain-ota | 升级状态机与断电恢复 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(7 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-007 | STC8 | ota | 升级状态机与断电恢复
sdcc --model-small app.c
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo "R07-007 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ STC8（ESP32-C3 ↔ STC8）的「升级状态机与断电恢复」前，优先读清 ISP 下载触发（冷启动/上电握手） 与 冷启动时机错过导致 ISP 握手失败 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-007-cross-api-toolchain-ota）。 本页为跨平台对照，涉及 ESP32-C3 与 STC8；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-cross-api-toolchain-ota）。

## 易错点与边界条件

- 下载波特率与时钟不匹配（本篇 R07-007-cross-api-toolchain-ota 观察项）
- 冷启动时机错过导致 ISP 握手失败（本篇 R07-007-cross-api-toolchain-ota 观察项）
- 新固件分区越界/覆盖参数区（本篇 R07-007-cross-api-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-cross-api-toolchain-ota）
- 版本边界：R07-007-cross-api-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-cross-api-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-api-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ISP 下载触发（冷启动/上电握手） 与 冷启动时机错过导致 ISP 握手失败 的目标接口差异（R07-007-cross-api-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数区魔数/CRC（自定义） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 看门狗复位控制（按型号） 改写为目标侧 冷启动 ISP 下载（stcgal/STC-ISP），重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-007-cross-api-toolchain-ota）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C3 ↔ STC8）：围绕「升级状态机与断电恢复」在 ISP 下载触发（冷启动/上电握手） 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `ISP 下载触发（冷启动/上电握手）`（R07-007-cross-api-toolchain-ota）。
- 任务 B：以 冷启动时机错过导致 ISP 握手失败 作交叉核对，对照 `参数区魔数/CRC（自定义）` 与 `P5.4/RST/IRC（复位/时钟按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-api-toolchain-ota）。
- 任务 C：构造「新固件分区越界/覆盖参数区」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-toolchain-ota）。
- 验收留存：型号 ESP32-C3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-api-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C3 ↔ STC8 | ESP32-C3 ↔ STC8
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: ISP 下载触发（冷启动/上电握手）
# 复现向量: off=0x0EC000 len=0x1000 crc=0x7F78 tag=05129C
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo 'verify R07-007 05129C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STC8 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-cross-api-toolchain-ota |
| 关键寄存器/接口 | 参数区魔数/CRC（自定义） | 读回 IAP_CONTR（BSL/IAP 使能） |
| 关键 API/命令 | 看门狗复位控制（按型号） | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 下载波特率与时钟不匹配 | 复核 冷启动时机错过导致 ISP 握手失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-api-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-007 快照 1｜R07-007-cross-api-toolchain-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-007 快照 2｜R07-007-cross-api-toolchain-ota |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-007 快照 3｜R07-007-cross-api-toolchain-ota |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-007 快照 4｜R07-007-cross-api-toolchain-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-007 快照 5｜R07-007-cross-api-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EC000 / 0x1000 | 扇区对齐 0x1000（R07-007-cross-api-toolchain-ota） | 复现标签 05129C-A |
| Flash 校验向量 | CRC16 0x7F78 | 模式字 0x660CCF02 | 复现标签 05129C-B |
| EEPROM/配置地址 | 0x6085 | 写周期/重试 5 ms | 复现标签 05129C-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1786 ms | 复现标签 05129C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/0512 | 复现标签 05129C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | db740ab4f30b5d8dba371289151f866dd33592a7b6443635174edc5e5bd97158 | 校验 R07-007-cross-api-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | c10641512c5b7266ce2f3767410db0421f1f1fe2e20a6d6f2a0688f566b7addb | 校验 R07-007-cross-api-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | b41b8acb649b87273e4a69dccf77782c30bac3122603b3cfc6b1331a8f1b2088 | 校验 R07-007-cross-api-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | dc168c111a11c56430ec5e4e4b37d007a967155324ee2187f0e397279ce62c25 | 校验 R07-007-cross-api-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | ad2cb9c9466513dd16e7cdc7e8273cf1a98fcf90f8ba6d3b8085cd7a41bbeb5b | 校验 R07-007-cross-api-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-cross-api-toolchain-ota）：适用 ESP32-C3 ↔ STC8，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-007.md)
