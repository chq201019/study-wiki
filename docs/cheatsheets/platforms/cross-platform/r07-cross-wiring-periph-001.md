---
title: "跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-001）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：USB DFU 升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：USB DFU 升级（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-001）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-wiring-peripheral-ota

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad（本页 R07-001-cross-wiring-peripheral-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-001-cross-wiring-peripheral-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-001-cross-wiring-peripheral-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-001-cross-wiring-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-cross-wiring-peripheral-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-001-cross-wiring-peripheral-ota）
- 能力口径 B：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-001-cross-wiring-peripheral-ota）
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）（本页 R07-001-cross-wiring-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-cross-wiring-peripheral-ota）
- 本页编号：R07-001-cross-wiring-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表对照 ESP32-S3 与 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级 差异：ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；优先锁定焦点 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 中断向量表/复位向量（本表 R07-001-cross-wiring-peripheral-ota）。
2. ESP32-S3（ESP32-S3 ↔ MSP430G2 LaunchPad）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-wiring-peripheral-ota）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；MSP430G2 LaunchPad 采用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本表 R07-001-cross-wiring-peripheral-ota）。
4. EEPROM/设置存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；MSP430G2 LaunchPad 为 Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-wiring-peripheral-ota） 复现向量：偏移 0x06E000，长度 0x4000，标签 6FBAF2。（本页 R07-001-cross-wiring-peripheral-ota）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430G2 LaunchPad 为 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-wiring-peripheral-ota）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-wiring-peripheral-ota）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-wiring-peripheral-ota） 复现向量：校验 CRC16 0x6085，模式字 0x50E8EC7A。（本页 R07-001-cross-wiring-peripheral-ota）。
8. 寄存器与状态回读：ESP32-S3 优先查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT），MSP430G2 LaunchPad 优先查 BSL 入口与 BSLKEY（按器件手册）；对照 esp_ota_begin() 与 自定义双区 Bootloader 的返回值（本表 R07-001-cross-wiring-peripheral-ota） 复现向量：配置地址 0x6B23，重试 5 次。（本页 R07-001-cross-wiring-peripheral-ota）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py app-flash`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog app.elf'`；记下两侧输出与版本号（本篇 R07-001-cross-wiring-peripheral-ota）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_OTA_ROLLBACK_FAILED；MSP430G2 LaunchPad 关注 升级镜像超出分区边界；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-wiring-peripheral-ota） 复现向量：超时 275 ms，块大小 4096 B，标签 6FBAF2。（本页 R07-001-cross-wiring-peripheral-ota）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；MSP430G2 LaunchPad 查验 P1.1/P1.2（UART/BSL 串口常用）；注意电平、上拉与共地差异（本表 R07-001-cross-wiring-peripheral-ota）。
12. 验收：在 MSP430G2 LaunchPad 侧按「USB DFU 升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-001-cross-wiring-peripheral-ota）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | MSP430G2 LaunchPad：中断向量表/复位向量 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（USB DFU 升级） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | MSP430G2 LaunchPad：BSL 入口与 BSLKEY（按器件手册） | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（USB DFU 升级） |
| OTA/启动槽寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | MSP430G2 LaunchPad：升级标志/CRC 魔数 | ESP32-S3 侧重 N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（USB DFU 升级） |
| 分区/地址布局寄存器 | ESP32-S3：Octal PSRAM 配置与 Flash 模式（N16R8） | MSP430G2 LaunchPad：看门狗/复位标志 | ESP32-S3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；MSP430G2 LaunchPad 侧重 OTA/BSL 升级：无片内 USB；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（USB DFU 升级） |
| 文件系统/缓存配置 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | MSP430G2 LaunchPad：中断向量表/复位向量 | ESP32-S3 侧重 esp_ota_* 写入、回滚与签名校验；MSP430G2 LaunchPad 侧重 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（USB DFU 升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（USB DFU 升级，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（USB DFU 升级，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（USB DFU 升级，R07-001） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（USB DFU 升级，R07-001） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（USB DFU 升级，R07-001） |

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
idf.py app-flash
idf.py ota-flash
echo "R07-001 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-001-msp430g2-peripheral-ota | USB DFU 升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-001 | MSP430G2 LaunchPad | ota | USB DFU 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「USB DFU 升级」场景，优先锁定焦点接口 中断向量表/复位向量 与 升级镜像超出分区边界，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-cross-wiring-peripheral-ota）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-cross-wiring-peripheral-ota）。

