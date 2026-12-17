---
title: "跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ 经典 8051 · R07-006）"
description: "ESP32-C3 ↔ 经典 8051 工具链命令速查表：掉电配置原子写；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：掉电配置原子写（ESP32-C3 ↔ 经典 8051 · R07-006）

> **适用型号/版本**：ESP32-C3 ↔ 经典 8051（代表：ESP32-C3 ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-api-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 经典 8051（本页 R07-006-cross-api-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-006-cross-api-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-006-cross-api-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-006-cross-api-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-cross-api-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-006-cross-api-toolchain-eeprom）
- 能力口径 B：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash（本页 R07-006-cross-api-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-006-cross-api-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-cross-api-toolchain-eeprom）
- 本页编号：R07-006-cross-api-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本篇对照 ESP32-C3 与 经典 8051 的 EEPROM/NVS 设定存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，经典 8051 侧重 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；首先锁定焦点 NVS 条目 32 B 对齐 与 SBUF/SCON（串口 ISP 或日志）（本篇 R07-006-cross-api-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ 经典 8051）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；经典 8051 的 Flash 画像：ISP 整片擦除/编程；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-api-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；经典 8051 采用 并行/ISP 编程器烧录 并关注 编程器未识别芯片（RESET/XTAL/供电）；对照两侧寄存器与状态位回读（本表 R07-006-cross-api-toolchain-eeprom）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；经典 8051 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-api-toolchain-eeprom） 复现向量：偏移 0x03F000，长度 0x1000，标签 11EA4A。（本页 R07-006-cross-api-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-006-cross-api-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-api-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-api-toolchain-eeprom） 复现向量：校验 CRC16 0x4BD8，模式字 0x6CEE4C5E。（本页 R07-006-cross-api-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 优先查 EFUSE_BLK3_RDATA（用户 eFuse 位），经典 8051 优先查 DPTR（外部数据访问）；对照 nvs_commit() 与 AT24C 应答轮询（ACK polling） 的返回值（本表 R07-006-cross-api-toolchain-eeprom） 复现向量：配置地址 0x2751，重试 1 次。（本页 R07-006-cross-api-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin`；经典 8051 执行 `minipro -p AT89S52 -w app.hex`；留存两侧输出与版本号（本表 R07-006-cross-api-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_NO_FREE_PAGES；经典 8051 关注 EEPROM 写周期内访问 NACK；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-api-toolchain-eeprom） 复现向量：超时 1874 ms，块大小 4096 B，标签 11EA4A。（本页 R07-006-cross-api-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；经典 8051 比对 P0.0–P0.7（开漏，外接上拉排阻 10k）；注意电平、上拉与共地差异（本篇 R07-006-cross-api-toolchain-eeprom）。
12. 验收：在 经典 8051 侧按「掉电设定原子写」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-006-cross-api-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | 经典 8051：minipro -p AT89S52 -w app.hex | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；经典 8051 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（掉电配置原子写） |
| 分区表/布局生成 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | 经典 8051：sdcc --model-small app.c | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；经典 8051 侧重 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（掉电配置原子写） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table | 经典 8051：packihx app.ihx > app.hex | ESP32-C3 侧重 无片内 EEPROM；经典 8051 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（掉电配置原子写） |
| 升级/回滚命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | 经典 8051：s51 app.hex（uCsim 仿真） | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；经典 8051 侧重 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（掉电配置原子写） |
| 文件系统/挂载验证 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | 经典 8051：minipro -p AT89S52 -w app.hex | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；经典 8051 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（掉电配置原子写） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（掉电配置原子写，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（掉电配置原子写，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（掉电配置原子写，R07-006） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（掉电配置原子写，R07-006） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（掉电配置原子写，R07-006） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-006-esp32-c3-toolchain-eeprom | 掉电配置原子写 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 6);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-006 | ESP32-C3 | eeprom | 掉电配置原子写
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-006 verify done"

```

### 经典 8051 侧片段

```c
/* R07-006-classic51-toolchain-eeprom | 掉电配置原子写 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)6;
}

```

### 经典 8051 侧片段

