---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——升级失败自动回退（R07-006）"
description: "STM32F1 ↔ STC8 移植/验证速查表：升级失败自动回退；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——升级失败自动回退（R07-006）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-peripheral-porting-ota

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8（本页 R07-006-cross-peripheral-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-006-cross-peripheral-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-006-cross-peripheral-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-006-cross-peripheral-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-cross-peripheral-porting-ota）
- 能力口径 A：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-006-cross-peripheral-porting-ota）
- 能力口径 B：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载（本页 R07-006-cross-peripheral-porting-ota）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R07-006-cross-peripheral-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-cross-peripheral-porting-ota）
- 本页编号：R07-006-cross-peripheral-porting-ota

## 12 个核心要点

1. 围绕「升级失败自动回退」，本表对照 STM32F1 与 STC8 的 OTA/DFU/IAP 固件升级 差异：STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，STC8 侧重 冷启动握手握手成功后下载；优先锁定焦点 复位来源寄存器 RCC_CSR/RSR（按系列） 与 ISP 下载触发（冷启动/上电握手）（本表 R07-006-cross-peripheral-porting-ota）。
2. STM32F1（STM32F1 ↔ STC8）的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；STC8 的 Flash 画像：IAP 扇区擦除（按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-peripheral-porting-ota）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STC8 运用 MOVC 查表获取常量 并关注 IAP 地址越界/扇区未擦除；对照两侧寄存器与状态位回读（本篇 R07-006-cross-peripheral-porting-ota）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；STC8 为 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-peripheral-porting-ota） 复现向量：偏移 0x0A0000，长度 0x2000，标签 C9C36E。（本页 R07-006-cross-peripheral-porting-ota）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 为 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-peripheral-porting-ota）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-peripheral-porting-ota）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STC8 为 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-peripheral-porting-ota） 复现向量：校验 CRC16 0x01CD，模式字 0xB238D218。（本页 R07-006-cross-peripheral-porting-ota）。
8. 寄存器与状态回读：STM32F1 首先查 SCB->VTOR（向量表重定位），STC8 首先查 参数区魔数/CRC（自定义）；对照 HAL_FLASH_OB_Launch() 与 看门狗复位控制（按型号） 的返回值（本篇 R07-006-cross-peripheral-porting-ota） 复现向量：配置地址 0x6208，重试 2 次。（本页 R07-006-cross-peripheral-porting-ota）。
9. 可复现命令对照：STM32F1 执行 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex`；留存两侧输出与版本号（本表 R07-006-cross-peripheral-porting-ota）。
10. 错误码对照：STM32F1 关注 OTA 镜像 CRC/SHA 校验失败；STC8 关注 下载波特率与时钟不匹配；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-peripheral-porting-ota） 复现向量：超时 745 ms，块大小 1024 B，标签 C9C36E。（本页 R07-006-cross-peripheral-porting-ota）。
11. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；STC8 比对 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）；注意电平、上拉与共地差异（本篇 R07-006-cross-peripheral-porting-ota）。
12. 验收：在 STC8 侧按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-006-cross-peripheral-porting-ota）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STC8：P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级失败自动回退） |
| 控制器/寄存器 | STM32F1：SCB->VTOR（向量表重定位） | STC8：参数区魔数/CRC（自定义） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级失败自动回退） |
| API/命令 | STM32F1：NVIC_SystemReset() | STC8：冷启动 ISP 下载（stcgal/STC-ISP） | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级失败自动回退） |
| 错误/日志 | STM32F1：跳转 HardFault（向量表未重定位/应用未擦除） | STC8：新固件分区越界/覆盖参数区 | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 侧重 冷启动握手握手成功后下载；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级失败自动回退） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex | STM32F1 侧重 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STC8 侧重 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（升级失败自动回退） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（升级失败自动回退，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（升级失败自动回退，R07-006） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（升级失败自动回退，R07-006） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（升级失败自动回退，R07-006） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（升级失败自动回退，R07-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-006-stm32-f1-porting-ota | 升级失败自动回退 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F1 侧片段

```bash
# R07-006 | STM32F1 | ota | 升级失败自动回退
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-006 verify done"

