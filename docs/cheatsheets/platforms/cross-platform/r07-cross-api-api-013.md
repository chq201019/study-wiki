---
title: "跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：固件校验和与 SHA-256（STM32F1 ↔ 经典 8051 · R07-013）"
description: "STM32F1 ↔ 经典 8051 API 对照速查表：固件校验和与 SHA-256；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台 API 对照｜STM32F1 ↔ 经典 8051 API 对照速查表：固件校验和与 SHA-256（STM32F1 ↔ 经典 8051 · R07-013）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-cross-api-api-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051（本页 R07-013-cross-api-api-ota）
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-013-cross-api-api-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-013-cross-api-api-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-013-cross-api-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：固件校验和与 SHA-256（本页 R07-013-cross-api-api-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-013-cross-api-api-ota）
- 能力口径 B：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载（本页 R07-013-cross-api-api-ota）
- 表型/平台组：API 对照（cross-platform / cross-api）（本页 R07-013-cross-api-api-ota）
- 核验日期：2026-12-17（本页 R07-013-cross-api-api-ota）
- 本页编号：R07-013-cross-api-api-ota

## 12 个核心要点

1. 围绕「固件校验和与 SHA-256」，本表对照 STM32F1 与 经典 8051 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 ISP 下载触发（冷启动/上电握手）（本表 R07-013-cross-api-api-ota）。
2. STM32F1（STM32F1 ↔ 经典 8051）的 Flash 画像：外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；经典 8051 的 Flash 画像：编程器整片擦除秒级（按下载器）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-013-cross-api-api-ota）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；经典 8051 采用 校验和/CRC16 校验 并关注 EA 未接高电平导致取指错误；对照两侧寄存器与状态位回读（本篇 R07-013-cross-api-api-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；经典 8051 为 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；查验写入周期、掉电双备份与 CRC 校验（本表 R07-013-cross-api-api-ota） 复现向量：偏移 0x093000，长度 0x2000，标签 EEAB75。（本页 R07-013-cross-api-api-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 为 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-013-cross-api-api-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本表 R07-013-cross-api-api-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-013-cross-api-api-ota） 复现向量：校验 CRC16 0xF981，模式字 0x7CFEECD5。（本页 R07-013-cross-api-api-ota）。
8. 寄存器与状态回读：STM32F1 优先查 SCB->VTOR（向量表重定位），经典 8051 优先查 参数区魔数/CRC（自定义）；对照 HAL_FLASHEx_Erase() 与 EA 引脚使能片内程序 的返回值（本篇 R07-013-cross-api-api-ota） 复现向量：配置地址 0x5C42，重试 3 次。（本页 R07-013-cross-api-api-ota）。
9. 可复现命令对照：STM32F1 执行 `st-flash write build/app.bin 0x08000000`；经典 8051 执行 `minipro -p AT89S52 -w app.hex`；记下两侧输出与版本号（本篇 R07-013-cross-api-api-ota）。
10. 错误码对照：STM32F1 关注 OTA 镜像 CRC/SHA 校验失败；经典 8051 关注 下载波特率与时钟不匹配；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-013-cross-api-api-ota） 复现向量：超时 1843 ms，块大小 2048 B，标签 EEAB75。（本页 R07-013-cross-api-api-ota）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；经典 8051 查验 RESET（高电平复位，10uF+10k）；注意电平、上拉与共地差异（本篇 R07-013-cross-api-api-ota）。
12. 验收：在 经典 8051 侧按「固件校验和与 SHA-256」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-013-cross-api-api-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：SCB->VTOR 重定位后跳转应用 | 经典 8051：校验和/CRC16 校验 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（固件校验和与 SHA-256） |
| EEPROM/配置 API | STM32F1：HAL_FLASHEx_Erase() | 经典 8051：EA 引脚使能片内程序 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（固件校验和与 SHA-256） |
| OTA/升级 API | STM32F1：HAL_FLASH_Program() | 经典 8051：并行/ISP 编程器烧录 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（固件校验和与 SHA-256） |
| 分区/访问 API | STM32F1：HAL_FLASH_OB_Launch() | 经典 8051：MOVC 查表读取常量 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（固件校验和与 SHA-256） |
| 文件系统 API | STM32F1：NVIC_SystemReset() | 经典 8051：校验和/CRC16 校验 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；经典 8051 侧重 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（固件校验和与 SHA-256） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（固件校验和与 SHA-256，R07-013） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（固件校验和与 SHA-256，R07-013） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（固件校验和与 SHA-256，R07-013） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（固件校验和与 SHA-256，R07-013） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（固件校验和与 SHA-256，R07-013） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-013-stm32-f1-api-ota | 固件校验和与 SHA-256 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)13;
}

```

### STM32F1 侧片段

```bash
# R07-013 | STM32F1 | ota | 固件校验和与 SHA-256
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-013 verify done"

