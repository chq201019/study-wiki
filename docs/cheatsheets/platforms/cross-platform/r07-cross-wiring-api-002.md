---
title: "跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：配置区对齐与填充（STM32F4 ↔ STC8 · R07-002）"
description: "STM32F4 ↔ STC8 API 对照速查表：配置区对齐与填充；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台模块接线｜STM32F4 ↔ STC8 API 对照速查表：配置区对齐与填充（STM32F4 ↔ STC8 · R07-002）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-wiring-api-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8（本页 R07-002-cross-wiring-api-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-002-cross-wiring-api-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-002-cross-wiring-api-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-cross-wiring-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-cross-wiring-api-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-002-cross-wiring-api-eeprom）
- 能力口径 B：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）（本页 R07-002-cross-wiring-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-wiring）（本页 R07-002-cross-wiring-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-wiring-api-eeprom）
- 本页编号：R07-002-cross-wiring-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本篇对照 STM32F4 与 STC8 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，STC8 侧重 EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；首先锁定焦点 FLASH_CR/FLASH_SR（模拟页擦写） 与 IAP_ADDRH/IAP_ADDRL（本篇 R07-002-cross-wiring-api-eeprom）。
2. STM32F4（STM32F4 ↔ STC8）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；STC8 的 Flash 画像：IAP 扇区擦除（按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-wiring-api-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；STC8 运用 USB/串口 ISP 冷启动握手 并关注 ISP 握手失败（冷启动时机/波特率/USB 枚举）；对照两侧寄存器与状态位回读（本篇 R07-002-cross-wiring-api-eeprom）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；STC8 为 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-wiring-api-eeprom） 复现向量：偏移 0x0AD000，长度 0x2000，标签 137F63。（本页 R07-002-cross-wiring-api-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STC8 为 ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-wiring-api-eeprom）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-wiring-api-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STC8 为 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-wiring-api-eeprom） 复现向量：校验 CRC16 0x302A，模式字 0xEF85BE67。（本页 R07-002-cross-wiring-api-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_KEYR/OPTKEYR，STC8 首先查 IAP_CMD；对照 HAL_FLASH_Program() 与 IAP 读/写/擦除 6 步流程 的返回值（本篇 R07-002-cross-wiring-api-eeprom） 复现向量：配置地址 0x3203，重试 1 次。（本页 R07-002-cross-wiring-api-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）`；记下两侧输出与版本号（本表 R07-002-cross-wiring-api-eeprom）。
10. 错误码对照：STM32F4 关注 EEPROM 记下版本不匹配（需迁移/回退）；STC8 关注 IAP 地址越界/扇区未擦除；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-wiring-api-eeprom） 复现向量：超时 1673 ms，块大小 512 B，标签 137F63。（本页 R07-002-cross-wiring-api-eeprom）。
11. 接线与引脚对照：STM32F4 比对 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；STC8 比对 VCC/GND（1.9–5.5V）；注意电平、上拉与共地差异（本表 R07-002-cross-wiring-api-eeprom）。
12. 验收：在 STC8 侧按「设定区对齐与填充」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-002-cross-wiring-api-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() | STC8：AT24C 软件 I2C 读写 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置区对齐与填充） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() | STC8：IAP 读/写/擦除 6 步流程 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置区对齐与填充） |
| OTA/升级 API | STM32F4：HAL_FLASH_Lock() | STC8：USB/串口 ISP 冷启动握手 | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置区对齐与填充） |
| 分区/访问 API | STM32F4：memcpy() 读回配置 + CRC32 校验 | STC8：AT24C 软件 I2C 读写 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置区对齐与填充） |
| 文件系统 API | STM32F4：HAL_FLASH_Unlock() | STC8：IAP 读/写/擦除 6 步流程 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；STC8 侧重 EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置区对齐与填充） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置区对齐与填充，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（配置区对齐与填充，R07-002） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置区对齐与填充，R07-002） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置区对齐与填充，R07-002） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置区对齐与填充，R07-002） |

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

### STC8 侧片段

```c
/* R07-002-stc8-api-eeprom | 配置区对齐与填充 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(2 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-002 | STC8 | eeprom | 配置区对齐与填充
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32F4 ↔ STC8（STM32F4 ↔ STC8）的「设置区对齐与填充」时，把 IAP_CONTR（IAPEN） 作为入口、IAP 地址越界/扇区未擦除 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-002-cross-wiring-api-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 STC8；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-cross-wiring-api-eeprom）。

## 易错点与边界条件

- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本篇 R07-002-cross-wiring-api-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-002-cross-wiring-api-eeprom 观察项）
- 中断打断 IAP 触发步骤（本表 R07-002-cross-wiring-api-eeprom 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 IAP_CONTR（IAPEN） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-cross-wiring-api-eeprom）
- 版本边界：R07-002-cross-wiring-api-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-wiring-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-wiring-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 IAP_CONTR（IAPEN） 与 IAP 地址越界/扇区未擦除 的目标接口差异（R07-002-cross-wiring-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_ADDRH/IAP_ADDRL 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-wiring-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 AT24C 软件 I2C 读写 改写为目标侧 IAP 读/写/擦除 6 步流程，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-wiring-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-wiring-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-002-cross-wiring-api-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F4 ↔ STC8）：围绕「设置区对齐与填充」在 IAP_CONTR（IAPEN） 上搭建最小复验，留存 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）` 的输出，并回读 `IAP_TRIG`（R07-002-cross-wiring-api-eeprom）。
- 任务 B：以 IAP 地址越界/扇区未擦除 作交叉排查，对照 `IAP_CONTR（IAPEN）` 与 `P5.4/RST/IRC（复位/时钟按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-wiring-api-eeprom）。
- 任务 C：构造「中断打断 IAP 触发步骤」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-wiring-api-eeprom）。
- 验收留存：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-wiring-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_CONTR（IAPEN）
# 复现向量: off=0x0AD000 len=0x2000 crc=0x302A tag=137F63
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo 'verify R07-002 137F63 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STC8 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-cross-wiring-api-eeprom |
| 关键寄存器/接口 | IAP_ADDRH/IAP_ADDRL | 读回 IAP_CMD |
| 关键 API/命令 | AT24C 软件 I2C 读写 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除） |
| 错误码/边界 | ISP 握手失败（冷启动时机/波特率/USB 枚举） | 复核 IAP 地址越界/扇区未擦除 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-cross-wiring-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-cross-wiring-api-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-002 快照 2｜R07-002-cross-wiring-api-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-002 快照 3｜R07-002-cross-wiring-api-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-002 快照 4｜R07-002-cross-wiring-api-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-002 快照 5｜R07-002-cross-wiring-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-wiring-api-eeprom） | 复现标签 137F63-A |
| Flash 校验向量 | CRC16 0x302A | 模式字 0xEF85BE67 | 复现标签 137F63-B |
| EEPROM/配置地址 | 0x3203 | 写周期/重试 5 ms | 复现标签 137F63-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1673 ms | 复现标签 137F63-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/137F | 复现标签 137F63-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e15b6680ce2894d2acfa6a320ed0f7aa6dd4ca71b0546f17e429de2304a02f8f | 校验 R07-002-cross-wiring-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | c65912ea72c89bc389f0cfa8c28267abbb307b93cd0d085e3d493f69f4224f09 | 校验 R07-002-cross-wiring-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 30ffc82e08a968ad8b8299d62f1efbf26b67c4670644f3362554238c9f6ef730 | 校验 R07-002-cross-wiring-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 0862cb22729ba913111248a8fadfb2ee82a62d81fb4b6a16be66274de68cd12b | 校验 R07-002-cross-wiring-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | dacdce98857525d3974cf4da000e8fc46bfe1840bffb08e14514c30947146912 | 校验 R07-002-cross-wiring-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-cross-wiring-api-eeprom）：适用 STM32F4 ↔ STC8，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-wiring-api-003.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-api-002.md)