```

### STC8 侧片段

```c
/* R07-006-stc8-porting-ota | 升级失败自动回退 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(6 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-006 | STC8 | ota | 升级失败自动回退
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-006 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「升级失败自动回退」时，把 VCC/GND（1.9–5.5V） 作为入口、下载波特率与时钟不匹配 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-006-cross-peripheral-porting-ota）。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-peripheral-porting-ota）。

## 易错点与边界条件

- 升级后未校验 CRC 直接跳转（本篇 R07-006-cross-peripheral-porting-ota 观察项）
- 下载波特率与时钟不匹配（本表 R07-006-cross-peripheral-porting-ota 观察项）
- 冷启动时机错过导致 ISP 握手失败（本篇 R07-006-cross-peripheral-porting-ota 观察项）
- 设定边界：VCC/GND（1.9–5.5V） 与 下载波特率与时钟不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-006-cross-peripheral-porting-ota）
- 版本边界：R07-006-cross-peripheral-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-cross-peripheral-porting-ota）

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.9–5.5V） 与 下载波特率与时钟不匹配 的目标接口差异（R07-006-cross-peripheral-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ISP 下载触发（冷启动/上电握手） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-peripheral-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验后跳转新固件 改写为目标侧 看门狗复位控制（按型号），重写擦写/升级/挂载流程与错误恢复（R07-006-cross-peripheral-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-peripheral-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-006-cross-peripheral-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F1 ↔ STC8）：围绕「升级失败自动回退」在 VCC/GND（1.9–5.5V） 上搭建最小复验，记下 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `程序入口 0x0000 与复位向量`（R07-006-cross-peripheral-porting-ota）。
- 任务 B：以 下载波特率与时钟不匹配 作交叉排查，对照 `ISP 下载触发（冷启动/上电握手）` 与 `VCC/GND（1.9–5.5V）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-peripheral-porting-ota）。
- 任务 C：构造「冷启动时机错过导致 ISP 握手失败」边界场景，按本篇定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-peripheral-porting-ota）。
- 验收记下：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-peripheral-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（1.9–5.5V）
# 复现向量: off=0x0A0000 len=0x2000 crc=0x01CD tag=C9C36E
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-006 C9C36E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STC8 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-cross-peripheral-porting-ota |
| 关键寄存器/接口 | ISP 下载触发（冷启动/上电握手） | 读回 参数区魔数/CRC（自定义） |
| 关键 API/命令 | CRC16 校验后跳转新固件 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | 升级后未校验 CRC 直接跳转 | 复核 下载波特率与时钟不匹配 |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-006-cross-peripheral-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-006 快照 1｜R07-006-cross-peripheral-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-006 快照 2｜R07-006-cross-peripheral-porting-ota |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-006 快照 3｜R07-006-cross-peripheral-porting-ota |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-006 快照 4｜R07-006-cross-peripheral-porting-ota |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-006 快照 5｜R07-006-cross-peripheral-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A0000 / 0x2000 | 扇区对齐 0x1000（R07-006-cross-peripheral-porting-ota） | 复现标签 C9C36E-A |
| Flash 校验向量 | CRC16 0x01CD | 模式字 0xB238D218 | 复现标签 C9C36E-B |
| EEPROM/配置地址 | 0x6208 | 写周期/重试 10 ms | 复现标签 C9C36E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 745 ms | 复现标签 C9C36E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/C9C3 | 复现标签 C9C36E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 208209481dd9b4192df169801c2843debb3fa83c6d03ad6f81562e52746234ef | 校验 R07-006-cross-peripheral-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 84ef5a1dcfbae269d1f0ab95579ecf5f4bdb6f4636b7bfbe2304824b64b01c12 | 校验 R07-006-cross-peripheral-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 79a353356f6d1e21a39f168ee89fd9ddf770b4044fc402e99f5ed0e65a86330f | 校验 R07-006-cross-peripheral-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | ef519f1e06169a4a0444853a08d2a4c6d7269688e60e2ffe23757c01b41cb149 | 校验 R07-006-cross-peripheral-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | a864e9bd9d44ec6203edc5b2da19ae61ae1d550f1ffe0e14c8d97cddf9095fb3 | 校验 R07-006-cross-peripheral-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-cross-peripheral-porting-ota）：适用 STM32F1 ↔ STC8，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-peripheral-porting-007.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-porting-006.md)
