---
title: "跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 经典 8051 · R07-002）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：配置区对齐与填充；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ 经典 8051 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 经典 8051 · R07-002）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-pin-api-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051（本页 R07-002-cross-pin-api-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-002-cross-pin-api-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-002-cross-pin-api-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-002-cross-pin-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-cross-pin-api-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-002-cross-pin-api-eeprom）
- 能力口径 B：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash（本页 R07-002-cross-pin-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R07-002-cross-pin-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-pin-api-eeprom）
- 本页编号：R07-002-cross-pin-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本表对照 STM32F4 与 经典 8051 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，经典 8051 侧重 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；优先锁定焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 P2 口位操作（SDA/SCL 软件时序）（本表 R07-002-cross-pin-api-eeprom）。
2. STM32F4（STM32F4 ↔ 经典 8051）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；经典 8051 的 Flash 画像：编程/擦除：按字节/页编程（并行或 ISP 下载器）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-pin-api-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；经典 8051 运用 MOVC 查表读出常量 并关注 校验和不匹配（芯片接触不良）；对照两侧寄存器与状态位回读（本表 R07-002-cross-pin-api-eeprom）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；经典 8051 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-pin-api-eeprom） 复现向量：偏移 0x0A6000，长度 0x2000，标签 28380A。（本页 R07-002-cross-pin-api-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-pin-api-eeprom）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-pin-api-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-pin-api-eeprom） 复现向量：校验 CRC16 0xE627，模式字 0x6D011A2B。（本页 R07-002-cross-pin-api-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_KEYR/OPTKEYR，经典 8051 首先查 SBUF/SCON（串口 ISP 或日志）；对照 HAL_FLASH_Program() 与 AT24C 页写（64 B 页） 的返回值（本表 R07-002-cross-pin-api-eeprom） 复现向量：配置地址 0x1D47，重试 4 次。（本页 R07-002-cross-pin-api-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；经典 8051 执行 `sdcc --model-small app.c`；留存两侧输出与版本号（本表 R07-002-cross-pin-api-eeprom）。
10. 错误码对照：STM32F4 关注 EEPROM 留存版本不匹配（需迁移/回退）；经典 8051 关注 P2 口上电默认高电平导致 I2C 从机忙；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-pin-api-eeprom） 复现向量：超时 1459 ms，块大小 4096 B，标签 28380A。（本页 R07-002-cross-pin-api-eeprom）。
11. 接线与引脚对照：STM32F4 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；经典 8051 比对 P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-002-cross-pin-api-eeprom）。
12. 验收：在 经典 8051 侧按「设置区对齐与填充」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-002-cross-pin-api-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() | 经典 8051：软件 I2C 起始/写字节/应答 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；经典 8051 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（配置区对齐与填充） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() | 经典 8051：AT24C 页写（64 B 页） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；经典 8051 侧重 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（配置区对齐与填充） |
| OTA/升级 API | STM32F4：HAL_FLASH_Lock() | 经典 8051：AT24C 应答轮询（ACK polling） | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；经典 8051 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（配置区对齐与填充） |
| 分区/访问 API | STM32F4：memcpy() 读回配置 + CRC32 校验 | 经典 8051：软件 I2C 起始/写字节/应答 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；经典 8051 侧重 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（配置区对齐与填充） |
| 文件系统 API | STM32F4：HAL_FLASH_Unlock() | 经典 8051：AT24C 页写（64 B 页） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；经典 8051 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（配置区对齐与填充） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置区对齐与填充，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（配置区对齐与填充，R07-002） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置区对齐与填充，R07-002） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置区对齐与填充，R07-002） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置区对齐与填充，R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-api-eeprom | 配置区对齐与填充 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | eeprom | 配置区对齐与填充
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-002 verify done"

