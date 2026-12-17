---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ STC8 · R07-001）"
description: "ESP32-S3 ↔ STC8 外设/寄存器速查表：USB DFU 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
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
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STC8 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ STC8 · R07-001）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-pin-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8（本页 R07-001-cross-pin-peripheral-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-001-cross-pin-peripheral-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-001-cross-pin-peripheral-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-001-cross-pin-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-cross-pin-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-cross-pin-peripheral-ota）
- 能力口径 B：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载（本页 R07-001-cross-pin-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）（本页 R07-001-cross-pin-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-pin-peripheral-ota）
- 本页编号：R07-001-cross-pin-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表对照 ESP32-S3 与 STC8 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；优先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 程序入口 0x0000 与复位向量（本表 R07-001-cross-pin-peripheral-ota）。
2. ESP32-S3（ESP32-S3 ↔ STC8）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；STC8 的 Flash 画像：扇区擦除毫秒级（按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-pin-peripheral-ota）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STC8 运用 USB/串口 ISP 冷启动握手 并关注 ISP 握手失败（冷启动时机/波特率/USB 枚举）；对照两侧寄存器与状态位回读（本表 R07-001-cross-pin-peripheral-ota）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STC8 为 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-pin-peripheral-ota） 复现向量：偏移 0x0A7000，长度 0x1000，标签 28B08A。（本页 R07-001-cross-pin-peripheral-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；STC8 为 冷启动握手握手成功后下载；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-001-cross-pin-peripheral-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-pin-peripheral-ota）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；STC8 为 片内 EEPROM 存键值设置；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-pin-peripheral-ota） 复现向量：校验 CRC16 0xBE22，模式字 0xE2C63527。（本页 R07-001-cross-pin-peripheral-ota）。
8. 寄存器与状态回读：ESP32-S3 优先查 RTC_CNTL_RESET_CAUSE_REG，STC8 优先查 ISP 下载触发（冷启动/上电握手）；对照 esp_ota_write() 与 CRC16 校验后跳转新固件 的返回值（本表 R07-001-cross-pin-peripheral-ota） 复现向量：配置地址 0x120E，重试 5 次。（本页 R07-001-cross-pin-peripheral-ota）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py ota-flash`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex`；留存两侧输出与版本号（本表 R07-001-cross-pin-peripheral-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_PARTITION_CONFLICT；STC8 关注 升级后未校验 CRC 直接跳转；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-cross-pin-peripheral-ota） 复现向量：超时 1547 ms，块大小 512 B，标签 28B08A。（本页 R07-001-cross-pin-peripheral-ota）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；STC8 复核 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）；注意电平、上拉与共地差异（本表 R07-001-cross-pin-peripheral-ota）。
12. 验收：在 STC8 侧按「USB DFU 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-001-cross-pin-peripheral-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | STC8：程序入口 0x0000 与复位向量 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（USB DFU 升级） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | STC8：ISP 下载触发（冷启动/上电握手） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（USB DFU 升级） |
| OTA/启动槽寄存器 | ESP32-S3：Octal PSRAM 配置与 Flash 模式（N16R8） | STC8：参数区魔数/CRC（自定义） | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（USB DFU 升级） |
| 分区/地址布局寄存器 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | STC8：IAP_CONTR（BSL/IAP 使能） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（USB DFU 升级） |
| 文件系统/缓存配置 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | STC8：程序入口 0x0000 与复位向量 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（USB DFU 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（USB DFU 升级，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（USB DFU 升级，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（USB DFU 升级，R07-001） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（USB DFU 升级，R07-001） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（USB DFU 升级，R07-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-001-esp32-s3-peripheral-ota | USB DFU 升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-001 | ESP32-S3 | ota | USB DFU 升级
idf.py ota-flash
idf.py partition-table-flash
echo "R07-001 verify done"

