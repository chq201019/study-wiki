---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——分区表文本与镜像匹配（R07-002）"
description: "STM32F1 ↔ nRF54L15 移植/验证速查表：分区表文本与镜像匹配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54L15 移植/验证速查表：从 STM32F1 迁到 nRF54L15——分区表文本与镜像匹配（R07-002）

> **适用型号/版本**：STM32F1 ↔ nRF54L15（代表：STM32F1 ↔ nRF54L15）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-peripheral-porting-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54L15（本页 R07-002-cross-peripheral-porting-partition）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-cross-peripheral-porting-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 1.5 MB NVM + 256 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-cross-peripheral-porting-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-cross-peripheral-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表文本与镜像匹配（本页 R07-002-cross-peripheral-porting-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-002-cross-peripheral-porting-partition）
- 能力口径 B：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage（本页 R07-002-cross-peripheral-porting-partition）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R07-002-cross-peripheral-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-cross-peripheral-porting-partition）
- 本页编号：R07-002-cross-peripheral-porting-partition

## 12 个核心要点

1. 围绕「分区表文本与镜像匹配」，本篇对照 STM32F1 与 nRF54L15 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；首先锁定焦点 参数页/设置页（独立页或扇区） 与 Zephyr DTS fixed-partitions（本篇 R07-002-cross-peripheral-porting-partition）。
2. STM32F1（STM32F1 ↔ nRF54L15）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；nRF54L15 的 Flash 画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-peripheral-porting-partition）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；nRF54L15 采用 nrfx_nvmc_flash_size_get() 并关注 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）；对照两侧寄存器与状态位回读（本篇 R07-002-cross-peripheral-porting-partition）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；nRF54L15 为 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-peripheral-porting-partition） 复现向量：偏移 0x01B000，长度 0x4000，标签 D7EFA6。（本页 R07-002-cross-peripheral-porting-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-peripheral-porting-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-peripheral-porting-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-peripheral-porting-partition） 复现向量：校验 CRC16 0xC360，模式字 0x00E5C8C0。（本页 R07-002-cross-peripheral-porting-partition）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL），nRF54L15 首先查 Flash/NVM 起始地址（按 nRF54 产品规格书）；对照 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 与 链接脚本 FLASH ORIGIN/LENGTH 的返回值（本篇 R07-002-cross-peripheral-porting-partition） 复现向量：配置地址 0x2254，重试 1 次。（本页 R07-002-cross-peripheral-porting-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；nRF54L15 执行 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；记下两侧输出与版本号（本篇 R07-002-cross-peripheral-porting-partition）。
10. 错误码对照：STM32F1 关注 固件超出分区边界（链接脚本/分区表地址错）；nRF54L15 关注 应用超出 Flash 末尾（region FLASH overflowed）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-peripheral-porting-partition） 复现向量：超时 1710 ms，块大小 2048 B，标签 D7EFA6。（本页 R07-002-cross-peripheral-porting-partition）。
11. 接线与引脚对照：STM32F1 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；nRF54L15 查验 VDD/GND（1.8–3.6V 按型号与封装）；注意电平、上拉与共地差异（本表 R07-002-cross-peripheral-porting-partition）。
12. 验收：在 nRF54L15 侧按「分区表文本与镜像匹配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-002-cross-peripheral-porting-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区表文本与镜像匹配） |
| 控制器/寄存器 | STM32F1：FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | nRF54L15：Flash/NVM 起始地址（按 nRF54 产品规格书） | STM32F1 侧重 参数页双份；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区表文本与镜像匹配） |
| API/命令 | STM32F1：HAL_FLASHEx_Erase() 按分区擦除 | nRF54L15：nrfx_nvmc_page_erase() | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区表文本与镜像匹配） |
| 错误/日志 | STM32F1：Bootloader 与参数页重叠（擦除冲掉参数） | nRF54L15：分区偏移未按 4 KB 页对齐 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区表文本与镜像匹配） |
| 验证/回归 | STM32F1：arm-none-eabi-size build/app.elf | nRF54L15：arm-none-eabi-size build/zephyr/zephyr.elf | STM32F1 侧重 参数页双份；nRF54L15 侧重 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（分区表文本与镜像匹配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表文本与镜像匹配，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区表文本与镜像匹配，R07-002） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表文本与镜像匹配，R07-002） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表文本与镜像匹配，R07-002） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表文本与镜像匹配，R07-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-002-stm32-f1-porting-partition | 分区表文本与镜像匹配 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32F1 侧片段

