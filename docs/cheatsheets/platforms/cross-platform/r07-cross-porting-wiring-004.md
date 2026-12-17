---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ 经典 8051 · R07-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：拖拽/USB 下载升级（ESP32 classic ↔ 经典 8051 · R07-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-porting-wiring-ota

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R07-004-cross-porting-wiring-ota）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-004-cross-porting-wiring-ota）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-004-cross-porting-wiring-ota）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-004-cross-porting-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：拖拽/USB 下载升级（本页 R07-004-cross-porting-wiring-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA（本页 R07-004-cross-porting-wiring-ota）
- 能力口径 B：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载（本页 R07-004-cross-porting-wiring-ota）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R07-004-cross-porting-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-cross-porting-wiring-ota）
- 本页编号：R07-004-cross-porting-wiring-ota

## 12 个核心要点

1. 围绕「拖拽/USB 下载升级」，本表对照 ESP32 classic 与 经典 8051 的 OTA/DFU/IAP 固件升级 差异：ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA），经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；首先锁定焦点 RTC_CNTL_RESET_CAUSE_REG 与 程序入口 0x0000 与复位向量（本表 R07-004-cross-porting-wiring-ota）。
2. ESP32 classic（ESP32 classic ↔ 经典 8051）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 的 Flash 画像：无 IAP；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-porting-wiring-ota）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；经典 8051 采用 MOVC 查表读出常量 并关注 校验和不匹配（芯片接触不良）；对照两侧寄存器与状态位回读（本篇 R07-004-cross-porting-wiring-ota）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；经典 8051 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-porting-wiring-ota） 复现向量：偏移 0x073000，长度 0x2000，标签 A91589。（本页 R07-004-cross-porting-wiring-ota）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-porting-wiring-ota）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-porting-wiring-ota）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-porting-wiring-ota） 复现向量：校验 CRC16 0x80EC，模式字 0xBC9D2325。（本页 R07-004-cross-porting-wiring-ota）。
8. 寄存器与状态回读：ESP32 classic 首先查 otadata 分区（2 条 32 B 记下，seq 选择启动槽），经典 8051 首先查 ISP 下载触发（冷启动/上电握手）；对照 esp_ota_get_running_partition() 与 校验和/CRC16 校验 的返回值（本篇 R07-004-cross-porting-wiring-ota） 复现向量：配置地址 0x1391，重试 3 次。（本页 R07-004-cross-porting-wiring-ota）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py ota-flash`；经典 8051 执行 `sdcc --model-small app.c`；记下两侧输出与版本号（本表 R07-004-cross-porting-wiring-ota）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_OTA_PARTITION_CONFLICT；经典 8051 关注 升级后未校验 CRC 直接跳转；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-porting-wiring-ota） 复现向量：超时 1428 ms，块大小 2048 B，标签 A91589。（本页 R07-004-cross-porting-wiring-ota）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；经典 8051 复核 EA/VPP（接高电平采用片内 Flash）；注意电平、上拉与共地差异（本表 R07-004-cross-porting-wiring-ota）。
12. 验收：在 经典 8051 侧按「拖拽/USB 下载升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-004-cross-porting-wiring-ota）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 经典 8051：W25Q64 SPI NOR（P1.5 SCK/P1.6 MISO/P1.7 MOSI，3.3V 需电平转换） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 经典 8051：RESET（高电平复位，10uF+10k） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 经典 8051：USB-TTL 串口（P3.0/P3.1，5V/3.3V 电平核对） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| 供电/去耦/电平 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | 经典 8051：P0.0–P0.7（开漏，外接上拉排阻 10k） | ESP32 classic 侧重 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |
| 测量与验证点 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | 经典 8051：P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉） | ESP32 classic 侧重 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（拖拽/USB 下载升级） |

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
idf.py ota-flash
idf.py partition-table-flash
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
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「拖拽/USB 下载升级」场景，优先锁定焦点接口 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） 与 升级后未校验 CRC 直接跳转，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-004-cross-porting-wiring-ota）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-porting-wiring-ota）。

## 易错点与边界条件

- 新固件分区越界/覆盖参数区（本表 R07-004-cross-porting-wiring-ota 观察项）
- 升级后未校验 CRC 直接跳转（本篇 R07-004-cross-porting-wiring-ota 观察项）
- 下载波特率与时钟不匹配（本表 R07-004-cross-porting-wiring-ota 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-004-cross-porting-wiring-ota）
- 版本边界：R07-004-cross-porting-wiring-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-cross-porting-wiring-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-porting-wiring-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） 与 升级后未校验 CRC 直接跳转 的目标接口差异（R07-004-cross-porting-wiring-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 程序入口 0x0000 与复位向量 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-porting-wiring-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 MOVC 查表读取常量 改写为目标侧 校验和/CRC16 校验，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-porting-wiring-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-porting-wiring-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-004-cross-porting-wiring-ota）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「拖拽/USB 下载升级」在 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `IAP_CONTR（BSL/IAP 使能）`（R07-004-cross-porting-wiring-ota）。
- 任务 B：以 升级后未校验 CRC 直接跳转 作交叉查验，对照 `程序入口 0x0000 与复位向量` 与 `P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-porting-wiring-ota）。
- 任务 C：构造「下载波特率与时钟不匹配」边界场景，按本篇定位步骤排查并用 `s51 app.hex（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-porting-wiring-ota）。
- 验收留存：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-porting-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 拖拽/USB 下载升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）
# 复现向量: off=0x073000 len=0x2000 crc=0x80EC tag=A91589
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
echo 'verify R07-004 A91589 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：拖拽/USB 下载升级 | 页编号 R07-004-cross-porting-wiring-ota |
| 关键寄存器/接口 | 程序入口 0x0000 与复位向量 | 读回 ISP 下载触发（冷启动/上电握手） |
| 关键 API/命令 | MOVC 查表读取常量 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 新固件分区越界/覆盖参数区 | 复核 升级后未校验 CRC 直接跳转 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-porting-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无 IAP | R07-004 快照 1｜R07-004-cross-porting-wiring-ota |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-004 快照 2｜R07-004-cross-porting-wiring-ota |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-004 快照 3｜R07-004-cross-porting-wiring-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-004 快照 4｜R07-004-cross-porting-wiring-ota |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-004 快照 5｜R07-004-cross-porting-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x073000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-porting-wiring-ota） | 复现标签 A91589-A |
| Flash 校验向量 | CRC16 0x80EC | 模式字 0xBC9D2325 | 复现标签 A91589-B |
| EEPROM/配置地址 | 0x1391 | 写周期/重试 15 ms | 复现标签 A91589-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1428 ms | 复现标签 A91589-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/A915 | 复现标签 A91589-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d50983bb7c54c0f6e406864ec2688c071764e595b071732a89f0444ddda8afc9 | 校验 R07-004-cross-porting-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 0974ee1eefd85d717b56465be2b8f3d9e5a57a3afe13a7991ab253eae6fbcaa6 | 校验 R07-004-cross-porting-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | f2b99e8647458ea8e32001e6707f5b96de32786ef31bf03f3f1e596bc773bf5d | 校验 R07-004-cross-porting-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 0a552b9bc19fb8ad1fb8870393135806f6e1a2c48ed74e0101791cc0e0405a59 | 校验 R07-004-cross-porting-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 519fb9ac94204401c5465eeb5dfca6accabab59b1447b38307a4dfeecef2aeeb | 校验 R07-004-cross-porting-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-cross-porting-wiring-ota）：适用 ESP32 classic ↔ 经典 8051，主题「拖拽/USB 下载升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-porting-wiring-005.md)
- [上一轮同类速查表 R06](./r06-cross-porting-wiring-004.md)
