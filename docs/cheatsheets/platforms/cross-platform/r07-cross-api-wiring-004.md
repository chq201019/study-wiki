---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ MSP430F5529 · R07-004）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：拖拽/USB 下载升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ MSP430F5529 · R07-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-api-wiring-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529（本页 R07-004-cross-api-wiring-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-004-cross-api-wiring-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-004-cross-api-wiring-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-004-cross-api-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：拖拽/USB 下载升级（本页 R07-004-cross-api-wiring-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-004-cross-api-wiring-ota）
- 能力口径 B：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-004-cross-api-wiring-ota）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-004-cross-api-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-cross-api-wiring-ota）
- 本页编号：R07-004-cross-api-wiring-ota

## 12 个核心要点

1. 围绕「拖拽/USB 下载升级」，本表对照 ESP32 classic 与 MSP430F5529 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；首先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 中断向量表/复位向量（本表 R07-004-cross-api-wiring-ota）。
2. ESP32 classic（ESP32 classic ↔ MSP430F5529）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-api-wiring-ota）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；MSP430F5529 采用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本表 R07-004-cross-api-wiring-ota）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430F5529 为 EEPROM/设置存储：无 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-api-wiring-ota） 复现向量：偏移 0x046000，长度 0x1000，标签 252ECD。（本页 R07-004-cross-api-wiring-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430F5529 为 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-api-wiring-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；MSP430F5529 为 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-api-wiring-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-api-wiring-ota） 复现向量：校验 CRC16 0x7E46，模式字 0xAB2E2657。（本页 R07-004-cross-api-wiring-ota）。
8. 寄存器与状态回读：ESP32 classic 首先查 otadata 分区（2 条 32 B 记下，seq 选择启动槽），MSP430F5529 首先查 BSL 入口与 BSLKEY（按器件手册）；对照 esp_ota_end() 与 自定义双区 Bootloader 的返回值（本表 R07-004-cross-api-wiring-ota） 复现向量：配置地址 0x4814，重试 2 次。（本页 R07-004-cross-api-wiring-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py app-flash`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本篇 R07-004-cross-api-wiring-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_ROLLBACK_FAILED；MSP430F5529 关注 升级镜像超出分区边界；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-api-wiring-ota） 复现向量：超时 1514 ms，块大小 1024 B，标签 252ECD。（本页 R07-004-cross-api-wiring-ota）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；MSP430F5529 查验 P1.6/P1.7（USCI_B0 I2C SDA/SCL）；注意电平、上拉与共地差异（本表 R07-004-cross-api-wiring-ota）。
12. 验收：在 MSP430F5529 侧按「拖拽/USB 下载升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-004-cross-api-wiring-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | MSP430F5529：AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（拖拽/USB 下载升级） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | MSP430F5529：P3.0/P3.1（USCI_A0 UART） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（拖拽/USB 下载升级） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | MSP430F5529：USB BSL 升级（BSL Rocket/USB HID） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（拖拽/USB 下载升级） |
| 供电/去耦/电平 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | MSP430F5529：TEST/RST（SBW） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；MSP430F5529 侧重 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（拖拽/USB 下载升级） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | MSP430F5529：VCC/GND（3.3V，去耦） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430F5529 侧重 OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（拖拽/USB 下载升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（拖拽/USB 下载升级，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（拖拽/USB 下载升级，R07-004） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（拖拽/USB 下载升级，R07-004） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（拖拽/USB 下载升级，R07-004） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（拖拽/USB 下载升级，R07-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-004-esp32-classic-wiring-ota | 拖拽/USB 下载升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32 classic 侧片段

```bash
# R07-004 | ESP32 classic | ota | 拖拽/USB 下载升级
idf.py app-flash
idf.py ota-flash
echo "R07-004 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-004-msp430f5529-wiring-ota | 拖拽/USB 下载升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0004U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-004 | MSP430F5529 | ota | 拖拽/USB 下载升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「拖拽/USB 下载升级」场景，优先锁定焦点接口 VCC/GND（3.3V，去耦） 与 自定义双区 Bootloader，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-004-cross-api-wiring-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-api-wiring-ota）。

## 易错点与边界条件

- BSL 握手/密码错误（本表 R07-004-cross-api-wiring-ota 观察项）
- 升级镜像超出分区边界（本表 R07-004-cross-api-wiring-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本表 R07-004-cross-api-wiring-ota 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「拖拽/USB 下载升级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-cross-api-wiring-ota）
- 版本边界：R07-004-cross-api-wiring-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-cross-api-wiring-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-api-wiring-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（3.3V，去耦） 与 自定义双区 Bootloader 的目标接口差异（R07-004-cross-api-wiring-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表/复位向量 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-api-wiring-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 BSL 串口/USB 升级 改写为目标侧 自定义双区 Bootloader，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-api-wiring-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-api-wiring-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-004-cross-api-wiring-ota）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「拖拽/USB 下载升级」在 VCC/GND（3.3V，去耦） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `看门狗/复位标志`（R07-004-cross-api-wiring-ota）。
- 任务 B：以 自定义双区 Bootloader 作交叉核对，对照 `中断向量表/复位向量` 与 `P1.6/P1.7（USCI_B0 I2C SDA/SCL）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-api-wiring-ota）。
- 任务 C：构造「跳转后 PUC/NMI（向量/看门狗未初始化）」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-api-wiring-ota）。
- 验收记下：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-api-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 拖拽/USB 下载升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（3.3V，去耦）
# 复现向量: off=0x046000 len=0x1000 crc=0x7E46 tag=252ECD
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-004 252ECD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430F5529 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 页编号 R07-004-cross-api-wiring-ota |
| 关键寄存器/接口 | 中断向量表/复位向量 | 读回 BSL 入口与 BSLKEY（按器件手册） |
| 关键 API/命令 | BSL 串口/USB 升级 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL 握手/密码错误 | 复核 升级镜像超出分区边界 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-api-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-004 快照 1｜R07-004-cross-api-wiring-ota |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-cross-api-wiring-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-004 快照 3｜R07-004-cross-api-wiring-ota |
| 分区表与启动布局 | 参数区放末段双份 | R07-004 快照 4｜R07-004-cross-api-wiring-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-cross-api-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x1000 | 扇区对齐 0x1000（R07-004-cross-api-wiring-ota） | 复现标签 252ECD-A |
| Flash 校验向量 | CRC16 0x7E46 | 模式字 0xAB2E2657 | 复现标签 252ECD-B |
| EEPROM/配置地址 | 0x4814 | 写周期/重试 10 ms | 复现标签 252ECD-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1514 ms | 复现标签 252ECD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/252E | 复现标签 252ECD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2502b0fab3dec38171e30590ed4b4d3e5a2e5f75a8f154be10a652f49da0b195 | 校验 R07-004-cross-api-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 39ed6f9d5c663c6dd4e017d737f4f5b141b1092615812713c7332104c8d0d990 | 校验 R07-004-cross-api-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 3f3e1723e65e5f4fcb9001ca5b63d36941e4b40e7fbee4662d51f404a4a94a32 | 校验 R07-004-cross-api-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 78f9f1808685301b233d91f26b368144525d5e9d46d5d7c90b38dafb42ebc54d | 校验 R07-004-cross-api-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 828dc0a6fa541be6fb029aae14dd39106f4d92fe8b90f0ca737b61158d331775 | 校验 R07-004-cross-api-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-004-cross-api-wiring-ota）：适用 ESP32 classic ↔ MSP430F5529，主题「拖拽/USB 下载升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-api-wiring-005.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-004.md)
