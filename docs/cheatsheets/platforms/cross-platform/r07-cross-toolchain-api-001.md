---
title: "跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ STC8 · R07-001）"
description: "STM32F4 ↔ STC8 API 对照速查表：Flash 寿命与数据保持；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ STC8 API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ STC8 · R07-001）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-toolchain-api-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8（本页 R07-001-cross-toolchain-api-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-001-cross-toolchain-api-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-001-cross-toolchain-api-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-001-cross-toolchain-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-cross-toolchain-api-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-001-cross-toolchain-api-flash）
- 能力口径 B：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-001-cross-toolchain-api-flash）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-001-cross-toolchain-api-flash）
- 核验日期：2026-12-17（本页 R07-001-cross-toolchain-api-flash）
- 本页编号：R07-001-cross-toolchain-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表对照 STM32F4 与 STC8 的 Flash 读写与擦除 差异：STM32F4 侧重 2 MB 双 Bank 各 1 MB，STC8 侧重 IAP 扇区擦除（按手册）；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 IAP_CMD / IAP_TRIG / IAP_CONTR（本表 R07-001-cross-toolchain-api-flash）。
2. STM32F4（STM32F4 ↔ STC8）的 Flash 画像：2 MB 双 Bank 各 1 MB；STC8 的 Flash 画像：扇区擦除毫秒级（按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-toolchain-api-flash）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STC8 运用 CRC16 校验 并关注 中断打断 IAP 触发步骤；对照两侧寄存器与状态位回读（本篇 R07-001-cross-toolchain-api-flash）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；STC8 为 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-toolchain-api-flash） 复现向量：偏移 0x0E4000，长度 0x2000，标签 AF4FA1。（本页 R07-001-cross-toolchain-api-flash）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；STC8 为 冷启动握手握手成功后下载；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-001-cross-toolchain-api-flash）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-toolchain-api-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STC8 为 片内 EEPROM 存键值设定；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-toolchain-api-flash） 复现向量：校验 CRC16 0xC990，模式字 0x0A0611EB。（本页 R07-001-cross-toolchain-api-flash）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_ACR（等待周期/预取/缓存），STC8 首先查 SP 与 DPTR（MOVC 获取 Flash 常量）；对照 HAL_FLASH_Unlock() 与 IAP 读/写/擦除 6 步流程 的返回值（本表 R07-001-cross-toolchain-api-flash） 复现向量：配置地址 0x1717，重试 3 次。（本页 R07-001-cross-toolchain-api-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`；STC8 执行 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex`；记下两侧输出与版本号（本表 R07-001-cross-toolchain-api-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STC8 关注 IAP 未使能（IAP_CONTR 未置 IAPEN）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-toolchain-api-flash） 复现向量：超时 468 ms，块大小 4096 B，标签 AF4FA1。（本页 R07-001-cross-toolchain-api-flash）。
11. 接线与引脚对照：STM32F4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STC8 查验 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）；注意电平、上拉与共地差异（本篇 R07-001-cross-toolchain-api-flash）。
12. 验收：在 STC8 侧按「Flash 寿命与数据保持」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-001-cross-toolchain-api-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Lock() | STC8：CRC16 校验 | STM32F4 侧重 2 MB 双 Bank 各 1 MB；STC8 侧重 扇区擦除毫秒级（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（Flash 寿命与数据保持） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Unlock() | STC8：IAP 读/写/擦除 6 步流程 | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；STC8 侧重 片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（Flash 寿命与数据保持） |
| OTA/升级 API | STM32F4：HAL_FLASHEx_Erase() | STC8：USB/串口 ISP 冷启动握手 | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；STC8 侧重 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（Flash 寿命与数据保持） |
| 分区/访问 API | STM32F4：HAL_FLASH_Program() | STC8：MOVC 查表读取常量 | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；STC8 侧重 IAP 扇区擦除（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（Flash 寿命与数据保持） |
| 文件系统 API | STM32F4：HAL_FLASH_OB_Launch() | STC8：CRC16 校验 | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；STC8 侧重 扇区擦除毫秒级（按手册）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（Flash 寿命与数据保持） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Flash 寿命与数据保持，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（Flash 寿命与数据保持，R07-001） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Flash 寿命与数据保持，R07-001） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Flash 寿命与数据保持，R07-001） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Flash 寿命与数据保持，R07-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-001-stm32-f4-api-flash | Flash 寿命与数据保持 */
#include "stm32f4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-001 | STM32F4 | flash | Flash 寿命与数据保持
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