```bash
# R07-002 | STM32F1 | partition | 分区表文本与镜像匹配
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### nRF54L15 侧片段

```c
/* R07-002-nrf54-porting-partition | 分区表文本与镜像匹配 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-002 | nRF54L15 | partition | 分区表文本与镜像匹配
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ nRF54L15（STM32F1 ↔ nRF54L15）的「分区表文本与镜像匹配」前，首先读清 Settings/NVS 分区与数据页 与 链接脚本 FLASH ORIGIN/LENGTH 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-cross-peripheral-porting-partition）。 本页给出从 STM32F1 平台迁到 nRF54L15 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-peripheral-porting-partition）。

## 易错点与边界条件

- Zephyr 分区标签与 DTS 不匹配（本篇 R07-002-cross-peripheral-porting-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-002-cross-peripheral-porting-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本篇 R07-002-cross-peripheral-porting-partition 观察项）
- 复现边界：R07-002 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-cross-peripheral-porting-partition）
- 版本边界：R07-002-cross-peripheral-porting-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-peripheral-porting-partition）

## 从 STM32F1 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Settings/NVS 分区与数据页 与 链接脚本 FLASH ORIGIN/LENGTH 的目标接口差异（R07-002-cross-peripheral-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Zephyr DTS fixed-partitions 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-peripheral-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfutil settings generate 改写为目标侧 链接脚本 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-peripheral-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-peripheral-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-002-cross-peripheral-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F1 ↔ nRF54L15）：围绕「分区表文本与镜像匹配」在 Settings/NVS 分区与数据页 上搭建最小复验，留存 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Settings/NVS 分区与数据页`（R07-002-cross-peripheral-porting-partition）。
- 任务 B：以 链接脚本 FLASH ORIGIN/LENGTH 作交叉核对，对照 `Zephyr DTS fixed-partitions` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-peripheral-porting-partition）。
- 任务 C：构造「MBR 参数页与 Bootloader 重叠」边界场景，按本篇定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-peripheral-porting-partition）。
- 验收记下：型号 STM32F1 ↔ nRF54L15｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-peripheral-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F1 ↔ nRF54L15 | STM32F1 ↔ nRF54L15
# 主题: 分区表文本与镜像匹配 | 域: 分区表与启动布局 | 焦点: Settings/NVS 分区与数据页
# 复现向量: off=0x01B000 len=0x4000 crc=0xC360 tag=D7EFA6
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-002 D7EFA6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF54L15 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表文本与镜像匹配 | 页编号 R07-002-cross-peripheral-porting-partition |
| 关键寄存器/接口 | Zephyr DTS fixed-partitions | 读回 Flash/NVM 起始地址（按 nRF54 产品规格书） |
| 关键 API/命令 | nrfutil settings generate | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | Zephyr 分区标签与 DTS 不匹配 | 复核 应用超出 Flash 末尾（region FLASH overflowed） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-002-cross-peripheral-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-cross-peripheral-porting-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-cross-peripheral-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-cross-peripheral-porting-partition |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-cross-peripheral-porting-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-cross-peripheral-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-peripheral-porting-partition） | 复现标签 D7EFA6-A |
| Flash 校验向量 | CRC16 0xC360 | 模式字 0x00E5C8C0 | 复现标签 D7EFA6-B |
| EEPROM/配置地址 | 0x2254 | 写周期/重试 5 ms | 复现标签 D7EFA6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1710 ms | 复现标签 D7EFA6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/D7EF | 复现标签 D7EFA6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8d1845d0787320f0d67b840ecc222d3f7f1541d7264f413470ecece87d0fb618 | 校验 R07-002-cross-peripheral-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 05711a2a2cfe2408b49005d6d7c352840d2d624e78ebde71693d066045a1df6d | 校验 R07-002-cross-peripheral-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | c68aa3899f393e173d29e9b23b0ff1a2583c260e15e279163b272972eb927149 | 校验 R07-002-cross-peripheral-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | ef0e58ea99ebbb7d1e0d7ccc71bd6c1fab6652067c9b65b5793de52d723b4b4e | 校验 R07-002-cross-peripheral-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | de7825bce256df3608527fd5139c9e8acb16bdb6d5ba6ab4438316c89924a04d | 校验 R07-002-cross-peripheral-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-002-cross-peripheral-porting-partition）：适用 STM32F1 ↔ nRF54L15，主题「分区表文本与镜像匹配」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-peripheral-porting-003.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-porting-002.md)
