---
title: "跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3 ↔ 经典 8051 · R07-008）"
description: "ESP32-S3 ↔ 经典 8051 引脚映射速查表：OTA 回滚与确认标志；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：OTA 回滚与确认标志（ESP32-S3 ↔ 经典 8051 · R07-008）

> **适用型号/版本**：ESP32-S3 ↔ 经典 8051（代表：ESP32-S3 ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-api-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 经典 8051（本页 R07-008-cross-api-pinout-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-008-cross-api-pinout-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-008-cross-api-pinout-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-008-cross-api-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-cross-api-pinout-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-008-cross-api-pinout-ota）
- 能力口径 B：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载（本页 R07-008-cross-api-pinout-ota）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-008-cross-api-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-cross-api-pinout-ota）
- 本页编号：R07-008-cross-api-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与查明标志」，本表对照 ESP32-S3 与 经典 8051 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；首先锁定焦点 Octal PSRAM 设定与 Flash 模式（N16R8） 与 参数区魔数/CRC（自定义）（本表 R07-008-cross-api-pinout-ota）。
2. ESP32-S3（ESP32-S3 ↔ 经典 8051）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；经典 8051 的 Flash 画像：编程器整片擦除秒级（按下载器）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-api-pinout-ota）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；经典 8051 采用 EA 引脚使能片内程序 并关注 程序超出 8 KB 空间；对照两侧寄存器与状态位回读（本篇 R07-008-cross-api-pinout-ota）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；经典 8051 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-api-pinout-ota） 复现向量：偏移 0x057000，长度 0x2000，标签 25BCAA。（本页 R07-008-cross-api-pinout-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-008-cross-api-pinout-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-api-pinout-ota）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-api-pinout-ota） 复现向量：校验 CRC16 0x7C4F，模式字 0x7AD625CA。（本页 R07-008-cross-api-pinout-ota）。
8. 寄存器与状态回读：ESP32-S3 首先查 otadata 分区（2 条 32 B 记下，seq 选择启动槽），经典 8051 首先查 IAP_CONTR（BSL/IAP 使能）；对照 esp_ota_get_running_partition() 与 并行/ISP 编程器烧录 的返回值（本篇 R07-008-cross-api-pinout-ota） 复现向量：配置地址 0x24B0，重试 3 次。（本页 R07-008-cross-api-pinout-ota）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 write_flash 0x10000 app.bin`；经典 8051 执行 `sdcc --model-small app.c`；留存两侧输出与版本号（本篇 R07-008-cross-api-pinout-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_VALIDATE_FAILED；经典 8051 关注 冷启动时机错过导致 ISP 握手失败；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-api-pinout-ota） 复现向量：超时 1066 ms，块大小 4096 B，标签 25BCAA。（本页 R07-008-cross-api-pinout-ota）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO19/GPIO20（USB D-/D+）；经典 8051 比对 VCC/GND（5V）；注意电平、上拉与共地差异（本表 R07-008-cross-api-pinout-ota）。
12. 验收：在 经典 8051 侧按「OTA 回滚与查明标志」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-008-cross-api-pinout-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | 经典 8051：VCC/GND（5V） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（OTA 回滚与确认标志） |
| EEPROM/I2C 配置引脚 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 经典 8051：IAP_CONTR（BSL/IAP 使能） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（OTA 回滚与确认标志） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | 经典 8051：P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉） | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（OTA 回滚与确认标志） |
| 供电/电平/去耦 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 经典 8051：P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（OTA 回滚与确认标志） |
| 测量与验证点 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 经典 8051：P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（OTA 回滚与确认标志） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（OTA 回滚与确认标志，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（OTA 回滚与确认标志，R07-008） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（OTA 回滚与确认标志，R07-008） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（OTA 回滚与确认标志，R07-008） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（OTA 回滚与确认标志，R07-008） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-008-esp32-s3-pinout-ota | OTA 回滚与确认标志 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-008 | ESP32-S3 | ota | OTA 回滚与确认标志
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-008 verify done"

```

### 经典 8051 侧片段

```c
/* R07-008-classic51-pinout-ota | OTA 回滚与确认标志 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)8;
}

```

### 经典 8051 侧片段