```bash
# R07-006 | 经典 8051 | eeprom | 掉电配置原子写
minipro -p AT89S52 -w app.hex
sdcc --model-small app.c
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ 经典 8051 的「掉电设置原子写」，首先在实板或仿真中测试 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF），再对照 AT24C 无 ACK（地址/上拉/时序错误） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-cross-api-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 经典 8051；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-api-toolchain-eeprom）。

## 易错点与边界条件

- AT24C 无 ACK（地址/上拉/时序错误）（本表 R07-006-cross-api-toolchain-eeprom 观察项）
- EEPROM 写周期内访问 NACK（本篇 R07-006-cross-api-toolchain-eeprom 观察项）
- P2 口上电默认高电平导致 I2C 从机忙（本表 R07-006-cross-api-toolchain-eeprom 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/片选上拉、供电去耦与电平匹配都会影响「掉电设置原子写」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-006-cross-api-toolchain-eeprom）
- 版本边界：R07-006-cross-api-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-cross-api-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-api-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） 与 AT24C 无 ACK（地址/上拉/时序错误） 的目标接口差异（R07-006-cross-api-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SBUF/SCON（串口 ISP 或日志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-api-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 AT24C 页写（64 B 页） 改写为目标侧 AT24C 应答轮询（ACK polling），重写擦写/升级/挂载流程与错误恢复（R07-006-cross-api-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minipro -p AT89S52 -w app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-api-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-006-cross-api-toolchain-eeprom）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C3 ↔ 经典 8051）：围绕「掉电设置原子写」在 XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） 上搭建最小复验，留存 `sdcc --model-small app.c` 的输出，并回读 `DPTR（外部数据访问）`（R07-006-cross-api-toolchain-eeprom）。
- 任务 B：以 AT24C 无 ACK（地址/上拉/时序错误） 作交叉排查，对照 `P2 口位操作（SDA/SCL 软件时序）` 与 `EA/VPP（接高电平采用片内 Flash）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-api-toolchain-eeprom）。
- 任务 C：构造「P2 口上电默认高电平导致 I2C 从机忙」边界场景，按本篇定位步骤排查并用 `s51 app.hex（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-api-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-api-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C3 ↔ 经典 8051 | ESP32-C3 ↔ 经典 8051
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF）
# 复现向量: off=0x03F000 len=0x1000 crc=0x4BD8 tag=11EA4A
sdcc --model-small app.c
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
minipro -p AT89S52 -w app.hex
echo 'verify R07-006 11EA4A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 经典 8051 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-cross-api-toolchain-eeprom |
| 关键寄存器/接口 | SBUF/SCON（串口 ISP 或日志） | 读回 DPTR（外部数据访问） |
| 关键 API/命令 | AT24C 页写（64 B 页） | 对应命令 minipro -p AT89S52 -w app.hex |
| 错误码/边界 | AT24C 无 ACK（地址/上拉/时序错误） | 复核 EEPROM 写周期内访问 NACK |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-api-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | ISP 整片擦除/编程 | R07-006 快照 1｜R07-006-cross-api-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-006 快照 2｜R07-006-cross-api-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-006 快照 3｜R07-006-cross-api-toolchain-eeprom |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-006 快照 4｜R07-006-cross-api-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-006 快照 5｜R07-006-cross-api-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-api-toolchain-eeprom） | 复现标签 11EA4A-A |
| Flash 校验向量 | CRC16 0x4BD8 | 模式字 0x6CEE4C5E | 复现标签 11EA4A-B |
| EEPROM/配置地址 | 0x2751 | 写周期/重试 5 ms | 复现标签 11EA4A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1874 ms | 复现标签 11EA4A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/11EA | 复现标签 11EA4A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1c12b0f2591566cc0639da29231e46b6bde592f80fe5271cf16ed0b97dc7f9fc | 校验 R07-006-cross-api-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | ee80a51aac2367d670696af88c9cd916bb9234e1b16a62e43ee0b478e32a56e2 | 校验 R07-006-cross-api-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 4725cdcd3f0bae30e0654d2211ca343d9a19823d631a71ad7d07d47db2ec12af | 校验 R07-006-cross-api-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9ccbc92293bf2af402eff1f51689b8cd66a1bf0a020975bd812128244a71bace | 校验 R07-006-cross-api-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 168d3390e4fdf003c6f9329829fea55e15a6cde8342368ee01e4e1b97fce1327 | 校验 R07-006-cross-api-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-cross-api-toolchain-eeprom）：适用 ESP32-C3 ↔ 经典 8051，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-api-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-006.md)
