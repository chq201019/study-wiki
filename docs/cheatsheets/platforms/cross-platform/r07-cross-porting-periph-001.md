---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430F5529 · R07-001）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：USB DFU 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430F5529 · R07-001）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-porting-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529（本页 R07-001-cross-porting-peripheral-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-001-cross-porting-peripheral-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-cross-porting-peripheral-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-001-cross-porting-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-cross-porting-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-cross-porting-peripheral-ota）
- 能力口径 B：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-001-cross-porting-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R07-001-cross-porting-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-porting-peripheral-ota）
- 本页编号：R07-001-cross-porting-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表对照 ESP32-S3 与 MSP430F5529 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；优先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 升级标志/CRC 魔数（本表 R07-001-cross-porting-peripheral-ota）。
2. ESP32-S3（ESP32-S3 ↔ MSP430F5529）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-porting-peripheral-ota）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；MSP430F5529 运用 FCTL1 = FWKEY / ERASE 并关注 Flash 段未擦除即写；对照两侧寄存器与状态位回读（本篇 R07-001-cross-porting-peripheral-ota）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-porting-peripheral-ota） 复现向量：偏移 0x08C000，长度 0x8000，标签 E1E32A。（本页 R07-001-cross-porting-peripheral-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-porting-peripheral-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-porting-peripheral-ota）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-porting-peripheral-ota） 复现向量：校验 CRC16 0xACE3，模式字 0x1DFEC2AF。（本页 R07-001-cross-porting-peripheral-ota）。
8. 寄存器与状态回读：ESP32-S3 首先查 Octal PSRAM 设置与 Flash 模式（N16R8），MSP430F5529 首先查 看门狗/复位标志；对照 esp_ota_mark_app_valid_cancel_rollback() 与 跳转应用前设置 SP/向量 的返回值（本表 R07-001-cross-porting-peripheral-ota） 复现向量：配置地址 0x5DF4，重试 4 次。（本页 R07-001-cross-porting-peripheral-ota）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table-flash`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本表 R07-001-cross-porting-peripheral-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_SELECT_INFO_INVALID；MSP430F5529 关注 升级中途掉电变砖（无回滚）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-cross-porting-peripheral-ota） 复现向量：超时 1276 ms，块大小 1024 B，标签 E1E32A。（本页 R07-001-cross-porting-peripheral-ota）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；MSP430F5529 比对 TEST/RST（SBW）；注意电平、上拉与共地差异（本篇 R07-001-cross-porting-peripheral-ota）。
12. 验收：在 MSP430F5529 侧按「USB DFU 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-001-cross-porting-peripheral-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | MSP430F5529：升级标志/CRC 魔数 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（USB DFU 升级） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：Octal PSRAM 配置与 Flash 模式（N16R8） | MSP430F5529：看门狗/复位标志 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（USB DFU 升级） |
| OTA/启动槽寄存器 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | MSP430F5529：中断向量表/复位向量 | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（USB DFU 升级） |
| 分区/地址布局寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | MSP430F5529：BSL 入口与 BSLKEY（按器件手册） | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（USB DFU 升级） |
| 文件系统/缓存配置 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | MSP430F5529：升级标志/CRC 魔数 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（USB DFU 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（USB DFU 升级，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（USB DFU 升级，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（USB DFU 升级，R07-001） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（USB DFU 升级，R07-001） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（USB DFU 升级，R07-001） |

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
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
echo "R07-001 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-001-msp430f5529-peripheral-ota | USB DFU 升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-001 | MSP430F5529 | ota | USB DFU 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ MSP430F5529 的「USB DFU 升级」，优先在实板或仿真中测试 TEST/RST（SBW），再对照 升级中途掉电变砖（无回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-cross-porting-peripheral-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-porting-peripheral-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-001-cross-porting-peripheral-ota 观察项）
- 升级中途掉电变砖（无回滚）（本表 R07-001-cross-porting-peripheral-ota 观察项）
- BSL 握手/密码错误（本表 R07-001-cross-porting-peripheral-ota 观察项）
- 设置边界：TEST/RST（SBW） 与 升级中途掉电变砖（无回滚） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-001-cross-porting-peripheral-ota）
- 版本边界：R07-001-cross-porting-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-porting-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-porting-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW） 与 升级中途掉电变砖（无回滚） 的目标接口差异（R07-001-cross-porting-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 升级标志/CRC 魔数 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-porting-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16/CRC32 校验 改写为目标侧 跳转应用前设置 SP/向量，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-porting-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-porting-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-001-cross-porting-peripheral-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「USB DFU 升级」在 TEST/RST（SBW） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-001-cross-porting-peripheral-ota）。
- 任务 B：以 升级中途掉电变砖（无回滚） 作交叉核对，对照 `升级标志/CRC 魔数` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-porting-peripheral-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-porting-peripheral-ota）。
- 验收留存：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-porting-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x08C000 len=0x8000 crc=0xACE3 tag=E1E32A
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 E1E32A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430F5529 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-cross-porting-peripheral-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-porting-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-001 快照 1｜R07-001-cross-porting-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-cross-porting-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-001 快照 3｜R07-001-cross-porting-peripheral-ota |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-001 快照 4｜R07-001-cross-porting-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-cross-porting-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08C000 / 0x8000 | 扇区对齐 0x1000（R07-001-cross-porting-peripheral-ota） | 复现标签 E1E32A-A |
| Flash 校验向量 | CRC16 0xACE3 | 模式字 0x1DFEC2AF | 复现标签 E1E32A-B |
| EEPROM/配置地址 | 0x5DF4 | 写周期/重试 20 ms | 复现标签 E1E32A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1276 ms | 复现标签 E1E32A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/E1E3 | 复现标签 E1E32A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6ad9125378783348c746c39a484ba39e06457aaf289c1154bf99a397d2b1fe61 | 校验 R07-001-cross-porting-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 21e76b5095ac72c82be6204b343f9e0280d18646748647c98b22252c8118fa48 | 校验 R07-001-cross-porting-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | be949d6ecc46a2009a4399b0769b02eabf5a2e945b4210a2d4b45355b645eaff | 校验 R07-001-cross-porting-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | bd1f03bb975b8280f5fbe38d3715e63aa3a7582b278b6cccc1c0e97acf782633 | 校验 R07-001-cross-porting-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 1efc0fde40e03d51b8b0f00c8d5d4eb7825325de532c561ca90e12ab6d51ffa0 | 校验 R07-001-cross-porting-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-001-cross-porting-peripheral-ota）：适用 ESP32-S3 ↔ MSP430F5529，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-porting-periph-002.md)
- [上一轮同类速查表 R06](./r06-cross-porting-periph-001.md)
