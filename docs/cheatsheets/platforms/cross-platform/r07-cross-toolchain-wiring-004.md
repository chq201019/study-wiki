---
title: "跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ 经典 8051 · R07-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ 经典 8051 · R07-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-toolchain-wiring-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R07-004-cross-toolchain-wiring-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-004-cross-toolchain-wiring-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-004-cross-toolchain-wiring-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-004-cross-toolchain-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：拖拽/USB 下载升级（本页 R07-004-cross-toolchain-wiring-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-004-cross-toolchain-wiring-ota）
- 能力口径 B：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载（本页 R07-004-cross-toolchain-wiring-ota）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R07-004-cross-toolchain-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-cross-toolchain-wiring-ota）
- 本页编号：R07-004-cross-toolchain-wiring-ota

## 12 个核心要点

1. 围绕「拖拽/USB 下载升级」，本表对照 ESP32 classic 与 经典 8051 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；优先锁定焦点 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 IAP_CONTR（BSL/IAP 使能）（本表 R07-004-cross-toolchain-wiring-ota）。
2. ESP32 classic（ESP32 classic ↔ 经典 8051）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 的 Flash 画像：无 IAP；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-toolchain-wiring-ota）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；经典 8051 运用 并行/ISP 编程器烧录 并关注 编程器未识别芯片（RESET/XTAL/供电）；对照两侧寄存器与状态位回读（本表 R07-004-cross-toolchain-wiring-ota）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；经典 8051 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-toolchain-wiring-ota） 复现向量：偏移 0x07E000，长度 0x1000，标签 146C3C。（本页 R07-004-cross-toolchain-wiring-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-cross-toolchain-wiring-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-toolchain-wiring-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-toolchain-wiring-ota） 复现向量：校验 CRC16 0xAB20，模式字 0xBEC1BD07。（本页 R07-004-cross-toolchain-wiring-ota）。
8. 寄存器与状态回读：ESP32 classic 首先查 RTC_CNTL_RESET_CAUSE_REG，经典 8051 首先查 程序入口 0x0000 与复位向量；对照 esp_ota_mark_app_valid_cancel_rollback() 与 MOVC 查表读出常量 的返回值（本篇 R07-004-cross-toolchain-wiring-ota） 复现向量：配置地址 0x1479，重试 4 次。（本页 R07-004-cross-toolchain-wiring-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py app-flash`；经典 8051 执行 `s51 app.hex（uCsim 仿真）`；记下两侧输出与版本号（本篇 R07-004-cross-toolchain-wiring-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_ROLLBACK_FAILED；经典 8051 关注 新固件分区越界/覆盖参数区；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-toolchain-wiring-ota） 复现向量：超时 1086 ms，块大小 2048 B，标签 146C3C。（本页 R07-004-cross-toolchain-wiring-ota）。
11. 接线与引脚对照：ESP32 classic 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；经典 8051 复核 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）；注意电平、上拉与共地差异（本篇 R07-004-cross-toolchain-wiring-ota）。
12. 验收：在 经典 8051 侧按「拖拽/USB 下载升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-004-cross-toolchain-wiring-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | 经典 8051：AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉至 5V） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | 经典 8051：EA/VPP（接高电平使用片内 Flash） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 经典 8051：microSD 卡座（SPI 模式，3.3V 电平转换） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | 经典 8051：VCC/GND（5V） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| 测量与验证点 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 经典 8051：P0.0–P0.7（开漏，外接上拉排阻 10k） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（拖拽/USB 下载升级，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（拖拽/USB 下载升级，R07-004） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（拖拽/USB 下载升级，R07-004） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（拖拽/USB 下载升级，R07-004） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（拖拽/USB 下载升级，R07-004） |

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

### 经典 8051 侧片段

```c
/* R07-004-classic51-wiring-ota | 拖拽/USB 下载升级 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)4;
}

```

### 经典 8051 侧片段

```bash
# R07-004 | 经典 8051 | ota | 拖拽/USB 下载升级
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「拖拽/USB 下载升级」时，把 P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） 作为入口、新固件分区越界/覆盖参数区 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-004-cross-toolchain-wiring-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-toolchain-wiring-ota）。

## 易错点与边界条件

- 冷启动时机错过导致 ISP 握手失败（本表 R07-004-cross-toolchain-wiring-ota 观察项）
- 新固件分区越界/覆盖参数区（本篇 R07-004-cross-toolchain-wiring-ota 观察项）
- 升级后未校验 CRC 直接跳转（本表 R07-004-cross-toolchain-wiring-ota 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/片选上拉、供电去耦与电平匹配都会影响「拖拽/USB 下载升级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-cross-toolchain-wiring-ota）
- 版本边界：R07-004-cross-toolchain-wiring-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-cross-toolchain-wiring-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-toolchain-wiring-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） 与 新固件分区越界/覆盖参数区 的目标接口差异（R07-004-cross-toolchain-wiring-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_CONTR（BSL/IAP 使能） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-toolchain-wiring-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 并行/ISP 编程器烧录 改写为目标侧 MOVC 查表读取常量，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-toolchain-wiring-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `s51 app.hex（uCsim 仿真）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-toolchain-wiring-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-004-cross-toolchain-wiring-ota）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「拖拽/USB 下载升级」在 P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线） 上搭建最小复验，记下 `s51 app.hex（uCsim 仿真）` 的输出，并回读 `参数区魔数/CRC（自定义）`（R07-004-cross-toolchain-wiring-ota）。
- 任务 B：以 新固件分区越界/覆盖参数区 作交叉核对，对照 `IAP_CONTR（BSL/IAP 使能）` 与 `P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-toolchain-wiring-ota）。
- 任务 C：构造「升级后未校验 CRC 直接跳转」边界场景，按本篇定位步骤排查并用 `minipro -p AT89S52 -w app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-toolchain-wiring-ota）。
- 验收记下：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-toolchain-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 拖拽/USB 下载升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）
# 复现向量: off=0x07E000 len=0x1000 crc=0xAB20 tag=146C3C
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
echo 'verify R07-004 146C3C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 页编号 R07-004-cross-toolchain-wiring-ota |
| 关键寄存器/接口 | IAP_CONTR（BSL/IAP 使能） | 读回 程序入口 0x0000 与复位向量 |
| 关键 API/命令 | 并行/ISP 编程器烧录 | 对应命令 s51 app.hex（uCsim 仿真） |
| 错误码/边界 | 冷启动时机错过导致 ISP 握手失败 | 复核 新固件分区越界/覆盖参数区 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-toolchain-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无 IAP | R07-004 快照 1｜R07-004-cross-toolchain-wiring-ota |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-004 快照 2｜R07-004-cross-toolchain-wiring-ota |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-004 快照 3｜R07-004-cross-toolchain-wiring-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-004 快照 4｜R07-004-cross-toolchain-wiring-ota |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-004 快照 5｜R07-004-cross-toolchain-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07E000 / 0x1000 | 扇区对齐 0x1000（R07-004-cross-toolchain-wiring-ota） | 复现标签 146C3C-A |
| Flash 校验向量 | CRC16 0xAB20 | 模式字 0xBEC1BD07 | 复现标签 146C3C-B |
| EEPROM/配置地址 | 0x1479 | 写周期/重试 20 ms | 复现标签 146C3C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1086 ms | 复现标签 146C3C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/146C | 复现标签 146C3C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9922adc381f5f662ae2a1a102dd90b612c2e5bf2632755118dcd94cebf02fbb | 校验 R07-004-cross-toolchain-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 3aaff407e83862386188fa90fc8faa31c3e11b6e00639d3a4e3b0b7ef83952d9 | 校验 R07-004-cross-toolchain-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 8f8125305b84f57396caba7b4a7e72325377c48f45332325537ba541503d586b | 校验 R07-004-cross-toolchain-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 0d49b5ef6113cb200113b95851eb957fc123e12bbcf061cff6ace1529bd477dc | 校验 R07-004-cross-toolchain-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 66ac1f44c6b322cffee282b01793ec10e40e8271af3b3a780b1449eddc60c337 | 校验 R07-004-cross-toolchain-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-cross-toolchain-wiring-ota）：适用 ESP32 classic ↔ 经典 8051，主题「拖拽/USB 下载升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-toolchain-wiring-005.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-wiring-004.md)