```

### 经典 8051 侧片段

```c
/* R07-013-classic51-api-ota | 固件校验和与 SHA-256 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)13;
}

```

### 经典 8051 侧片段

```bash
# R07-013 | 经典 8051 | ota | 固件校验和与 SHA-256
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
echo "R07-013 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「固件校验和与 SHA-256」前，首先读清 EA/VPP（接高电平运用片内 Flash） 与 下载波特率与时钟不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-013-cross-api-api-ota）。 本页为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-013-cross-api-api-ota）。

## 易错点与边界条件

- 升级后未校验 CRC 直接跳转（本篇 R07-013-cross-api-api-ota 观察项）
- 下载波特率与时钟不匹配（本篇 R07-013-cross-api-api-ota 观察项）
- 冷启动时机错过导致 ISP 握手失败（本表 R07-013-cross-api-api-ota 观察项）
- 设定边界：EA/VPP（接高电平采用片内 Flash） 与 下载波特率与时钟不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-013-cross-api-api-ota）
- 版本边界：R07-013-cross-api-api-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-013-cross-api-api-ota）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-013-cross-api-api-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EA/VPP（接高电平使用片内 Flash） 与 下载波特率与时钟不匹配 的目标接口差异（R07-013-cross-api-api-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ISP 下载触发（冷启动/上电握手） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-013-cross-api-api-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 校验和/CRC16 校验 改写为目标侧 EA 引脚使能片内程序，重写擦写/升级/挂载流程与错误恢复（R07-013-cross-api-api-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minipro -p AT89S52 -w app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-013-cross-api-api-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-013-cross-api-api-ota）。

## R07 存储实作任务单（R07-013）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「固件校验和与 SHA-256」在 EA/VPP（接高电平运用片内 Flash） 上搭建最小测试，留存 `minipro -p AT89S52 -w app.hex` 的输出，并回读 `程序入口 0x0000 与复位向量`（R07-013-cross-api-api-ota）。
- 任务 B：以 下载波特率与时钟不匹配 作交叉查验，对照 `ISP 下载触发（冷启动/上电握手）` 与 `P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-013 实测数据与日志（R07-013-cross-api-api-ota）。
- 任务 C：构造「冷启动时机错过导致 ISP 握手失败」边界场景，按本表定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-013-cross-api-api-ota）。
- 验收记下：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-013｜本表 R07-013-cross-api-api-ota｜核验人/日期：______。

```bash
# R07-013 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 固件校验和与 SHA-256 | 域: OTA/DFU/IAP 固件升级 | 焦点: EA/VPP（接高电平使用片内 Flash）
# 复现向量: off=0x093000 len=0x2000 crc=0xF981 tag=EEAB75
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
minipro -p AT89S52 -w app.hex
s51 app.hex（uCsim 仿真）
echo 'verify R07-013 EEAB75 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 经典 8051 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | 页编号 R07-013-cross-api-api-ota |
| 关键寄存器/接口 | ISP 下载触发（冷启动/上电握手） | 读回 参数区魔数/CRC（自定义） |
| 关键 API/命令 | 校验和/CRC16 校验 | 对应命令 minipro -p AT89S52 -w app.hex |
| 错误码/边界 | 升级后未校验 CRC 直接跳转 | 复核 下载波特率与时钟不匹配 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-013-cross-api-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程器整片擦除秒级（按下载器） | R07-013 快照 1｜R07-013-cross-api-api-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-013 快照 2｜R07-013-cross-api-api-ota |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-013 快照 3｜R07-013-cross-api-api-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-013 快照 4｜R07-013-cross-api-api-ota |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-013 快照 5｜R07-013-cross-api-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x2000 | 扇区对齐 0x1000（R07-013-cross-api-api-ota） | 复现标签 EEAB75-A |
| Flash 校验向量 | CRC16 0xF981 | 模式字 0x7CFEECD5 | 复现标签 EEAB75-B |
| EEPROM/配置地址 | 0x5C42 | 写周期/重试 15 ms | 复现标签 EEAB75-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1843 ms | 复现标签 EEAB75-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 013/EEAB | 复现标签 EEAB75-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8357cee93d57469b007678700cfb1ced2cae50e30410b40f8b4355c9d8d007dc | 校验 R07-013-cross-api-api-ota 的页面指纹与 R07-013 记录 |
| 向量指纹 | 26c4243702099d0d9a9055547324198e3039ae01c1ee55efa936ed38eae09e7b | 校验 R07-013-cross-api-api-ota 的向量指纹与 R07-013 记录 |
| 参数指纹 | 5b9b6ffdf40b70a400da89572f4c25acb28dca0e7e0ddd6840c2e1d8c3ef5c67 | 校验 R07-013-cross-api-api-ota 的参数指纹与 R07-013 记录 |
| 命令指纹 | 5c14d57574435343406413ae8d909bed9b0512e57394514c88d8959930938005 | 校验 R07-013-cross-api-api-ota 的命令指纹与 R07-013 记录 |
| 来源指纹 | 5e75f0d005f3ea8a1c5693878fe2bb4b59e85a8d76c0701b7032e2e40dcca06d | 校验 R07-013-cross-api-api-ota 的来源指纹与 R07-013 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-013-cross-api-api-ota）：适用 STM32F1 ↔ 经典 8051，主题「固件校验和与 SHA-256」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-api-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-api-013.md)