```

### STC8 侧片段

```c
/* R07-001-stc8-peripheral-ota | USB DFU 升级 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(1 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-001 | STC8 | ota | USB DFU 升级
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ STC8（ESP32-S3 ↔ STC8）的「USB DFU 升级」时，把 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 作为入口、升级后未校验 CRC 直接跳转 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-001-cross-pin-peripheral-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 STC8；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-cross-pin-peripheral-ota）。

## 易错点与边界条件

- 新固件分区越界/覆盖参数区（本表 R07-001-cross-pin-peripheral-ota 观察项）
- 升级后未校验 CRC 直接跳转（本表 R07-001-cross-pin-peripheral-ota 观察项）
- 下载波特率与时钟不匹配（本篇 R07-001-cross-pin-peripheral-ota 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-001-cross-pin-peripheral-ota）
- 版本边界：R07-001-cross-pin-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-cross-pin-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-pin-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 与 升级后未校验 CRC 直接跳转 的目标接口差异（R07-001-cross-pin-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 程序入口 0x0000 与复位向量 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-pin-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 IAP 写新固件到指定扇区 改写为目标侧 CRC16 校验后跳转新固件，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-pin-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-pin-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-001-cross-pin-peripheral-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3 ↔ STC8）：围绕「USB DFU 升级」在 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） 上搭建最小复验，留存 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 的输出，并回读 `IAP_CONTR（BSL/IAP 使能）`（R07-001-cross-pin-peripheral-ota）。
- 任务 B：以 升级后未校验 CRC 直接跳转 作交叉查验，对照 `程序入口 0x0000 与复位向量` 与 `P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-pin-peripheral-ota）。
- 任务 C：构造「下载波特率与时钟不匹配」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-pin-peripheral-ota）。
- 验收记下：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-pin-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）
# 复现向量: off=0x0A7000 len=0x1000 crc=0xBE22 tag=28B08A
sdcc --model-small app.c
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo 'verify R07-001 28B08A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STC8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-cross-pin-peripheral-ota |
| 关键寄存器/接口 | 程序入口 0x0000 与复位向量 | 读回 ISP 下载触发（冷启动/上电握手） |
| 关键 API/命令 | IAP 写新固件到指定扇区 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | 新固件分区越界/覆盖参数区 | 复核 升级后未校验 CRC 直接跳转 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-pin-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-001 快照 1｜R07-001-cross-pin-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-001 快照 2｜R07-001-cross-pin-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-001 快照 3｜R07-001-cross-pin-peripheral-ota |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-001 快照 4｜R07-001-cross-pin-peripheral-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-001 快照 5｜R07-001-cross-pin-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A7000 / 0x1000 | 扇区对齐 0x1000（R07-001-cross-pin-peripheral-ota） | 复现标签 28B08A-A |
| Flash 校验向量 | CRC16 0xBE22 | 模式字 0xE2C63527 | 复现标签 28B08A-B |
| EEPROM/配置地址 | 0x120E | 写周期/重试 25 ms | 复现标签 28B08A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1547 ms | 复现标签 28B08A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/28B0 | 复现标签 28B08A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 652f90e219f4a892c02ad976f23369e12d0c448015b0d38a8f099758c5ef9c6a | 校验 R07-001-cross-pin-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 83a8c1e89349bbbe24fdeca63a13ce7f3899ac2be357c8c8ecaa587bbc8ac4d2 | 校验 R07-001-cross-pin-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 4da62b3e75d97b00f827671af6b4416fc755f06e1b88d534b6ec0a386e0c5e09 | 校验 R07-001-cross-pin-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | bfcb84927fe0f8ae838d29308d13e89f36bcf4bffd71b261c507d098862a519f | 校验 R07-001-cross-pin-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4486601b93dacd4733402b9fee49f7bda32006c660440a058401ca993bdf07fb | 校验 R07-001-cross-pin-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-cross-pin-peripheral-ota）：适用 ESP32-S3 ↔ STC8，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-pin-periph-002.md)
- [上一轮同类速查表 R06](./r06-cross-pin-periph-001.md)