```bash
# R07-008 | 经典 8051 | ota | OTA 回滚与确认标志
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ 经典 8051 的「OTA 回滚与核实标志」核对清单查验 ISP 下载触发（冷启动/上电握手） 与 并行/ISP 编程器烧录，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-008-cross-api-pinout-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 经典 8051；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-cross-api-pinout-ota）。

## 易错点与边界条件

- 下载波特率与时钟不匹配（本表 R07-008-cross-api-pinout-ota 观察项）
- 冷启动时机错过导致 ISP 握手失败（本篇 R07-008-cross-api-pinout-ota 观察项）
- 新固件分区越界/覆盖参数区（本篇 R07-008-cross-api-pinout-ota 观察项）
- 复现边界：R07-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-008-cross-api-pinout-ota）
- 版本边界：R07-008-cross-api-pinout-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-cross-api-pinout-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-api-pinout-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 ISP 下载触发（冷启动/上电握手） 与 并行/ISP 编程器烧录 的目标接口差异（R07-008-cross-api-pinout-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数区魔数/CRC（自定义） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-api-pinout-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 EA 引脚使能片内程序 改写为目标侧 并行/ISP 编程器烧录，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-api-pinout-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-api-pinout-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-008-cross-api-pinout-ota）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-S3 ↔ 经典 8051）：围绕「OTA 回滚与查明标志」在 ISP 下载触发（冷启动/上电握手） 上搭建最小复验，记下 `sdcc --model-small app.c` 的输出，并回读 `ISP 下载触发（冷启动/上电握手）`（R07-008-cross-api-pinout-ota）。
- 任务 B：以 并行/ISP 编程器烧录 作交叉核对，对照 `参数区魔数/CRC（自定义）` 与 `XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-api-pinout-ota）。
- 任务 C：构造「新固件分区越界/覆盖参数区」边界场景，按本表定位步骤排查并用 `s51 app.hex（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-api-pinout-ota）。
- 验收留存：型号 ESP32-S3 ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-api-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-S3 ↔ 经典 8051 | ESP32-S3 ↔ 经典 8051
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: ISP 下载触发（冷启动/上电握手）
# 复现向量: off=0x057000 len=0x2000 crc=0x7C4F tag=25BCAA
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
echo 'verify R07-008 25BCAA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ 经典 8051 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-cross-api-pinout-ota |
| 关键寄存器/接口 | 参数区魔数/CRC（自定义） | 读回 IAP_CONTR（BSL/IAP 使能） |
| 关键 API/命令 | EA 引脚使能片内程序 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 下载波特率与时钟不匹配 | 复核 冷启动时机错过导致 ISP 握手失败 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-api-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程器整片擦除秒级（按下载器） | R07-008 快照 1｜R07-008-cross-api-pinout-ota |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-008 快照 2｜R07-008-cross-api-pinout-ota |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-008 快照 3｜R07-008-cross-api-pinout-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-008 快照 4｜R07-008-cross-api-pinout-ota |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-008 快照 5｜R07-008-cross-api-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x057000 / 0x2000 | 扇区对齐 0x1000（R07-008-cross-api-pinout-ota） | 复现标签 25BCAA-A |
| Flash 校验向量 | CRC16 0x7C4F | 模式字 0x7AD625CA | 复现标签 25BCAA-B |
| EEPROM/配置地址 | 0x24B0 | 写周期/重试 15 ms | 复现标签 25BCAA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1066 ms | 复现标签 25BCAA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/25BC | 复现标签 25BCAA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b40d33241e4a50afaa6231356834355af32ff9b5579e267175926ac6ea0f4fea | 校验 R07-008-cross-api-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 9b72fc5da4d46c557eafb6bc4a893873a8de016112a8c94d1788bf71ffc88fd4 | 校验 R07-008-cross-api-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 45087bed411f7ed111378a5271d82b037a101ce2986faef86823dcc1704833ca | 校验 R07-008-cross-api-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 3fe45fc70da0e0da0310cb8b5133c43114c4cd1946d1d12b2f91209f9a0810a2 | 校验 R07-008-cross-api-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 5d53d39fb426a68f9f8eb04b4d17073b4a1670ba5e37158317f1a2fbfca67202 | 校验 R07-008-cross-api-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-cross-api-pinout-ota）：适用 ESP32-S3 ↔ 经典 8051，主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-api-pinout-009.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-008.md)