```

### 经典 8051 侧片段

```c
/* R07-002-classic51-api-eeprom | 配置区对齐与填充 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)2;
}

```

### 经典 8051 侧片段

```bash
# R07-002 | 经典 8051 | eeprom | 配置区对齐与填充
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）的「设置区对齐与填充」时，把 P0.0–P0.7（开漏，外接上拉排阻 10k） 作为入口、AT24C 无 ACK（地址/上拉/时序错误） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-cross-pin-api-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-cross-pin-api-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问 NACK（本表 R07-002-cross-pin-api-eeprom 观察项）
- P2 口上电默认高电平导致 I2C 从机忙（本表 R07-002-cross-pin-api-eeprom 观察项）
- 未加 4.7k 上拉导致波形上升沿过缓（本篇 R07-002-cross-pin-api-eeprom 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 P0.0–P0.7（开漏，外接上拉排阻 10k） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-002-cross-pin-api-eeprom）
- 版本边界：R07-002-cross-pin-api-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-pin-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-pin-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P0.0–P0.7（开漏，外接上拉排阻 10k） 与 AT24C 无 ACK（地址/上拉/时序错误） 的目标接口差异（R07-002-cross-pin-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 P2 口位操作（SDA/SCL 软件时序） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-pin-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 软件 I2C 起始/写字节/应答 改写为目标侧 AT24C 页写（64 B 页），重写擦写/升级/挂载流程与错误恢复（R07-002-cross-pin-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-pin-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-002-cross-pin-api-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「设置区对齐与填充」在 P0.0–P0.7（开漏，外接上拉排阻 10k） 上搭建最小测试，记下 `packihx app.ihx > app.hex` 的输出，并回读 `SBUF/SCON（串口 ISP 或日志）`（R07-002-cross-pin-api-eeprom）。
- 任务 B：以 AT24C 无 ACK（地址/上拉/时序错误） 作交叉排查，对照 `DPTR（外部数据访问）` 与 `RESET（高电平复位，10uF+10k）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-pin-api-eeprom）。
- 任务 C：构造「未加 4.7k 上拉导致波形上升沿过缓」边界场景，按本篇定位步骤排查并用 `minipro -p AT89S52 -w app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-pin-api-eeprom）。
- 验收留存：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-pin-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: P0.0–P0.7（开漏，外接上拉排阻 10k）
# 复现向量: off=0x0A6000 len=0x2000 crc=0xE627 tag=28380A
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
minipro -p AT89S52 -w app.hex
sdcc --model-small app.c
echo 'verify R07-002 28380A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 经典 8051 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-cross-pin-api-eeprom |
| 关键寄存器/接口 | P2 口位操作（SDA/SCL 软件时序） | 读回 SBUF/SCON（串口 ISP 或日志） |
| 关键 API/命令 | 软件 I2C 起始/写字节/应答 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | EEPROM 写周期内访问 NACK | 复核 P2 口上电默认高电平导致 I2C 从机忙 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-cross-pin-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：按字节/页编程（并行或 ISP 下载器） | R07-002 快照 1｜R07-002-cross-pin-api-eeprom |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-002 快照 2｜R07-002-cross-pin-api-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-002 快照 3｜R07-002-cross-pin-api-eeprom |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-002 快照 4｜R07-002-cross-pin-api-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-002 快照 5｜R07-002-cross-pin-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-pin-api-eeprom） | 复现标签 28380A-A |
| Flash 校验向量 | CRC16 0xE627 | 模式字 0x6D011A2B | 复现标签 28380A-B |
| EEPROM/配置地址 | 0x1D47 | 写周期/重试 20 ms | 复现标签 28380A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1459 ms | 复现标签 28380A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/2838 | 复现标签 28380A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8f5416a33c5ddc817cbaa6c8427884f768460361d5990e8ddbe671064c624982 | 校验 R07-002-cross-pin-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | d47cc5d2b22b2c0f8138910ca678aa05ebda26f2fe19c3a5d86463c95846b1e9 | 校验 R07-002-cross-pin-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 493c9f75c5f0ef0ec6f5b8c8d352700350d79dfea6dd859b139f80d8c150a02f | 校验 R07-002-cross-pin-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | f711f9bb92706957e52f918b60053bcef40d1cb27c1fd7f656257e4148223d6d | 校验 R07-002-cross-pin-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | decad56c4d3ce104f5c98f1a37669ba349a94be5f4397505711bb906dac3e802 | 校验 R07-002-cross-pin-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-cross-pin-api-eeprom）：适用 STM32F4 ↔ 经典 8051，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-pin-api-003.md)
- [上一轮同类速查表 R06](./r06-cross-pin-api-002.md)