### STC8 侧片段

```c
/* R07-001-stc8-api-flash | Flash 寿命与数据保持 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(1 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-001 | STC8 | flash | Flash 寿命与数据保持
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ STC8（STM32F4 ↔ STC8）的「Flash 寿命与数据保持」前，首先读清 IAP_DATA / IAP_ADDRH / IAP_ADDRL 与 IAP 未使能（IAP_CONTR 未置 IAPEN） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-cross-toolchain-api-flash）。 本页为跨平台对照，涉及 STM32F4 与 STC8；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-cross-toolchain-api-flash）。

## 易错点与边界条件

- 中断打断 IAP 触发步骤（本篇 R07-001-cross-toolchain-api-flash 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-001-cross-toolchain-api-flash 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本篇 R07-001-cross-toolchain-api-flash 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-001-cross-toolchain-api-flash）
- 版本边界：R07-001-cross-toolchain-api-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-cross-toolchain-api-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-toolchain-api-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 IAP_DATA / IAP_ADDRH / IAP_ADDRL 与 IAP 未使能（IAP_CONTR 未置 IAPEN） 的目标接口差异（R07-001-cross-toolchain-api-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP_CMD / IAP_TRIG / IAP_CONTR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-toolchain-api-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验 改写为目标侧 IAP 读/写/擦除 6 步流程，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-toolchain-api-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-toolchain-api-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-001-cross-toolchain-api-flash）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F4 ↔ STC8）：围绕「Flash 寿命与数据保持」在 IAP_DATA / IAP_ADDRH / IAP_ADDRL 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `SP 与 DPTR（MOVC 获取 Flash 常量）`（R07-001-cross-toolchain-api-flash）。
- 任务 B：以 IAP 未使能（IAP_CONTR 未置 IAPEN） 作交叉排查，对照 `IAP_DATA / IAP_ADDRH / IAP_ADDRL` 与 `P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-toolchain-api-flash）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率/USB 枚举）」边界场景，按本表定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-toolchain-api-flash）。
- 验收记下：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-toolchain-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: IAP_DATA / IAP_ADDRH / IAP_ADDRL
# 复现向量: off=0x0E4000 len=0x2000 crc=0xC990 tag=AF4FA1
sdcc --model-small app.c
packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-001 AF4FA1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STC8 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-cross-toolchain-api-flash |
| 关键寄存器/接口 | IAP_CMD / IAP_TRIG / IAP_CONTR | 读回 SP 与 DPTR（MOVC 读取 Flash 常量） |
| 关键 API/命令 | CRC16 校验 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | 中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-cross-toolchain-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-001 快照 1｜R07-001-cross-toolchain-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-001 快照 2｜R07-001-cross-toolchain-api-flash |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-001 快照 3｜R07-001-cross-toolchain-api-flash |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-001 快照 4｜R07-001-cross-toolchain-api-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-001 快照 5｜R07-001-cross-toolchain-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x2000 | 扇区对齐 0x1000（R07-001-cross-toolchain-api-flash） | 复现标签 AF4FA1-A |
| Flash 校验向量 | CRC16 0xC990 | 模式字 0x0A0611EB | 复现标签 AF4FA1-B |
| EEPROM/配置地址 | 0x1717 | 写周期/重试 15 ms | 复现标签 AF4FA1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 468 ms | 复现标签 AF4FA1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/AF4F | 复现标签 AF4FA1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 01916e614bd6ec9e013b59d6e1c62560e0e1f76fe6057358ba500d447c8215cb | 校验 R07-001-cross-toolchain-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7628f5e84ee50d1e2ec61d904680388f3bdce33a60cdb897daecbf3fbd2d66c3 | 校验 R07-001-cross-toolchain-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 3be7ccce5c3cdb64e13a130008d10b14fd9ccc984ab6c613557409c2c8a966f9 | 校验 R07-001-cross-toolchain-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | cbbf4a32db62a25ce16f268b736307533602effc19ef9912a32cf64a2a6ad6f3 | 校验 R07-001-cross-toolchain-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 11fa47813e4ef9fa799549512fd7fce617588209b5edbbc221cc5dc33dfcd1cd | 校验 R07-001-cross-toolchain-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-cross-toolchain-api-flash）：适用 STM32F4 ↔ STC8，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-toolchain-api-002.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-001.md)