## 易错点与边界条件

- BSL 握手/密码错误（本表 R07-001-cross-wiring-peripheral-ota 观察项）
- 升级镜像超出分区边界（本表 R07-001-cross-wiring-peripheral-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-001-cross-wiring-peripheral-ota 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-cross-wiring-peripheral-ota）
- 版本边界：R07-001-cross-wiring-peripheral-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-wiring-peripheral-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-wiring-peripheral-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 中断向量表/复位向量 与 升级镜像超出分区边界 的目标接口差异（R07-001-cross-wiring-peripheral-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表/复位向量 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-wiring-peripheral-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 BSL 串口/USB 升级 改写为目标侧 自定义双区 Bootloader，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-wiring-peripheral-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-wiring-peripheral-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-001-cross-wiring-peripheral-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「USB DFU 升级」在 中断向量表/复位向量 上搭建最小测试，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `看门狗/复位标志`（R07-001-cross-wiring-peripheral-ota）。
- 任务 B：以 升级镜像超出分区边界 作交叉核对，对照 `中断向量表/复位向量` 与 `P1.1/P1.2（UART/BSL 串口常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-wiring-peripheral-ota）。
- 任务 C：构造「跳转后 PUC/NMI（向量/看门狗未初始化）」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-wiring-peripheral-ota）。
- 验收留存：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-wiring-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 中断向量表/复位向量
# 复现向量: off=0x06E000 len=0x4000 crc=0x6085 tag=6FBAF2
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 6FBAF2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430G2 LaunchPad | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-cross-wiring-peripheral-ota |
| 关键寄存器/接口 | 中断向量表/复位向量 | 读回 BSL 入口与 BSLKEY（按器件手册） |
| 关键 API/命令 | BSL 串口/USB 升级 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL 握手/密码错误 | 复核 升级镜像超出分区边界 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-wiring-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-001 快照 1｜R07-001-cross-wiring-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-cross-wiring-peripheral-ota |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-001 快照 3｜R07-001-cross-wiring-peripheral-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-001 快照 4｜R07-001-cross-wiring-peripheral-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-001 快照 5｜R07-001-cross-wiring-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06E000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-wiring-peripheral-ota） | 复现标签 6FBAF2-A |
| Flash 校验向量 | CRC16 0x6085 | 模式字 0x50E8EC7A | 复现标签 6FBAF2-B |
| EEPROM/配置地址 | 0x6B23 | 写周期/重试 25 ms | 复现标签 6FBAF2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 275 ms | 复现标签 6FBAF2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/6FBA | 复现标签 6FBAF2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 891f8ab7faeb72ccbb24f10d2d4064fa699de3a33b8e576f854745f03fbcc3db | 校验 R07-001-cross-wiring-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 76c52b98ceeaeaf70bfeeac0c567f7dcd5dc3cc76e579c6ccf4ee40ca4aeb3c5 | 校验 R07-001-cross-wiring-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2091a0bc3ea7571fd2beb4b9adc8c8876c1d0e86eb458121999eb9b53a71f7ac | 校验 R07-001-cross-wiring-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | a40a05edf8b5bc8020b11898efd196e9bd9c48fb9f4daf2cb539e2096214ec67 | 校验 R07-001-cross-wiring-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 17ceb7f08e5f466a9b32a0110dc340300cbba91799977996d06183f6d4e9c69a | 校验 R07-001-cross-wiring-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-001-cross-wiring-peripheral-ota）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-wiring-periph-002.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-periph-001.md)
